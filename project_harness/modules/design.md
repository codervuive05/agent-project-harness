# Interface design routing

Read for actual UI work. Domain words suggest possibilities; they do not dictate colors, typography, layout or new dependencies.

1. Inspect current design, audience, main action, supported surfaces and interaction states. Preserve confirmed brand decisions for refinements; establish a new direction only when requested or needed for new work.

When the task needs a color decision, check the project's brand and tokens first. If present, search `.harness/local/design-library.md` in the checkout that contains `harness.py`. Search by user-selected name or relevant visual intent and read only matching rows. Judge candidates by audience, mood, surface, semantic roles and contrast on actual foreground/background pairs, including key states. Adapt a candidate or choose a new palette when none fits. A domain name alone is insufficient to choose colors.

When a new color or palette is selected and verified in use, add it to that local library for reuse without asking the user to attach reference files. Search by HEX and color-role combination first. Add an alias to an existing entry if equivalent. Save the name, HEX values, roles, suitable uses and source (or note that it was created for the project). Skip speculative variants and private brand details unless reuse was authorized. Record the project's actual choice separately in project.md.

For typography decisions, search the local Font section by role or name. Check available weights, Vietnamese glyphs and redistribution terms before committing to a font. Record a reusable pairing once after it is verified in the project. Work from existing tokens and type when the task does not change them.

2. Look up selected design capabilities. Choose one lead skill. A suite that coordinates other libraries should not be combined with all those full entry points by default.
3. Verify the selected skill's resource paths and prerequisites. If links are missing, report that limitation and select an available suitable skill or reference. A similarly named skill is not automatically an equivalent replacement.
4. For an operational or diagnostic app, prioritize task hierarchy, readability, image capture/upload, processing, result and uncertain/error states. For a marketing surface, prioritize its communication and conversion goals. Native apps require platform-appropriate guidance.
5. Read only the lead skill and the references needed now. Supporting skills must have a concrete role, such as accessibility or a specific interaction. User intent, accessibility, established product contracts and confirmed project decisions resolve conflicting aesthetic advice.
6. Record the chosen visual system and rationale in project.md, including which choices are provisional. Do not change it on every turn because a different skill suggests a different aesthetic.
7. Verify actual rendered output and relevant input flows at supported viewports. Clearly label unavailable runtime checks; code inspection is not visual verification.
