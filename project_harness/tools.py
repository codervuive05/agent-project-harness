"""Session-scoped capability observations, not credentials or permanent grants."""
from datetime import datetime, timezone
from .storage import atomic, encode, read_json, safe_path
from .tasks import identifier


def tool_epoch(root, session):
    path = safe_path(root, f".harness/local/sessions/{session}.json")
    return read_json(path).get("tool_epoch") if path.exists() else None


def observe(root, name, session, status, evidence):
    from .cli import load
    identifier(session)
    if name not in {x["name"] for x in load(root).get("tools", [])}:
        raise ValueError("Register the tool in a task or bind-tool before observing it")
    if status not in ("available", "unavailable", "needs-auth") or not evidence.strip():
        raise ValueError("Observation needs status and evidence; never include secrets")
    path = safe_path(root, f".harness/local/tool-observations/{session}.json")
    data = read_json(path) if path.exists() else {}
    data[name] = {"status": status, "evidence": evidence, "at": datetime.now(timezone.utc).isoformat(),
                  "tool_epoch": tool_epoch(root, session),
                  "source": "caller observation; not independently verified by CLI"}
    atomic(path, encode(data))
    return {"name": name, "session": session, **data[name]}


def observations(root, session, tools):
    identifier(session)
    path = safe_path(root, f".harness/local/tool-observations/{session}.json")
    data = read_json(path) if path.exists() else {}
    epoch = tool_epoch(root, session)
    data = {name: item for name, item in data.items() if item.get("tool_epoch") == epoch}
    return [{"name": tool["name"], **data.get(tool["name"], {"status": "unverified", "next": "Discover actual tools/authentication in this runtime before relying on them"})} for tool in tools]
