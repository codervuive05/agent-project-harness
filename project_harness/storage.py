"""Conservative project writes with managed-block conflict detection."""
import hashlib
import json
import os
from contextlib import contextmanager
from pathlib import Path
import uuid

START = "<!-- project-harness:start -->"
END = "<!-- project-harness:end -->"


def digest(data):
    # Managed assets are text: Git's Windows CRLF conversion is not a user edit.
    return hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + "\n").encode("utf-8")


def safe_path(root, relative):
    rel = Path(relative)
    if rel.is_absolute() or ".." in rel.parts or rel.drive:
        raise ValueError(f"Unsafe managed path: {relative}")
    result = root / rel
    if not result.resolve().is_relative_to(root.resolve()):
        raise ValueError(f"Path escapes project: {relative}")
    current = root
    for part in rel.parts:
        current = current / part
        if current.is_symlink() or getattr(current, "is_junction", lambda: False)():
            raise ValueError(f"Linked managed path refused: {relative}")
    return result


def atomic(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    try:
        temp.write_bytes(data)
        os.replace(temp, path)
    finally:
        if temp.exists():
            temp.unlink()


def get_block(data):
    start, end = START.encode(), END.encode()
    if data.count(start) != data.count(end) or data.count(start) > 1:
        raise ValueError("Malformed or duplicate managed block")
    if start not in data:
        return None
    a, b = data.index(start), data.index(end) + len(end)
    if a >= b:
        raise ValueError("Reversed managed block")
    return data[a:b]


def merge_block(data, block):
    old = get_block(data)
    return data.replace(old, block, 1) if old else data + (b"\n\n" if data else b"") + block + b"\n"


@contextmanager
def lock(root):
    path = safe_path(root, ".harness/lock")
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        handle = path.open("x")
    except FileExistsError:
        raise ValueError("Another writer or stale .harness/lock exists; inspect before removing")
    try:
        handle.write(str(os.getpid()))
        handle.close()
        yield
    finally:
        path.unlink(missing_ok=True)


def apply(root, state, files, blocks):
    """Preflight every conflict; per-file atomic, not a multi-file transaction."""
    managed = dict(state.get("managed", {}))
    pending = []
    for rel, payload in {**files, **blocks}.items():
        target = safe_path(root, rel)
        exists = target.exists()
        before = target.read_bytes() if exists else b""
        block = rel in blocks
        actual = get_block(before) if block else (before if exists else None)
        expected = managed.get(rel)
        if expected and actual is not None and digest(actual) != expected["sha256"]:
            raise ValueError(f"Locally edited managed content: {rel}. Preserve it and reconcile manually.")
        if not expected and actual is not None:
            raise ValueError(f"Unmanaged content already exists: {rel}; refusing adoption/overwrite")
        after = merge_block(before, payload) if block else payload
        pending.append((target, before if exists else None, after))
        managed[rel] = {"sha256": digest(payload), "kind": "block" if block else "file"}
    # Catch edits made during preflight. Other editors should still avoid simultaneous writes.
    for target, before, _ in pending:
        current = target.read_bytes() if target.exists() else None
        if current != before:
            raise ValueError(f"Concurrent change: {target.name}")
    for target, before, after in pending:
        if before != after:
            atomic(target, after)
    state["managed"] = managed
    atomic(safe_path(root, ".harness/manifest.json"), encode(state))
