# Quality and Verification Strategy

> Owner: [name/role] · Last reviewed: [date]

## Quality objectives
| Quality attribute | Baseline | Target | Measurement | Release impact |
|---|---|---|---|---|

## Verification layers
| Layer | What it proves | Tool/command | Required in CI? | Owner |
|---|---|---|---|---|
| Static analysis / formatting | | | | |
| Type checking / compilation | | | | |
| Unit | | | | |
| Component | | | | |
| Integration / contract | | | | |
| End-to-end | | | | |
| Accessibility | | | | |
| Security / dependency / secrets | | | | |
| Performance / load | | | | |
| Backup / restore / rollback | | | | |

## Test data and environment
- Synthetic or anonymized test data:
- Environment parity and limitations:
- External services and test doubles:
- Secrets and access restrictions:

## Acceptance evidence
For each major user journey, specify the initial state, action, expected result, failure/edge cases, and how evidence is captured.

## Independent review
- When required:
- Structural isolation (separate read-only agent/session/human; branch protection & `CODEOWNERS` enforcement for `production`/`high-assurance`):
- Bounded review inputs (immutable original requirements/issue + raw `git diff` + raw test/CI logs; exclude implementer narrative as proof):
- Shared-file check (flag any diff touching `AGENTS.md`, `PROJECT.md`, CI gates, or loosened test assertions):
- Finding severity and blocking policy:

## Baselines and flaky tests
- Existing failures recorded at:
- Flaky test quarantine/ownership:
- Policy for quarantining or deleting tests:

## Completion report
Always report commands run, results, commands not run and why, defects found, unresolved risks, and links/artifacts supporting the claims. Never say a test passed without execution evidence.
