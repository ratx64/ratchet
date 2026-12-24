# Project Kickoff Prompt (short entry point)

Read `AGENTS.md`, `PROJECT.md`, and `prompts/START_PROJECT.md` completely. Confirm the current development environment and which project instructions and skills it has actually loaded. Then execute the full kickoff workflow in `START_PROJECT.md`.

Inspect the real repository and original evidence before proposing a stack or writing broad implementation code. Preserve all existing user changes. Separate observed facts, inferences, assumptions, and unknowns. Define measurable user outcomes, scope/non-goals, data/security boundaries, approval requirements, architecture trade-offs, and independent verification evidence.

Use the smallest-complete-change ladder: YAGNI → reuse → standard library/native platform → existing dependency → minimum new code. Only install specialist tools that fit the project. If there is a visual interface, establish a distinct design direction before coding and use the frontend workflow in `AGENTS.md` and `README.md`. Run `humanize-copy` on all newly generated or materially rewritten human-facing copy while preserving every fact, claim, number, name, quote, URL, placeholder, and required exact wording.

Create only project documents whose conditions apply. Establish real test/build/security/CI commands by inspecting the repository; do not invent commands. Define how an independent reviewer and real execution harness will verify the first vertical slice. Require human approval for destructive or irreversible operations, production changes, high-risk migrations, permissions/secrets changes, restricted data exports, and external spending.

Do not begin broad feature implementation. Return the kickoff report specified at the end of `START_PROJECT.md`, listing evidence, unknowns, proposed foundation, files changed, checks run, and decisions requiring my approval.
