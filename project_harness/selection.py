"""Explainable candidates, never semantic authority or an execution permission."""
from pathlib import Path
import re

from .catalog import discover, missing_skill_links

# Manually inspected entry-point roles; external content remains with its owner.
POLICIES = {
    "design-suite": ("ui", ["new", "refine", "redesign"], "Lead coordinator; verify sibling resources; do not load all libraries."),
    "ui-ux-pro-max": ("ui", ["new", "refine", "audit"], "Targeted UX/data research; not backend architecture."),
    "impeccable": ("ui", ["new", "refine", "redesign", "audit"], "Context loader then one playbook; actual render verification."),
    "design-taste-frontend": ("marketing", ["new", "redesign"], "Opinionated company/marketing sites; not default for diagnostic tools."),
    "design-taste-frontend-v1": ("marketing", [], "Legacy compatibility only; explicitly requested."),
    "hallmark": ("marketing", ["new"], "Existing design requires explicit user invocation."),
    "redesign-existing-projects": ("ui", ["redesign"], "Audit and targeted visual upgrades; preserve functionality."),
    "unslop": ("ui", ["redesign"], "Remove generic UI tells; preserve content and respect direction review."),
    "image-to-code": ("image-design", ["new", "redesign"], "Image-first implementation; generation cost and tools required."),
    "imagegen-frontend-web": ("image-design", ["new"], "Section image concepts; do not select for a small CSS fix."),
    "imagegen-frontend-mobile": ("mobile-concept", ["new"], "Images only; does not implement app code."),
    "mobile-app-ui-design": ("mobile", ["new", "refine"], "Mobile flows; preserve native platform and existing stack."),
    "gpt-taste": ("motion-marketing", [], "Strong AIDA/GSAP prescriptions; explicit choice, never fake script execution."),
    "high-end-visual-design": ("marketing", [], "Opinionated visual system; explicit choice, not universal app defaults."),
    "expo-overview": ("expo", ["new", "fix", "refine", "architecture"], "Expo entry router first; specialized Expo skills loaded after it."),
    "skill-creator": ("skills", ["new", "fix", "architecture"], "Author focused instructions and validate progressive disclosure."),
    "skill-installer": ("skills-install", ["new", "fix"], "Install external skills through its documented source workflow."),
    "web-game-studio": ("game", ["new", "architecture"], "Mixed browser-game work; route focused changes directly to specialists."),
    "game-studio": ("game", ["new", "architecture"], "Engine-independent coordinator; preserve runtime and requested scope."),
    "game-qa": ("game", ["fix", "audit"], "Engine-independent evidence; real inputs and affected states, not build-only claims."),
    "game-playtest": ("game", ["fix", "audit"], "OhMyGame game_use preferred; existing runtime automation fallback."),
    "game-ui-frontend": ("game-ui", ["new", "refine"], "Protect playfield and input; do not substitute landing-page composition for HUD."),
}


def select_candidates(items, facets, mode, explicit=()):
    grouped = {}
    for item in items:
        grouped.setdefault(item["name"], []).append(item)
    result = []
    for name, copies in grouped.items():
        policy = POLICIES.get(name)
        requested = name in explicit
        if not requested and (not policy or policy[0] not in facets or mode not in policy[1]):
            continue
        best_priority = min(x.get("priority", 0) for x in copies)
        best = [x for x in copies if x.get("priority", 0) == best_priority]
        item = best[0]
        problems = []
        if len(best) != 1:
            problems.append("ambiguous copies: use an explicit path")
        if item.get("user_only") and not requested:
            problems.append("user-only invocation")
        problems += ["missing " + x for x in missing_skill_links(Path(item["path"]))]
        result.append({**item, "reason": policy[2] if policy else "Explicitly named; inspect scope before use.",
                       "explicit": requested, "problems": problems, "shadowed_copies": len(copies) - len(best)})
    return sorted(result, key=lambda x: (not x["explicit"], bool(x["problems"]), x["name"]))


def review_inventory(roots):
    """Read bounded entry points once; store findings locally, not in every prompt."""
    entries = []
    for item in discover(roots):
        path = Path(item["path"])
        body = path.read_text(encoding="utf-8-sig")
        policy = POLICIES.get(item["name"])
        entries.append({**item, "bytes": path.stat().st_size,
                        "review_level": "curated entry-point policy" if policy else "metadata and static structure only",
                        "policy": policy[2] if policy else None,
                        "headings": re.findall(r"^#{1,3} (.+)$", body, re.M)[:15],
                        "missing_skill_links": missing_skill_links(path),
                        "scripts_declared": bool(re.search(r"scripts/|\bnpx\b|\bpython\b", body)),
                        "hooks_declared": bool(re.search(r"^hooks:", body, re.M))})
    return entries
