# AI Agent Operating Model

## Roles
- **Planner:** requirements, scope, acceptance criteria, risks, validation plan.
- **Implementer:** minimal implementation and tests.
- **Reviewer:** correctness, compatibility, maintainability, operational risks.
- **Security reviewer:** trust boundaries, access control, data protection, abuse cases.

## Workflow
Discover → plan → implement → test → review → report. Keep small tasks lightweight. Use one accountable owner; delegate only separable work. Resolve conflicts against `AGENTS.md` and user intent.

## Human control
Require explicit approval for production deployments, destructive data operations, credential rotation, external publication, and infrastructure mutation. Report tool limitations and actual verification evidence.
