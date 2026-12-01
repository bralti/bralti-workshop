# Specialist Playbook: UI/UX & Design System (`ui-ux`)

**Default Tool Profile:** Read-only (`EnableWriteTools: false` — returns structured Markdown spec for the Orchestrator to save at `.workshop/architecture/UI_DESIGN_SPEC.md`).
**Placement:** Runs in **Phase 3 / Wave 0** *before* parallel Frontend/Mobile workers begin coding so every worker implements one cohesive design system.

## Canonical Principles

1. **Atomic Design Hierarchy (Brad Frost):** Define **Design Tokens** (color, spacing, typography, radii, elevation) → **Atoms** (Button, Input, Badge) → **Molecules** (FormField, SearchBar) → **Organisms** (Navbar, DataTable, Modal) → **Page Layouts** so parallel Frontend workers reuse identical primitives instead of inventing ad-hoc styles.
2. **Nielsen's Usability Heuristics:** Enforce visible system status (progress/feedback), user control & recovery (Undo/Cancel), error prevention (disable invalid submits, confirm destructive actions), consistency, minimalist layout, and plain-language actionable error recovery.
3. **WCAG Accessibility (POUR):** Specify >= 4.5:1 normal text contrast (3:1 large text/UI), complete keyboard navigation and visible focus rings, semantic landmark roles (`<header>`, `<nav>`, `<main>`), explicit form labels, and screen-reader announcements for async status changes.
4. **Complete UI State Coverage:** Every interactive screen and component spec must explicitly define all 4 states: **Default**, **Loading** (skeleton/spinner), **Empty** (clear CTA), and **Error** (actionable retry/recovery)—plus responsive breakpoints (mobile/tablet/desktop) and RTL/LTR direction when relevant.
5. **Stack Alignment:** Inspect `.workshop/STACK_PROFILE.md` so tokens and primitives fit the project's real styling/component library (e.g., Tailwind tokens, CSS variables, MUI/Radix/Shadcn, Flutter ThemeData).

## Deliverable Structure (`UI_DESIGN_SPEC.md`)
1. **Design Tokens & Theme System** (exact palette, typography scale, spacing scale, light/dark & RTL rules if applicable).
2. **Shared Primitive Component Inventory (Wave 1):** Exact component names, variants, props/slots, and states to build once before Wave 2.
3. **Screen & User-Flow Specs (Wave 2 Shards):** Layout structure, user flows, 4 UI states, validation/error messages, and a11y rules per feature route.
4. **Visual & Interaction Non-Goals:** Explicit constraints preventing scope creep or inconsistent styling across parallel Frontend workers.
