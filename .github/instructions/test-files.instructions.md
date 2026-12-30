---
applyTo: "**/*test*.*,**/*spec*.*"
---

# Test standards
- Test behavior and contracts rather than implementation details.
- Keep tests deterministic, isolated, readable, and repeatable.
- Cover normal paths, boundaries, validation, authorization, failures, and regression scenarios.
- Avoid arbitrary sleeps, real external services, shared mutable fixtures, and production secrets.
- Name tests for the scenario and expected outcome; keep setup proportionate.
