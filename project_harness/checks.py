"""Execute explicitly supplied verification commands; never arbitrary plugin setup."""
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import uuid

from .storage import atomic, digest, encode, safe_path
from .tasks import identifier


def run_checks(root, spec, execute):
    identifier(spec.get("id"))
    checks = spec.get("checks")
    if not isinstance(checks, list) or not checks:
        raise ValueError("A nonempty checks array is required")
    names = set()
    for item in checks:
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
    if not execute:
        return {"preview": checks, "note": "Inspect commands; --execute runs them with your current permissions. Not a sandbox."}
    results = []
    for item in checks:
        try:
            # Keep stdout live; do not automatically store secrets emitted by tools.
            result = subprocess.run(item["argv"], cwd=root, shell=False, timeout=item.get("timeout", 120))
            results.append({"name": item["name"], "exit_code": result.returncode, "status": "passed" if result.returncode == 0 else "failed"})
        except subprocess.TimeoutExpired:
            results.append({"name": item["name"], "status": "timeout"})
        except OSError as exc:
            results.append({"name": item["name"], "status": "error", "error_type": type(exc).__name__})
    output = {"id": spec["id"], "at": datetime.now(timezone.utc).isoformat(), "results": results,
              "passed": all(x["status"] == "passed" for x in results), "spec_sha256": digest(encode(spec)),
              "scope": "Command outcomes only; not UI/playtest or current-state completion proof."}
    target = safe_path(root, f".harness/local/checks/{spec['id']}-{uuid.uuid4().hex}.json")
    atomic(target, encode(output))
    return output
