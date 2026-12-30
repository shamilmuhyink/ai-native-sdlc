---
applyTo: "**/*.py"
---

# Python backend standards
- Follow the repository's supported Python version, formatter, typing, and package conventions.
- Add type hints at public boundaries; keep functions cohesive and side effects explicit.
- Validate untrusted inputs and use parameterized database operations.
- Use context managers for resources; configure timeouts and bounded retries.
- Avoid blocking work in async paths; bound task concurrency and queues.
- Keep secrets in environment/secret management, never source control.
- Test success, validation, failure, and async behavior deterministically.
