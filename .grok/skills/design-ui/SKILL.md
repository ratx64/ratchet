---
name: design-ui
description: Plan, implement, and critique a visual interface using a distinct design direction, minimal implementation, real browser/device verification, accessibility checks, and applicable specialist skills. Use only when the project has a visual interface.
---

# Design and Verify a UI

## Stage 1 — Understand the product

Read `PROJECT.md`, `PRODUCT.md`, and `DESIGN.md` if present. Inspect original user evidence, actual content, current components, brand assets, and existing patterns. Identify the primary user, job, context, constraints, and critical journeys. Never invent product claims or placeholder data that could be mistaken for real data.

## Stage 2 — Establish direction before code

If installed and compatible, use Anthropic's `frontend-design` skill to produce a compact, project-specific plan: visual concept and rationale; palette tokens and contrast intent; typography families/roles and type scale; layout and responsive strategy; component/interaction principles; motion principles including reduced motion; and what would make the direction generic and how this design avoids it.

Compare the proposal to the brief and real product content before implementation. Do not choose fashionable defaults without rationale.

## Stage 3 — Design-system context and critique

If installed, use Impeccable:

- `/impeccable init` for a new interface to establish product/design context.
- `/impeccable document` to document an existing design system.
- Use shaping/critique/audit/polish/type workflows where relevant.

Read and correct generated `PRODUCT.md` and `DESIGN.md`; they are not automatically authoritative.

## Stage 4 — Implement with restraint

Apply the Ponytail ladder: does it need to exist → reuse code → standard library → native platform → existing dependency → minimum new code. Do not add packages or abstractions for visual effects that simple CSS/native controls can provide. Do not use this restraint principle to remove required accessibility, security, error handling, meaningful states, or tests.

Build real flows and states: loading, empty, success, error, disabled, permission denied, validation, and offline/retry where relevant. Keep interface labels specific and consistent. Use `humanize-copy` for new or materially rewritten human-facing text.

## Stage 5 — Verify actual behavior

- Run the app and inspect it in a real browser/device where possible.
- Capture screenshots at representative content-driven breakpoints.
- Test real interactions, form validation, navigation, focus, keyboard use, semantic structure, zoom/reflow, contrast, and reduced motion.
- Use an automated accessibility check as one input; manually inspect relevant screen-reader/keyboard behavior where feasible.
- If installed, run Vercel `web-design-guidelines` against the changed UI files.
- Check performance using actual measurements for the critical path; do not claim speed improvements from visual impression.
- Have a human compare the result to the original design intent and user task.

## Stage 6 — Report honestly

State which specialist skills/tools were actually available and run, which files/flows were inspected, viewports/devices covered, accessibility checks performed, and issues not resolved. A design audit does not replace user testing. A screenshot does not prove interaction or accessibility.
