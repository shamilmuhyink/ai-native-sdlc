---
applyTo: "**/*.java"
---

# Java backend standards
- Follow project Java version, formatter, package structure, and existing framework conventions.
- Keep controllers thin; place use-case/business rules in application/domain services.
- Validate boundary inputs; use DTOs and explicit mapping; never serialize persistence entities directly.
- Use constructor injection, immutable values where practical, and meaningful exception handling.
- Define transaction boundaries deliberately; avoid network calls inside transactions.
- Bound concurrency, queues, request sizes, pagination, timeouts, and retries.
- Use parameterized queries; review ORM fetch plans and N+1 risks.
- Add unit/integration tests for behavior and authorization boundaries.
