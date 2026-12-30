---
applyTo: "**/*.{ts,html,scss,css}"
---

# Angular frontend standards
- Use the Angular version and patterns already adopted by the project; do not migrate frameworks opportunistically.
- Prefer standalone APIs/signals where compatible with the existing baseline.
- Keep components focused; move reusable domain behavior into services or feature-level utilities when justified.
- Use typed forms, strict TypeScript, accessible semantics, and explicit loading/error/empty states.
- Unsubscribe or use lifecycle-aware async patterns; avoid unmanaged subscriptions and shared mutable state.
- Enforce authorization on the backend; frontend guards are UX, not security boundaries.
- Test observable behavior and important accessibility/error states.
