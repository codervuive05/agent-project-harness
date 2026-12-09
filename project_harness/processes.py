"""One-shot checks with owned process trees; no third-party dependencies."""
import json
import os
import signal
import subprocess
import sys
import tempfile
from pathlib import Path


def _windows_job():
    import ctypes
    from ctypes import wintypes as w

    class Basic(ctypes.Structure):
        _fields_ = [("process_time", ctypes.c_int64), ("job_time", ctypes.c_int64),
                    ("flags", w.DWORD), ("min_ws", ctypes.c_size_t),
                    ("max_ws", ctypes.c_size_t), ("active", w.DWORD),
                    ("affinity", ctypes.c_size_t), ("priority", w.DWORD),
                    ("scheduling", w.DWORD)]

    class Extended(ctypes.Structure):
        _fields_ = [("basic", Basic), ("io", ctypes.c_uint64 * 6),
                    ("process_memory", ctypes.c_size_t), ("job_memory", ctypes.c_size_t),
                    ("peak_process", ctypes.c_size_t), ("peak_job", ctypes.c_size_t)]

    api = ctypes.WinDLL("kernel32", use_last_error=True)
    signatures = {
        "CreateJobObjectW": ([ctypes.c_void_p, w.LPCWSTR], w.HANDLE),
        "SetInformationJobObject": ([w.HANDLE, ctypes.c_int, ctypes.c_void_p, w.DWORD], w.BOOL),
        "AssignProcessToJobObject": ([w.HANDLE, w.HANDLE], w.BOOL),
        "CloseHandle": ([w.HANDLE], w.BOOL),
    }
    for name, (args, result) in signatures.items():
        getattr(api, name).argtypes = args
        getattr(api, name).restype = result
    job = api.CreateJobObjectW(None, None)
    if not job:
        raise ctypes.WinError(ctypes.get_last_error())
    limits = Extended()
    limits.basic.flags = 0x2000  # JOB_OBJECT_LIMIT_KILL_ON_JOB_CLOSE
    if not api.SetInformationJobObject(job, 9, ctypes.byref(limits), ctypes.sizeof(limits)):
        error = ctypes.WinError(ctypes.get_last_error())
        api.CloseHandle(job)
        raise error
    return api, job


def run(argv, cwd, timeout, error_directory):
    """Return exit code; on timeout/interrupt also stop owned descendants.

    Windows gates a wrapper on stdin until job assignment succeeds, so user code
    cannot spawn children before containment. POSIX uses a new process group.
    Checks are noninteractive; they must not start persistent services.
    """
    if os.name != "nt":
        proc = subprocess.Popen(argv, cwd=cwd, stdin=subprocess.DEVNULL, start_new_session=True)
        try:
            return proc.wait(timeout=timeout)
        finally:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait()

    with tempfile.TemporaryDirectory(prefix="process-", dir=error_directory) as scratch:
        return _windows_run(argv, cwd, timeout, Path(scratch) / "launch-error.json")


def _windows_run(argv, cwd, timeout, error_path):
    import ctypes
    api, job = _windows_job()
    proc = None
    wrapper = """import json,subprocess,sys
from pathlib import Path
if sys.stdin.buffer.read(1) != b'G':
    sys.exit(125)
try:
    code = subprocess.call(json.loads(sys.argv[1]), stdin=subprocess.DEVNULL)
except OSError as exc:
    Path(sys.argv[2]).write_text(json.dumps({'errno': exc.errno}), encoding='utf-8')
    sys.exit(125)
sys.exit(code)
"""
    try:
        proc = subprocess.Popen([sys.executable, "-I", "-c", wrapper, json.dumps(argv), str(error_path)],
                                cwd=cwd, stdin=subprocess.PIPE)
        if not api.AssignProcessToJobObject(job, int(proc._handle)):
            raise ctypes.WinError(ctypes.get_last_error())
        proc.stdin.write(b"G")
        proc.stdin.close()
        code = proc.wait(timeout=timeout)
        if error_path.exists():
            error = json.loads(error_path.read_text(encoding="utf-8"))
            raise OSError(error['errno'], "Check executable could not be started")
        return code
    finally:
        # Closing a kill-on-close job also catches children whose parent exited.
        api.CloseHandle(job)
        if proc is not None:
            if proc.stdin and not proc.stdin.closed:
                proc.stdin.close()
            if proc.poll() is None:
                proc.kill()
            proc.wait()
