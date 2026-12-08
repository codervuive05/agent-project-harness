# Skill selection evidence

This is a maintained routing policy, not a copy of third-party skill instructions. Read the selected original before executing it. Inventory output remains machine-local; installed count and versions may change.

## Installed design entry points inspected

| Skill | Role / selection boundary | Important interaction |
| --- | --- | --- |
| design-suite | Broad UI coordinator, choosing among Taste, Impeccable and UX research | Its sibling links must resolve; the local install inspected had missing sibling paths, so tasks use an available specialist rather than silently rewrite global skills |
| ui-ux-pro-max | Focused UX research, palette/type research, stack guidance | Small queries; existing design system wins; does not own backend architecture |
| impeccable | UI creation/refinement/audit via context plus one playbook | Scripts/context and render checks; not all playbooks together |
| design-taste-frontend | Company/marketing website direction | Strong composition/motion conventions; not a default for operational diagnosis screens |
| design-taste-frontend-v1 | Compatibility with earlier taste workflow | Only deliberate legacy selection |
| hallmark | New website/page direction | Existing design is excluded unless user names it |
| redesign-existing-projects | Improve an existing UI without rebuilding functionality | Audit → diagnose → targeted fixes; may conflict with another aesthetic lead |
| unslop | Remove identified generic visual patterns | Direction review has its own rules; do not bypass them or apply to already-good work automatically |
| image-to-code | Generate visual references then implement | Generation-first workflow; not a small validation bugfix |
| imagegen-frontend-web | Section image concepts | Image count and generation requirements differ from implementation workflows |
| imagegen-frontend-mobile | Mobile screen images | Explicitly image-only; cannot satisfy app implementation |
| mobile-app-ui-design | Mobile UX flows and surfaces | Platform-specific implementation constraints take precedence over generic prototype styling |
| gpt-taste | Opinionated AIDA/GSAP marketing direction | Explicit selection; a prompt asking for simulated execution never justifies fabricated tool results |
| high-end-visual-design | Opinionated visual system | Explicit selection; do not combine competing aesthetic prescriptions |
| expo-overview | Expo/EAS entry router | Detect SDK; specialized Expo skill only after entry routing |
| skill-creator | Author/validate instruction modules | Progressive disclosure and focused scope |
| skill-installer | External skill installation | Source-specific installer and existing authorization |

These policies summarize inspected entry-point sections, not proof every referenced script or skill has been executed. Other installed skills remain searchable by metadata; `inventory` explicitly labels them as static review only. A plugin cache entry is not proof the plugin is enabled or connected.

## Additional upstream research

The original app checkout is pinned in architecture.md. Further inspection followed `createPiResourceLoader`, `skillCatalog`, `loadOhMyGameSkills` and project-skill discovery. Important distinctions: metadata catalogs vs full skill blocks, project/native skill roots vs staged app-owned skills, user-only invocation, and existing runtime ownership of chat.

The plugin repository at `2919ddb60f8fbaa7c171037f5ba0936fd3e15ff0` explains that the studio collections moved to [ohmygame-skills](https://github.com/WhiteTowerAI/ohmygame-skills). Their actual entry points were read at commit `a5a3593aeae6edd131c281b3e554d06504ebe265`:

- [web-game-studio](https://github.com/WhiteTowerAI/ohmygame-skills/blob/a5a3593aeae6edd131c281b3e554d06504ebe265/collections/web-game-studio/web-game-studio/SKILL.md): classify task before technology; single-domain work goes directly to specialists.
- [game-studio](https://github.com/WhiteTowerAI/ohmygame-skills/blob/a5a3593aeae6edd131c281b3e554d06504ebe265/collections/game-studio/game-studio/SKILL.md): preserve engine, scope and one definition of done across mixed work.
- game-ui-frontend: protect playfield and input; HUD is not a landing page.
- game-playtest / game-qa: real input, affected state transitions and explicit evidence limits.

The harness adopts these decision boundaries without copying production skill bodies or pretending OhMyGame services exist in every project. Runtime-specific private endpoints and automatic context filtering from the app are not transplanted into unrelated hosts.
