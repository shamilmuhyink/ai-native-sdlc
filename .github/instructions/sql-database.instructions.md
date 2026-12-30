---
applyTo: "**/*.{sql,ddl}"
---

# SQL and database standards
- Treat schema changes as production API changes; review compatibility and deployment order.
- Use migrations, explicit constraints, parameterized queries, and least-privilege database roles.
- Evaluate indexes against query patterns and write costs; inspect plans for critical queries.
- Avoid unbounded reads, accidental table scans, and long-running transactions.
- Use expand/migrate/contract for rolling deployments; provide rollback or forward-repair strategy.
- Never include production personal data or credentials in fixtures.
