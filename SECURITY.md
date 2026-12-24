# Security Policy

## Scope

This policy covers the Ratchet (`ratx64/ratchet`) repository itself:

- Validation, synchronization, and release packaging scripts (`scripts/`)
- Canonical skills and mirrors (`.agents/skills/`, `.grok/skills/`, `.claude/skills/`)
- GitHub Actions workflows (`.github/workflows/`)
- Templates and platform guidance (`templates/`, `platforms/`, `docs/`)

Ratchet is a starter governance and workflow framework, not a security certification or runtime enforcement layer. Projects created from this kit must configure their own platform permissions, IAM, sandboxing, branch protection, secret management, and security testing.

## Reporting a Vulnerability

Do not open a public GitHub issue for suspected security vulnerabilities (such as path traversal, archive escape, validator bypasses, unsafe CI workflows, or supply-chain issues).

Instead, report vulnerabilities privately through **GitHub Private Vulnerability Reporting** (under the repository's **Security → Advisories → Report a vulnerability** tab).

Include:

- Affected file(s) and kit version (`VERSION`)
- Concrete reproduction steps or minimal fixture
- Expected vs. observed behavior and security impact
- Suggested fix, if known

## Response Expectations

- Reports are acknowledged on a best-effort basis by repository maintainers.
- Confirmed fixes are validated with regression tests and released in a new version with a `CHANGELOG.md` entry.
- Previously published archives are never silently overwritten; faulty versions are marked superseded.
