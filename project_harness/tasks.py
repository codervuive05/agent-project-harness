"""Task contracts authored by the agent; validated before any installation."""
from datetime import datetime, timezone
from pathlib import Path
import re

from .catalog import discover, metadata, missing_skill_links
from .storage import apply, atomic, digest, encode, read_json, safe_path
from .source import source_path, validate_ranges, extract

MODES = {"new", "fix", "refine", "redesign", "architecture", "audit", "discussion"}


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,63}", value):
        raise ValueError("ID must contain lowercase letters, digits or hyphens (1..64)")
    return value


def strings(value, field, required=False):
    if not isinstance(value, list) or any(not isinstance(x, str) or not x.strip() for x in value):
        raise ValueError(f"{field} must be an array of nonempty strings")
    if required and not value:
        raise ValueError(f"{field} cannot be empty")
    return value


def validate(spec, root):
    from .cli import DESCRIPTIONS
    if not isinstance(spec, dict) or spec.get("schema") not in (1, 2):
        raise ValueError("Task schema must be 1 or 2")
    identifier(spec.get("id"))
    for field in ("request", "objective"):
        if not isinstance(spec.get(field), str) or not spec[field].strip():
            raise ValueError(f"Missing {field}")
    if spec.get("mode") not in MODES:
        raise ValueError("Unsupported task mode")
    for field in ("acceptance", "constraints", "assumptions", "unknowns", "modules", "read_files"):
        strings(spec.get(field, []), field, field == "acceptance")
    if any(x not in DESCRIPTIONS for x in spec.get("modules", [])):
        raise ValueError("Unknown task module")
    for relative in spec.get("read_files", []):
        source_path(root, relative)
    validate_ranges(root, spec.get('read_ranges', []), spec.get('read_files', []))
    skills = spec.get("skills", [])
    if not isinstance(skills, list):
        raise ValueError("skills must be an array")
    seen = set()
    for skill in skills:
        if not isinstance(skill, dict) or not all(isinstance(skill.get(k), str) and skill[k].strip() for k in ("name", "reason", "role")):
            raise ValueError("Each skill requires name, reason and role")
        if skill["role"] not in ("lead", "support") or skill["name"] in seen:
            raise ValueError("Invalid or duplicate skill selection")
        if "explicit_invocation" in skill and type(skill["explicit_invocation"]) is not bool:
            raise ValueError("explicit_invocation must be a boolean")
        seen.add(skill["name"])
    if sum(x["role"] == "lead" for x in skills) > 1:
        raise ValueError("Choose at most one lead skill per task")
    tools = spec.get("tools", [])
    if not isinstance(tools, list):
        raise ValueError("tools must be an array")
    for index, tool in enumerate(tools):
        if not isinstance(tool, dict) or not all(isinstance(tool.get(k), str) and tool[k].strip() for k in ("name", "reason")):
            raise ValueError(f'tools[{index}] requires nonempty name and reason')
        if tool.get('kind') not in ('cli', 'plugin', 'mcp'):
            raise ValueError(f'tools[{index}].kind must be cli, plugin, or mcp; use cli for local terminal commands')
    return spec


def template(task_id, request):
    return {"schema": 1, "id": identifier(task_id), "request": request, "objective": request,
            "mode": "discussion", "acceptance": [], "constraints": [], "assumptions": [],
            "unknowns": [], "modules": [], "skills": [], "tools": [], "read_files": [], "read_ranges": []}


def resolve_skills(spec, roots):
    selections = spec.get("skills", [])
    catalog = discover(roots) if any(not item.get("path") for item in selections) else []
    chosen = []
    for selection in selections:
        name = selection["name"]
        if selection.get("path"):
            path = Path(selection["path"]).resolve()
            found = {**metadata(path), "path": str(path)}
            if found["name"] != name:
                raise ValueError(f"Name mismatch for {name}")
        else:
            copies = [x for x in catalog if x["name"] == name]
            if not copies:
                raise ValueError(f"Missing skill {name}; install through its owner workflow before apply")
            priority = min(x["priority"] for x in copies)
            copies = [x for x in copies if x["priority"] == priority]
            if len(copies) != 1:
                raise ValueError(f"Ambiguous skill {name}; specify path in local plan")
            found = copies[0]
        if found.get("user_only") and selection.get("explicit_invocation") is not True:
            raise ValueError(f"{name} requires explicit user invocation")
        missing = missing_skill_links(Path(found["path"]))
        if missing:
            raise ValueError(f"{name} has unresolved references: {', '.join(missing)}. Select an available alternative or repair separately.")
        chosen.append({**selection, "path": found["path"]})
    return chosen


def render(spec):
    # Keep every task-specific obligation; omit empty fields and shared ceremony.
    parts = [f"# Task {spec['id']} ({spec['mode']})", spec['request']]
    if spec['objective'] != spec['request']:
        parts.append("## Objective\n" + spec['objective'])
    if spec['mode'] == 'audit':
        parts.append("Verify and report; do not implement changes unless requested.")
    elif spec['mode'] == 'discussion':
        parts.append("Discuss only; do not implement.")
    for field, heading in [('constraints', 'Constraints'), ('assumptions', 'Assumptions (unconfirmed)'),
                           ('unknowns', 'Unknowns'), ('acceptance', 'Acceptance')]:
        if spec.get(field):
            parts.append(f"## {heading}\n" + "\n".join('- ' + x for x in spec[field]))
    if spec.get('modules'):
        parts.append("Modules: " + ', '.join(f"`{x}.md`" for x in spec['modules']) + '.')
    if spec.get('skills'):
        parts.append("## Skill roles\n" + "\n".join(
            f"- {x['role']}: `{x['name']}` — {x['reason']}" for x in spec['skills']))
    if spec.get('tools'):
        parts.append("## Required tools (verify availability)\n" + "\n".join(
            f"- {x['kind']}: `{x['name']}` — {x['reason']}" for x in spec['tools']))
    return ("\n\n".join(parts) + "\n").encode('utf-8')


def apply_task(root, spec, roots):
    from .cli import bindings, generated, inspect, load, seed_documents
    from . import __version__
    validate(spec, root)
    for selection in spec.get('read_ranges', []):
        extract(root, selection)  # Reject stale/out-of-bounds selections before any write.
    chosen = resolve_skills(spec, roots)
    manifest = safe_path(root, ".harness/manifest.json")
    state = load(root) if manifest.exists() else {"schema": 1, "version": __version__, "modules": [], "skills": [], "tools": [], "managed": {}}
    previous = state.get("active_task")
    state["version"] = __version__
    state["modules"] = list(dict.fromkeys(state["modules"] + spec.get("modules", [])))
    local = bindings(root)
    for selection in chosen:
        name = selection["name"]
        local[name] = {"path": selection["path"], "sha256": digest(Path(selection["path"]).read_bytes())}
        state["skills"] = [x for x in state["skills"] if x["name"] != name] + [{"name": name, "reason": selection["reason"]}]
    for tool in spec.get("tools", []):
        state["tools"] = [x for x in state["tools"] if x["name"] != tool["name"]] + [{k: tool[k] for k in ("name", "kind", "reason")}]
    # Private machine paths never enter portable contracts.
    portable = {k: v for k, v in spec.items() if k in ("schema", "id", "request", "objective", "mode", "acceptance", "constraints", "assumptions", "unknowns", "modules", "read_files", "read_ranges")}
    if spec.get('read_ranges'):
        portable['schema'] = 2  # Older CLIs must reject, not silently omit source excerpts.
    portable["skills"] = [{**{k: x[k] for k in ("name", "reason", "role")},
                           **({"explicit_invocation": True} if x.get("explicit_invocation") else {})} for x in chosen]
    portable["tools"] = [{k: x[k] for k in ("name", "kind", "reason")} for x in spec.get("tools", [])]
    state["active_task"] = spec["id"]
    files, blocks = generated(state)
    files[f".harness/tasks/{spec['id']}.json"] = encode(portable)
    files[f".harness/tasks/{spec['id']}.md"] = render(portable)
    # Preflight local destination before changing managed documents.
    binding_path = safe_path(root, ".harness/local/bindings.json")
    for name in ("project.md", "source-map.md", "handoff.md"):
        safe_path(root, ".harness/" + name)
    apply(root, state, files, blocks)
    atomic(binding_path, encode(local))
    seed_documents(root)
    return {"active_task": spec["id"], "previous_task": previous, "modules": spec.get("modules", []),
            "skills": portable["skills"], "tools": portable["tools"], "stack_evidence": inspect(root)["signals"]}


def active_task(root):
    from .cli import load
    state = load(root)
    name = identifier(state.get("active_task"))
    return validate(read_json(safe_path(root, f".harness/tasks/{name}.json")), root)


def render_decisions(data):
    body = "# Confirmed project decisions\n\n"
    for name, item in data["items"].items():
        if item["kind"] == "decision":
            body += f"## {name}\n{item['text']}\n\nSource/evidence: {item['evidence']}\n\n"
    return body.encode("utf-8")


def record(root, category, key, text, evidence):
    if category not in ("decision", "progress", "evidence", "source"):
        raise ValueError("Unsupported record kind")
    identifier(key)
    if not text.strip() or not evidence.strip():
        raise ValueError("Record requires text and evidence/source")
    path = safe_path(root, ".harness/records.json")
    data = read_json(path) if path.exists() else {"schema": 1, "items": {}}
    if data.get("schema") != 1:
        raise ValueError("Unsupported records schema")
    item_id = category + ":" + key
    old = data["items"].get(item_id)
    if old and old["text"] == text and old["evidence"] == evidence:
        return {"changed": False, "key": item_id}
    if old and category == "decision":
        raise ValueError("Confirmed decision exists; use a new key and explicitly reconcile with the user")
    data["items"][item_id] = {"kind": category, "text": text, "evidence": evidence,
                               "at": datetime.now(timezone.utc).isoformat()}
    # Keep user-owned docs intact; this generated view has conflict hashes.
    from .cli import load
    state = load(root)
    apply(root, state, {".harness/records.json": encode(data), ".harness/decisions.md": render_decisions(data)}, {})
    return {"changed": True, "key": item_id}
