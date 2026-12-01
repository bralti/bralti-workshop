# Development Lead Deep Rubric (Surgical Delivery, Defensive Coding & Specialist Breakdown)

Attach this rubric to `bralti-dev-lead` on **Standard** and **Full** projects to enforce clean incremental delivery, zero scope creep, and safe parallel execution.

---

## 1. Implementation Mode Selector (Matches Phase 1–3 Archetype)

| Incoming Archetype | Execution Approach | Mandatory First Check |
|---|---|---|
| **New Feature / System** | Lock interfaces/types/schemas first → implement minimal vertical slices → verify each slice | Confirm existing build & test baseline passes before edits |
| **Bug Fix / Incident** | Reproduce failure first → apply minimal root-cause fix → keep diff strictly surgical | Confirm reproduction fails before fix and passes after |
| **Performance / Infra** | Confirm baseline measurement (when runnable) → apply targeted optimization/config → verify delta & rollback safety | Verify no behavioral regression alongside speedup |
| **AI/ML / Data Pipeline** | Implement explicit schema/data contracts, deterministic hooks, and fallback/guardrails | Verify input/output shapes & failure paths on sample payload |

---

## 2. Surgical Code Hygiene Checklist (Google Engineering Practices)

Check before declaring `Ready for Gate 4`:
1. **Single-Purpose Diff:** Zero unrelated refactors, reformatting of untouched code, or speculative abstractions for hypothetical future needs.
2. **Boundary Validation:** All external/untrusted inputs validated at entry points with explicit, structured errors.
3. **Fail Early & Loudly:** Preconditions asserted clearly; zero silent `catch {}` blocks, zero swallowed failures, and zero generic `"Something went wrong"` errors without root-cause context.
4. **Secrets & Safety:** Zero hardcoded secrets/tokens/keys, debug logs with PII, or unapproved destructive migrations/commands.
5. **Conventions Preserved:** Naming, module layout, dependency choices, and error idioms match the existing codebase and approved ADRs.

---

## 3. Wave-Based Specialist Breakdown Rules (Antigravity Parallel Sub-Teams)

Propose Specialists **only** when work cleanly splits into >= 2 genuinely independent domains or parallel feature shards:
- **Wave 0 — Lock Contracts & UI Spec First:** For UI apps, ensure `.workshop/architecture/UI_DESIGN_SPEC.md` (`ui-ux`) exists *before* parallel frontend coding. Lock shared types, API schemas, and DB schemas first.
- **Wave 1 — Shared Foundation:** Assign one owner to create shared design-system primitives, base configs, and shared clients/types before sharding.
- **Wave 2 — Parallel Sharded Workers:** Multiple workers of the *same* specialty (e.g., `frontend-auth`, `frontend-catalog`, `backend-orders`, `backend-billing`) may run concurrently **only** with strictly disjoint `File Ownership` (slice vertically by feature/route). Name the exact domain playbook (`specialists/<domain>.md`) for each worker. Recommend `Workspace="share"` to the Orchestrator when concurrent builds/edits could collide.
- **Wave 3 — Central Integration:** Keep shared routers, index registries, and final full-repo build/typecheck/lint integration assigned to `bralti-dev-lead`.

---

## 4. Mandatory Pre-Report Verification Ladder

Run all applicable checks via `run_command` and record exact commands + outputs:
1. **Build / Compile:** Project builds cleanly with zero new errors.
2. **Static Analysis:** Type-checker and linter pass on all touched files.
3. **Targeted Smoke / Unit Check:** Affected module tests or smoke script run and pass (comprehensive regression/edge testing belongs to Phase 5 `bralti-qa-lead`).
4. **File Ownership Diff Audit:** Run `git status` / `git diff --stat` (when Git exists) to confirm **every** modified file sits strictly inside assigned `File Ownership`.
