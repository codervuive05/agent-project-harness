"""Execute explicitly supplied verification commands; never arbitrary plugin setup."""
from datetime import datetime, timezone
import subprocess
import uuid

from .storage import atomic, digest, encode, safe_path
from .tasks import identifier
from .processes import run


def run_checks(root, spec, execute):
    if not isinstance(spec, dict):
        raise ValueError("Check spec must be an object")
    identifier(spec.get("id"))
    checks = spec.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("A nonempty checks array is required")
    names = set()
    directories = []
    for item in checks:
        if not isinstance(item, dict):
            raise ValueError("Each check must be an object")
        identifier(item.get("name"))
        if item["name"] in names:
            raise ValueError("Duplicate check name")
        names.add(item["name"])
        argv = item.get("argv")
        if not isinstance(argv, list) or not argv or any(not isinstance(x, str) or not x for x in argv):
            raise ValueError("Check argv must be a nonempty string array")
        timeout = item.get("timeout", 120)
        if isinstance(timeout, bool) or not isinstance(timeout, (int, float)) or not 0 < timeout <= 600:
            raise ValueError("Check timeout must be greater than zero, at most 600 seconds")
        cwd = item.get("cwd", ".")
        if not isinstance(cwd, str) or not cwd.strip():
            raise ValueError("Check cwd must be a nonempty project-relative directory")
        directory = safe_path(root, cwd)
        if not directory.is_dir():
            raise ValueError(f"Check cwd is not a directory: {cwd}")
        directories.append(directory)
    if not execute:
        return {"preview": checks, "note": "Inspect commands; --execute runs them with your current permissions. Not a sandbox."}
    target = safe_path(root, f".harness/local/checks/{spec['id']}-{uuid.uuid4().hex}.json")
    output = {"id": spec["id"], "at": datetime.now(timezone.utc).isoformat(), "results": [],
              "passed": False, "status": "running", "spec_sha256": digest(encode(spec)),
              "report": str(target),
              "scope": "Command outcomes only; not UI/playtest or current-state completion proof."}
    # Prove the actual report can be saved before executing any user command.
    atomic(target, encode(output))
    results = []
    for item, directory in zip(checks, directories):
        outcome = {"name": item["name"], "cwd": directory.relative_to(root).as_posix()}
        try:
            # Keep stdout live; do not automatically store secrets emitted by tools.
            code = run(item["argv"], directory, item.get("timeout", 120), target.parent)
            outcome.update(exit_code=code, status="passed" if code == 0 else "failed")
        except subprocess.TimeoutExpired:
            outcome["status"] = "timeout"
        except OSError as exc:
            outcome.update(status="error", error_type=type(exc).__name__, errno=exc.errno)
        results.append(outcome)
    output.update(results=results, passed=all(x["status"] == "passed" for x in results), status="finished")
    try:
        atomic(target, encode(output))
    except OSError as exc:
        raise ValueError(f"Commands already executed; final report could not be saved ({type(exc).__name__}). "
                         f"Do not blindly rerun. Outcomes: {encode(results).decode().strip()}") from exc
    return output
