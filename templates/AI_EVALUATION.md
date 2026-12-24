# AI Feature Evaluation Plan

> Owner: [name/role] · Model/provider/version: [exact identifier] · Last reviewed: [date]

## Feature and risk
- User outcome:
- Model-mediated behavior:
- Failure impact:
- Human oversight and fallback:

## Evaluation dataset
- Source and permission to use:
- Synthetic/anonymized strategy:
- Version and sample count:
- Inclusion/exclusion criteria:
- Sensitive data controls:
- Train/eval contamination prevention:

## Evaluation criteria
| Criterion | Rubric / expected behavior | Weight or threshold | Evaluation method | Owner |
|---|---|---|---|---|

Include factuality/grounding, instruction adherence, relevance, harmful output, privacy leakage, refusal behavior, tool-call correctness, robustness, latency, and cost as applicable.

## Regression and adversarial cases
- Golden examples:
- Edge cases:
- Prompt injection / untrusted retrieved content:
- Tool permissions and side effects:
- Ambiguous or missing inputs:
- Provider/model outage and timeout:

## Release thresholds
- Minimum quality thresholds:
- Maximum critical failure rate:
- Cost/latency budget:
- Human-review requirements:
- Rollback trigger:

## Evaluation results
| Version | Dataset version | Metric | Result | Threshold | Pass/fail | Artifact |
|---|---|---|---:|---:|---|---|

## Change policy
Any material change to model/provider/version, prompt, retrieval source, tool, temperature/sampling, guardrail, or data schema must run the relevant regression suite. Record actual evaluated versions and artifacts. Do not rely on model self-assessment as the sole evaluator.
