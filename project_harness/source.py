"""Explicit source excerpts, pinned to a whole-file revision; no semantic inference."""
import hashlib
from pathlib import Path
import re

from .storage import safe_path


def source_path(root, relative):
    if not isinstance(relative, str) or not relative.strip():
        raise ValueError('Source path must be a nonempty string')
    path = safe_path(root, relative)
    if any(p.lower() in ('.git', '.aws', 'node_modules') or p.lower().startswith('.env')
           for p in Path(relative).parts):
        raise ValueError(f'Excluded context path: {relative}')
    return path


def validate_ranges(root, ranges, full=()):
    if not isinstance(ranges, list):
        raise ValueError('read_ranges must be an array')
    seen = {}
    full_paths = {source_path(root, p).resolve() for p in full}
    for item in ranges:
        if not isinstance(item, dict) or set(item) != {'path', 'start', 'end', 'sha256', 'reason'}:
            raise ValueError('Each range requires path, start, end, sha256 and reason')
        path = source_path(root, item['path']).resolve()
        if any(p.lower() == '.harness' for p in Path(item['path']).parts) or path.name.lower() in ('agents.md', 'skill.md'):
            raise ValueError('Read instructions in full, not as source excerpts')
        start, end = item['start'], item['end']
        if type(start) is not int or type(end) is not int or start < 1 or end < start:
            raise ValueError('Ranges use inclusive, positive integer line numbers')
        if not isinstance(item['reason'], str) or not item['reason'].strip():
            raise ValueError('Range requires a task-specific reason')
        if not isinstance(item['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', item['sha256']):
            raise ValueError('Range requires a whole-file SHA-256')
        if path in full_paths:
            raise ValueError('Do not request both a full file and its excerpts')
        for a, b in seen.get(path, []):
            if start <= b and end >= a:
                raise ValueError('Source ranges must not overlap')
        seen.setdefault(path, []).append((start, end))


def pin_new_ranges(root, ranges):
    """Pin draft selections without printing code or refreshing existing pins."""
    if not isinstance(ranges, list):
        raise ValueError('read_ranges must be an array')
    hashes = {}
    pinned = []
    for item in ranges:
        if not isinstance(item, dict) or 'path' not in item:
            raise ValueError('Each range requires a path')
        if 'sha256' in item:
            pinned.append(item)
            continue
        path = source_path(root, item['path'])
        if path not in hashes:
            hashes[path] = hashlib.sha256(path.read_bytes()).hexdigest()
        pinned.append({**item, 'sha256': hashes[path]})
    return pinned


def extract(root, item, raw=None):
    raw = source_path(root, item['path']).read_bytes() if raw is None else raw
    sha = hashlib.sha256(raw).hexdigest()
    if sha != item['sha256']:
        raise ValueError(f"Source changed: {item['path']}; review ranges/dependencies and repin with excerpt, or read the full file")
    lines = raw.decode('utf-8-sig').splitlines(keepends=True)
    if item['end'] > len(lines):
        raise ValueError(f"Range exceeds {len(lines)} lines: {item['path']}")
    return ''.join(lines[item['start']-1:item['end']]).encode('utf-8')


def preview(root, path, start, end, reason):
    raw = source_path(root, path).read_bytes()
    item = dict(path=path, start=start, end=end, reason=reason, sha256=hashlib.sha256(raw).hexdigest())
    validate_ranges(root, [item])
    text = extract(root, item, raw).decode('utf-8')
    return {'selection': item, 'text': text,
            'note': 'Partial source only. Inspect callers/dependencies or expand to the full file if evidence is insufficient.'}
