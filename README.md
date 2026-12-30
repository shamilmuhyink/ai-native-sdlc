# AI-Native SDLC Workspace

An engineering operating system for AI-assisted software delivery. It provides a canonical agent contract, role-specific agents, reusable skills, language/framework guidance, quality gates, security practices, and operational templates.

## Start here
1. Read [AGENTS.md](AGENTS.md) before making changes.
2. Review [the AI operating model](docs/ai/agent-operating-model.md).
3. Apply the relevant instructions in `.github/instructions/`.
4. Use the skills in `.github/skills/` for discovery, implementation, review, and verification.
5. Run the workspace validator before submitting structural changes.

## Core principles
- Production- and enterprise-minded engineering.
- Minimal, targeted diffs; no unrelated refactoring.
- Prefer simple cohesive modules over over-abstraction.
- Typical source file target: 100–250 lines; review above 300; assess splitting above 400; justify above 500. These are advisory thresholds, not arbitrary splitting rules.
- Security, tests, observability, compatibility, and operability are part of delivery.

## Validation
```bash
python tools/validate_workspace.py --strict
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [quality gates](docs/engineering/quality-gates.md).
