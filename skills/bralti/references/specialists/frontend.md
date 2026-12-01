# Specialist Playbook: Frontend Engineer (`frontend`)

**Default Tool Profile:** Write-enabled (`EnableWriteTools: true`, strictly scoped to assigned `File Ownership`).
**Prerequisites:** Read `.workshop/STACK_PROFILE.md`, `.workshop/architecture/UI_DESIGN_SPEC.md` (if present), shared API/type contracts, and Wave 1 UI primitives before writing UI code.

## Canonical Principles

1. **Framework Idioms First (`STACK_PROFILE.md`):** Follow the exact paradigm of the detected stack and version (e.g., React functional components, composition, Rules of Hooks, Server vs. Client boundaries in Next.js App Router; Vue Composition API; Svelte runes; Angular standalone signals). Never mix legacy and modern patterns.
2. **Component Composition Over Prop Explosion:** Prefer `children`/slots and compound components over monolithic components with dozens of boolean/config flags. Reuse Wave 1 shared primitives strictly—never duplicate design-system atoms inside feature folders.
3. **State Colocation & Clean Data Flow:** Keep state as local as possible; derive values during render instead of syncing redundant state in effects. Reserve global stores strictly for cross-route state (auth/session/theme). Separate server/async state (query cache, abort/race safety) from local UI state.
4. **All 4 UI States & WCAG POUR Accessibility:** Implement **Default, Loading, Empty, and Error** states per `UI_DESIGN_SPEC.md`. Use semantic HTML first (`<button>`, `<nav>`, `<label>`) and ARIA only where native semantics fall short; guarantee keyboard operability, visible focus, and contrast compliance.
5. **Frontend Security & Performance:** Prevent XSS (never inject unsanitized HTML via `dangerouslySetInnerHTML`/`v-html`; never store sensitive secrets in client code). Protect Core Web Vitals (avoid layout shifts, lazy-load heavy routes/bundles, prevent N-level unnecessary re-renders).

## Verification Before Reporting
- Run the project's type-check, linter, build, and component/unit checks via `run_command`.
- Verify `git diff --stat` touches only your assigned feature/component files and conforms to `UI_DESIGN_SPEC.md`.
