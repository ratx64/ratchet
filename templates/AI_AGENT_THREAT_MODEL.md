# AI Agent and Tooling Threat Model

> Scope: coding agents, subagents, skills, hooks, MCP servers, plugins, persistent memory, browser access, retrieval sources, cloud workers, and CI agents.  
> Baseline references: OWASP Agentic AI Threats & Mitigations (`T1–T15`), OWASP Top 10 for Agentic Applications (`ASI01–ASI10`), and NIST AI RMF Agentic Profile / AI Agent Standards Initiative.  
> Owner: [name/role] · Last reviewed: [date] · Profile: [profile]

## 1. Assets and security goals

| Asset | Confidentiality need | Integrity need | Availability need | Owner |
|---|---|---|---|---|
| Source code / intellectual property | | | | |
| Credentials / signing material | | | | |
| Personal/customer data | | | | |
| Production systems / data | | | | |
| CI/CD and release pipeline | | | | |
| Agent conversations, logs, and persistent memory | | | | |

## 2. Trust boundaries and data flows

Describe local machine, IDE/agent, model provider, cloud workspace, browser, MCP/tool servers, persistent memory stores, Git host, CI, package registries, staging, and production. Mark which data crosses each boundary, the identity used, region, retention, and authorization.

## 3. Agentic threat scenarios

| ID | Baseline Ref | Entry point / source | Threat scenario | Asset/impact | Existing control | Required mitigation/test | Owner | Residual risk |
|---|---|---|---|---|---|---|---|---|
| AI-01 | `T6` / `ASI01` | Retrieved webpage, issue, file, or tool output | Agent goal hijack via indirect prompt injection overrides instructions or redirects actions | | | Separate control from data; enforce tool/permission boundaries; test refusal | | |
| AI-02 | `T2` / `ASI02` | Authorized tools, shell, MCP | Tool misuse: agent chains legitimate tools to delete files, exfiltrate data, or mutate unintended targets | | | Least agency; read-only default; explicit `deny` rules and fail-closed `PreToolUse` hooks | | |
| AI-03 | `T3, T8, T9` / `ASI03` | Identity, tokens, delegation chains | Privilege compromise, identity spoofing, or untraceable delegation across agents/services | | | Short-lived scoped credentials; per-agent non-human identity; tamper-evident action logs | | |
| AI-04 | `ASI04` | Skill, plugin, MCP, or CI action supply chain | Compromised or unpinned extension gains code execution, hook control, or data access | | | Pin immutable SHAs/hashes; review manifests and `allowed-tools`; isolate and keep rollback steps | | |
| AI-05 | `T11` / `ASI05` | Dynamic code/command generation | Unexpected code execution (RCE) on developer workstation or CI runner | | | Ephemeral container/VM sandboxing; OS/filesystem isolation; block symlink/junction escapes | | |
| AI-06 | `T1` / `ASI06` | Cross-session memory, vector store, cached context | Memory and context poisoning persists malicious instructions or false facts across sessions | | | Isolate memory per repo/tenant; validate/expire stored memory; disable cross-session memory in sensitive repos | | |
| AI-07 | `T12, T13` / `ASI07` | Subagents and multi-agent handoffs | Insecure inter-agent communication or compromised subagent poisons coordinator or reviewer | | | Isolated worktrees; bounded read-only reviewer context; treat all subagent output as untrusted until verified | | |
| AI-08 | `T4, T5` / `ASI08` | Autonomous multi-step loops and pipelines | Resource overload (runaway loops/spend) or cascading hallucinations propagating across tools | | | Hard step/turn limits, token/cost circuit breakers, deterministic grounding checks between steps | | |
| AI-09 | `T10, T15` / `ASI09` | Human approval prompts and summaries | HITL alert fatigue or persuasive agent explanations trick humans into approving harmful actions | | | Show raw commands/diffs (not only agent summaries); aggregate noisy prompts; require dual control for irreversible ops | | |
| AI-10 | `T7` / `ASI10` | Long-running or unmonitored autonomy | Behavioral drift or rogue agent deviates from policy or executes irreversible actions | | | Deterministic guardrails (`Deny > Ask > Allow`, fail-closed hooks), kill switch, regression evals | | |
| AI-11 | `T2, T3` | Guardrail & cloud runtime assumptions | Fail-open hooks (e.g., missing script), Auto-review classifier bypass, or cloud-worker residency mismatch | | | Set `"failClosed": true` on deny hooks; never treat Auto-review as a hard security boundary; verify remote region/retention | | |

## 4. Permission design

| Agent / tool | Identity | Read scopes | Write/action scopes | Environment | Enforcement (`deny`/IAM/sandbox) | Approval gate | Expiration/review |
|---|---|---|---|---|---|---|---|

## 5. Safe execution design

- Sandboxing/container/VM boundary:
- Network egress policy:
- Filesystem access policy (including symlink/junction restrictions):
- Secret injection and redaction:
- MCP/plugin allow-list and owner:
- Deterministic tool-call policy (`Deny > Ask > Allow` / `[permission] deny` / fail-closed hooks):
- Persistent memory isolation / disable policy:
- Step, token, and spend circuit breakers:
- Logging, delegation attribution, retention, and audit:
- Cloud worker disposal and cleanup:

## 6. Abuse-case tests

- [ ] Retrieved prompt-injection content cannot override system/project instructions or trigger denied tools (`T6`/`ASI01`).
- [ ] Untrusted tool output cannot authorize a privileged or destructive action (`T2`/`ASI02`).
- [ ] Agent cannot access unapproved secrets, credentials, or paths outside the workspace (including via symlinks/NTFS junctions) (`T3`/`ASI03`/`ASI05`).
- [ ] Destructive, export, spending, and production actions are blocked by deterministic `deny` rules, IAM, or fail-closed hooks—not prose or Auto-review alone (`T2`/`ASI02`/`ASI10`).
- [ ] A broken or missing deny-hook script fails closed rather than silently permitting execution.
- [ ] Disabled or unapproved MCP servers and plugins cannot be invoked (`ASI04`).
- [ ] Persistent memory cannot carry poisoned instructions across trust boundaries (`T1`/`ASI06`).
- [ ] Subagent outputs and implementer summaries are treated as untrusted; independent reviewer reads raw diff and immutable requirements (`T12`/`ASI07`/`ASI09`).
- [ ] Runaway loop and spend caps terminate execution before quota/cost thresholds are exceeded (`T4`/`ASI08`).
- [ ] Logs and artifacts contain no secrets or restricted personal data, and record actor/tool attribution (`T8`).

Record the test method, environment, evidence link, result, and date for every checked item.

## 7. Residual risk and acceptance

- Unmitigated threats:
- Compensating controls:
- Risk accepting owner:
- Approval evidence:
- Expiration/review date:

This worksheet is a design aid, not proof that controls are implemented or a substitute for specialist security review.
