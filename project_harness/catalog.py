"""Discover local skill metadata; never run skill code or copy its content."""
import os
import re
from pathlib import Path


def invocation_flag(value):
    """Parse the supported boolean scalar; reject ambiguous permission metadata."""
    match = re.fullmatch(r'''(true|false|"true"|"false"|'true'|'false')(?:\s+#.*)?\s*''', value, re.I)
    if not match:
        raise ValueError("disable-model-invocation must be true or false")
    return match[1].strip("\"'").lower() == "true"


def default_roots(project=None):
    home = Path.home()
    codex = Path(os.environ.get("CODEX_HOME", home / ".codex"))
    roots = ([project / ".agents/skills", project / ".codex/skills", project / ".claude/skills"] if project else [])
    roots += [codex / "skills", home / ".agents/skills"]
    # Inspect only explicit skill subfolders, not plugin account/config files.
    cache = codex / "plugins/cache"
    if cache.is_dir():
        roots.extend(sorted(cache.glob("*/*/*/skills")))
    return roots


def metadata(path):
    # Only frontmatter enters the catalog, not the potentially large skill body.
    with path.open(encoding="utf-8-sig") as stream:
        if stream.readline().strip() != "---":
            return {"name": path.parent.name, "description": "No frontmatter"}
        lines = []
        for line in stream:
            if line.strip() == "---":
                break
            lines.append(line.rstrip())
            if sum(map(len, lines)) > 32768:
                raise ValueError(f"Oversized skill metadata: {path}")
    result = {}
    for key in ("name", "description", "disable-model-invocation"):
        for index, line in enumerate(lines):
            if line.startswith(key + ":"):
                value = line.split(":", 1)[1].strip()
                if key == "disable-model-invocation":
                    result[key] = invocation_flag(value)
                    break
                if value in (">", ">-", "|", "|-"):
                    tail = []
                    for continuation in lines[index + 1:]:
                        if continuation and not continuation[0].isspace():
                            break
                        tail.append(continuation.strip())
                    value = " ".join(tail)
                result[key] = value.strip("\"'")
                break
    return {"name": result.get("name", path.parent.name), "description": result.get("description", "")[:800],
            "user_only": result.get("disable-model-invocation", False)}


def discover(roots):
    items, seen = [], set()
    for priority, root in enumerate(roots):
        if not root.is_dir():
            continue
        for directory, dirs, files in os.walk(root, followlinks=False):
            dirs[:] = [d for d in dirs if d not in ("node_modules", ".git", "__pycache__")
                       and not Path(directory, d).is_symlink() and not getattr(Path(directory, d), "is_junction", lambda: False)()]
            if "SKILL.md" not in files:
                continue
            path = Path(directory, "SKILL.md")
            if path.is_symlink() or str(path.resolve()) in seen:
                continue
            seen.add(str(path.resolve()))
            try:
                item = metadata(path)
                item["path"] = str(path.resolve())
                item["priority"] = priority
                items.append(item)
            except (OSError, UnicodeError, ValueError):
                continue
    return sorted(items, key=lambda x: (x["name"], x["path"]))


def missing_skill_links(path):
    body = path.read_text(encoding="utf-8-sig")
    links = set(re.findall(r"\.\./[\w./-]+SKILL\.md", body))
    return sorted(link for link in links if not (path.parent / link).is_file())
