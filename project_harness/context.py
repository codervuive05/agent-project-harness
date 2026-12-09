"""Session-scoped selective reads with explicit receipts; no hidden model memory."""
from pathlib import Path
import uuid

from .storage import atomic, digest, encode, read_json, safe_path
from .tasks import active_task, identifier
from .source import extract


def recipe(root, task):
    from .cli import bindings
    paths = [".harness/router.md", f".harness/tasks/{task['id']}.md", ".harness/project.md"]
    if (root / ".harness/decisions.md").exists():
        paths.append(".harness/decisions.md")
    paths += [f".harness/{x}.md" for x in task.get("modules", [])]
    paths += task.get("read_files", [])
    items = []
    for rel in dict.fromkeys(paths):
        path = safe_path(root, rel)
        items.append({"key": rel, "path": str(path), "exists": path.is_file(), "kind": "project"})
    groups = {}
    for selection in task.get('read_ranges', []):
        groups.setdefault(selection['path'], []).append(selection)
    for rel, selections in groups.items():
        selections = sorted(selections, key=lambda x: x['start'])
        path = safe_path(root, rel)
        suffix = ','.join(f"L{x['start']}-L{x['end']}" for x in selections)
        items.append({'key': f'{rel}#{suffix}', 'path': str(path), 'exists': path.is_file(),
                      'kind': 'excerpt', 'selections': selections})
    local = bindings(root)
    for skill in task.get("skills", []):
        bound = local.get(skill["name"], {})
        path = Path(bound.get("path", ""))
        items.append({"key": "skill:" + skill["name"], "path": str(path), "exists": path.is_file(),
                      "kind": "skill", "expected_sha256": bound.get("sha256")})
    return items


def validate_context_options(session, budget):
    identifier(session)
    if not 256 <= budget <= 2_000_000:
        raise ValueError("Byte budget must be 256..2000000")


def context(root, session, budget, receipts=(), reset=False, only=()):
    validate_context_options(session, budget)
    ledger_path = safe_path(root, f".harness/local/sessions/{session}.json")
    ledger = {"schema": 1, "seen": {}} if reset or not ledger_path.exists() else read_json(ledger_path)
    if reset:
        ledger["tool_epoch"] = uuid.uuid4().hex
    if ledger.get("schema") != 1:
        raise ValueError("Unsupported context ledger")
    # A receipt is acknowledged only after the caller consumed that exact content.
    for receipt in receipts:
        key, separator, value = receipt.rpartition("@")
        if not separator or len(value) != 64:
            raise ValueError("Receipt format: key@sha256")
        if ledger.get("offered", {}).get(key) != value:
            raise ValueError("Receipt was not offered by this session")
        ledger["seen"][key] = value
    task = active_task(root)
    items = recipe(root, task)
    if only:
        keys = {x["key"] for x in items}
        if not set(only).issubset(keys):
            raise ValueError("--only must name a key from the active task recipe")
        items = [x for x in items if x["key"] in only]
    emitted, unchanged, deferred, missing, drift = [], [], [], [], []
    used = total = 0
    for item in items:
        if not item["exists"]:
            missing.append(item["key"])
            continue
        raw = Path(item["path"]).read_bytes()
        metadata = {}
        if item['kind'] == 'excerpt':
            selections = item['selections']
            chunks = [extract(root, selection, raw) for selection in selections]
            if len(chunks) == 1:
                raw = chunks[0]
                source = selections[0]
            else:
                raw = b'\n'.join(f"--- lines {s['start']}-{s['end']} ---\n".encode()+chunk
                                 for s, chunk in zip(selections, chunks))
                source = {'path': selections[0]['path'], 'sha256': selections[0]['sha256'],
                          'ranges': [{k: s[k] for k in ('start', 'end', 'reason')} for s in selections]}
            # Whole-file pin invalidates every excerpt even for changes outside its lines.
            sha = selections[0]['sha256']
            metadata = {'source': source, 'partial': True}
        else:
            sha = digest(raw)
        total += len(raw)
        if item["kind"] == "skill" and sha != item["expected_sha256"]:
            drift.append(item["key"])
            continue
        if ledger["seen"].get(item["key"]) == sha:
            unchanged.append(item["key"])
            continue
        if used + len(raw) > budget:
            deferred.append({"key": item["key"], "bytes": len(raw), "reason": "budget; request this key with --only and sufficient --budget"})
            continue
        text = raw.decode("utf-8-sig")
        emitted.append({"key": item["key"], "text": text, "receipt": item["key"] + "@" + sha, **metadata})
        used += len(raw)
        ledger.setdefault("offered", {})[item["key"]] = sha
    atomic(ledger_path, encode(ledger))
    from .tools import observations
    return {"session": session,
            "skill_roles": [{k: x[k] for k in ("name", "role", "reason")} for x in task.get("skills", [])],
            "required_tools": task.get("tools", []),
            "tool_observations": observations(root, session, task.get("tools", [])), "files": emitted, "unchanged_acknowledged": unchanged,
            "deferred": deferred, "missing": missing, "changed_skills_requiring_review": drift,
            "content_bytes_emitted": used, "recipe_bytes": total,
            "note": "Bytes, not tokens. Excerpts are partial: inspect dependencies/expand when insufficient. Never skip required deferred files. Acknowledge only after reading. NEW session or --reset after new chat/compaction; receipts are not memory."}
