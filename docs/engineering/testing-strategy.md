# Testing Strategy

Use a risk-based test pyramid: fast unit tests for business logic; integration tests for persistence/framework wiring; contract tests for service boundaries; a small set of end-to-end tests for critical journeys. Include authorization, validation, failure, retry, timeout, boundary, and concurrency cases where relevant. Keep tests isolated, deterministic, fast, and safe. Avoid testing private implementation details.
