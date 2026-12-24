---
name: eval
description: Design or run regression evaluations for model-driven, retrieval, generative, classification, or agentic product behavior. Use when prompts, models, providers, retrieval sources, tools, or AI behavior materially change.
---

# AI Evaluation

## When applicable

Use for products where model outputs or agent actions are part of the user-visible behavior. Do not impose an AI evaluation harness on ordinary deterministic software without a reason.

## Procedure

1. Read `docs/AI_EVALUATION.md`, `PROJECT.md`, and the feature's original requirements.
2. Record exact model/provider/version, prompt/template version, retrieval corpus/index version, tool schemas/permissions, configuration, and evaluation code revision.
3. Inspect the dataset's source, permissions, representativeness, version, privacy classification, and contamination risk. Prefer synthetic or anonymized data; follow `docs/AI_DATA_POLICY.md`.
4. Build a representative set of normal, boundary, ambiguous, adversarial, and failure cases. Include cases where the correct answer is to ask, abstain, refuse, or request approval.
5. Define measurable rubrics before running the evaluation. Evaluate factual grounding, task success, instruction adherence, relevance, harmful/unsafe behavior, privacy leakage, refusal behavior, tool-call correctness, latency, and cost as relevant.
6. Use deterministic assertions where possible and independent human-labeled/approved references for subjective outputs. Do not use the same model's unreviewed self-rating as the only evaluator.
7. Run baseline and candidate versions on the same dataset/configuration. Report sample sizes, aggregate results, slices, failures, uncertainty, and representative examples.
8. Include regression gates for critical safety/privacy/tool-permission failures, not just average quality.
9. Preserve evaluation artifacts and exact versions so the run can be reproduced.
10. Recommend GO / NO-GO / NEEDS REVIEW based on predeclared thresholds. Do not invent a pass threshold after seeing results.

## Report

- Model/provider and version:
- Prompt/retrieval/tool versions:
- Dataset version and sample count:
- Rubric and thresholds:
- Baseline vs candidate results:
- Critical failures and representative examples:
- Latency/cost:
- Limitations and confidence:
- Release recommendation:

Do not claim an AI feature is reliable from a handful of cherry-picked examples. Evaluation reduces uncertainty; it does not prove all possible outputs are correct.
