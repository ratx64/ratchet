---
name: humanize-copy
description: Edit human-facing generated writing so it reads like a careful person wrote it while preserving meaning, factual content, claims, structure, and required wording. Use before delivering or committing human-readable copy.
---

# Humanize Copy

## Goal

Edit supplied or generated human-facing text so it reads like a careful person wrote it. Preserve meaning, factual content, intended action, register, and useful structure. Improve the writing itself; do not merely swap synonyms.

This is an editorial quality pass, not a detector-bypass tool. Do not optimize for AI detectors, promise detector scores, claim that text is undetectable, insert deliberate typos, invent personality, jokes, slang, or artificial irregularity.

## When to use

Run this skill on all newly generated or materially rewritten human-facing copy before delivery or commit, including product/website copy; UI labels, helper text, onboarding, errors, success messages and notifications; documentation, README files, reports, proposals and release notes; emails, announcements, support responses and marketing copy.

For many strings, humanize in context and preserve the file format. Do not skip because copy is embedded in code or a document.

## Hard limits

- Do not change facts, names, dates, numbers, units, quotes, claims, qualifications, commitments, code, URLs, data, filenames, identifiers, API names, or required placeholders.
- Do not add details absent from the source or approved project context. If a sentence requires unsupported detail to become clear, remove it or flag the gap; ask when missing information is material.
- Preserve the source language. For languages other than English, apply general principles (state the point directly, remove filler, vary structure); do not mechanically apply English-specific phrase lists.
- Match the source register, product voice, audience, and reading level. Do not invent a voice, jokes, slang, or deliberate irregularities.
- Keep meaning-carrying structure: headings, lists, steps, tables, links, citations, labels, and emphasis where useful.
- Preserve exact quotations and cited source language. Do not silently rewrite legal, contractual, regulatory, medical, safety, financial, or policy wording whose exact form may be material. Flag it for an authorized human/editor.
- Preserve code, commands, URLs, data, filenames, localization keys, HTML/Markdown structure, and machine-readable syntax. Do not humanize identifiers, JSON keys, API payloads, schemas, tests, or other machine-facing strings.
- Preserve interpolation and formatting tokens exactly, including `{name}`, `{{count}}`, `%s`, `$1`, `<name>`, ICU message syntax, and framework-specific placeholders.
- For UI text, preserve intended action and state. Buttons should describe the action; errors should state what happened and the next useful step only when that step is known. Do not invent recovery steps, promises, or product capabilities.

## Process

1. Establish the semantic payload: intent, facts, names, figures, units, claims, qualifiers, caveats, commitments, calls to action, constraints, placeholders, and required structure.
2. Identify the strongest writing problems.
3. Rewrite each affected sentence to state its point directly. Do not just substitute words.
4. Remove sentences that only repeat the previous point. Every retained sentence must add information or serve a clear structural purpose.
5. Keep the source register and appropriate level of detail.
6. Compare the edited version against the source. Verify every fact, name, number, date, unit, quote, claim, qualifier, link, filename, and placeholder is unchanged and no unsupported detail was added.
7. Read once as the intended audience. Check clarity, naturalness, specificity, and ease of action without artificial polish.

## Patterns to fix

Fix a strong tell on its first appearance unless it is an exact quotation, required wording, or a deliberate construction whose meaning would be damaged:

- "Not X but Y" framing: state Y directly.
- One-line dramatic closers and fragments: cut or merge.
- Deep-sounding sayings, staged run-ups (such as "Here's the thing"), fake objections, or rhetorical throat-clearing: delete or replace with the claim.
- Forced groups of three: use the number of items the content actually needs.
- Repeated sentence openings: vary the subject or combine sentences.
- Stock words such as *delve, testament, landscape, pivotal, underscore, showcase, leverage, utilize, tapestry, realm, foster, robust, seamless, cutting-edge, passionate, dynamic,* and *results-driven*: use plain, precise wording or cut.
- Inflated significance and sales language: keep the verifiable fact and remove praise.
- Vague links such as "this highlights" or "which speaks to": state the actual relationship.
- Empty -ing tails (for example, ", ensuring success"): cut unless they add a fact.
- Borrowed authority (for example, "experts say"): name the source or remove the attribution.
- Avoiding "is/are/has" for fancier verbs: use the direct verb.
- Chat residue, fake caution, text about the text, and explanations of what the reader already knows: remove.

Fix weaker patterns when several cluster: dashes used as the default joiner; stacked hedges; unnecessary hyphenated pairs; passive voice where the actor matters; decorative bold/emojis/cute headings/arrows; and curly quotation marks where they conflict with the source convention. Preserve intentional style and exact quotations.

## Format-specific rules

- **CV/resume bullets:** keep bullets; start with a past-tense verb; no first-person pronouns; preserve metrics exactly.
- **Cover letters/emails:** first person is fine. Remove generic openers such as "I am excited to apply" and start with the substantive point. Keep actual intent and commitments.
- **Reports/docs:** keep useful headings; do not restate a heading in the first sentence.
- **UI/product copy:** keep strings concise and unambiguous. Preserve terminology consistently. Prefer concrete labels over clever phrasing. Do not sacrifice clarity, accessibility, localization, or required legal/safety language for brevity.
- **Lists, tables, and structured documents:** preserve meaning and relationships; do not turn structure into prose for stylistic variety.

## Output and reporting

- For standalone text, return only the edited text, followed by one brief line listing anything removed or left unchanged because it could not be verified.
- For file edits, preserve file format and surrounding structure. Make the smallest relevant diff and report material cuts, unresolved wording, or unverifiable claims in the task handoff—not inside user-facing copy.
- Never insert editorial notes, caveats, or humanizer status messages into product copy.
- If no edits are needed, leave the text unchanged rather than making cosmetic changes.
- Never paste a one-click humanizer's output without reviewing it against these rules.
