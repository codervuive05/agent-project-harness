"""Opt-in, user-owned evidence/game documents and a read-only handoff view."""
from .storage import atomic, digest, encode, read_json, safe_path
from .tasks import active_task


def scaffold(root, kind):
    if kind == "evidence":
        task = active_task(root)
        files = {f".harness/evidence/{task['id']}.json": encode({
            "schema": 1, "task": task['id'], "task_sha256": digest(encode(task)),
            "note": "Caller-authored evidence, not independently verified. No credentials.",
            "criteria": [{"criterion": text, "status": "Not run", "date": "",
                          "source_revision": "", "environment": "", "steps": [],
                          "expected": "", "actual": "", "artifacts": []}
                         for text in task['acceptance']],
        })}
    elif kind == "game":
        files = {
            ".harness/game-design.md": (
                "# Game design\n\n## Player fantasy and core loop\nNot recorded.\n\n"
                "## Controls, win/loss and restart\nNot recorded.\n\n"
                "## First playable slice\nNot recorded.\n\n"
                "## Art direction, audio and asset budget\nNot recorded.\n\n"
                "## Target devices and measured performance\nNot tested. Record device, workload and method.\n"
            ).encode(),
            ".harness/assets.json": encode({"schema": 1, "assets": [],
                "entry_fields": ["id", "source", "license_credit", "original_path", "shipped_path", "integration_status"],
                "note": "Do not invent licenses. Integration requires observing the asset in the built game."}),
        }
    else:
        raise ValueError("Unknown scaffold kind")
    # Validate all paths before any writes; never replace existing user evidence.
    paths = {rel: safe_path(root, rel) for rel in files}
    for rel, path in paths.items():
        if path.exists() and not path.is_file():
            raise ValueError(f"Expected a file: {rel}")
    created, preserved = [], []
    for rel, path in paths.items():
        if path.exists():
            preserved.append(rel)
        else:
            atomic(path, files[rel])
            created.append(rel)
    return {"created": created, "preserved": preserved, "note": "User-owned documents; not loaded into routine context automatically."}


def handoff(root):
    task = active_task(root)
    notes = safe_path(root, ".harness/handoff.md")
    evidence_path = safe_path(root, f".harness/evidence/{task['id']}.json")
    evidence = read_json(evidence_path) if evidence_path.is_file() else None
    return {"task": task['id'], "objective": task['objective'], "acceptance": task['acceptance'],
            "constraints": task.get('constraints', []), "unknowns": task.get('unknowns', []),
            "handoff_notes": notes.read_text(encoding="utf-8-sig") if notes.is_file() else "Not recorded.",
            "evidence": evidence,
            "evidence_matches_task": isinstance(evidence, dict) and evidence.get('task_sha256') == digest(encode(task)),
            "next_action": "Read handoff notes, resolve unfinished criteria and verify against current source.",
            "note": "Read-only snapshot of caller-authored notes/evidence. A matching task hash does not prove current source or completion. Missing evidence means not recorded."}
