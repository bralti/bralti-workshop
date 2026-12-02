# Quality Gates & Independent Verification Protocol

Every major phase in **Standard** and **Full** tiers (and risky changes in **Lite**) must pass an evidence-backed Quality Gate before dependent work proceeds.

---

## 1. Gate Status Definitions

| Status | Meaning | Next Action |
|---|---|---|
| **PASS** | All mandatory criteria satisfied and verified by observable evidence. | Advance to next phase; update `.workshop/STATE.md`. |
| **PASS WITH ACTIONS** | Core criteria met; only documented non-critical follow-ups remain and do not endanger downstream phases. | Record action items in `STATE.md` and proceed. |
| **BLOCKED** | Missing external input, unresolved dependency, or pending user approval. | Pause affected workstream; record blocker; escalate or await input. |
| **FAIL** | One or more critical acceptance criteria unsatisfied or contradicted by evidence. | Enter remediation cycle (max 2 attempts; escalate on 2nd failure). |

---

## 2. Independent Review Protocol (`bralti-reviewer`)

An author's "done" message is **never** proof of correctness.

### When Independent Review Is Mandatory (Quota-Conscious Scaling)
- **Full tier (`--full`):** Required for all 6 Quality Gates.
- **Standard tier (`--standard`, Default):** Consolidated into **2 high-leverage independent reviews** to conserve quota without sacrificing verification: **(1) Post-Architecture Gate 3** (if architecture changed) and **(2) Combined Implementation + Testing Gate 4/5** before delivery.
- **Lite tier (`--lite`):** Required whenever changes touch security, auth, OS/privilege boundaries, persistence/migrations, public APIs, or concurrency.

### How to Run an Independent Review
1. Dispatch **`bralti-reviewer`** (strictly read-only subagent that did **not** author the deliverable) with the active Gate checklist embedded inline inside its `SystemPrompt` at `define_subagent` time.
2. Pass **exact concrete file paths** (never unexpanded globs like `src/**`) to:
   - `.workshop/PROJECT_BRIEF.md` (or original task acceptance criteria),
   - The exact deliverable files, diffs, and execution logs to inspect.
3. Require `bralti-reviewer` to return a condensed digest with:
   - **Verified Evidence** (what was actually inspected),
   - **Findings** classified as `Critical` (blocks PASS), `Major` (needs fix or documented justification), or `Minor` (non-blocking action item),
   - **Recommended Gate Status**.
4. The **Orchestrator** reviews the deliverable + `bralti-reviewer` report and records the final Gate Decision in `.workshop/STATE.md`.

### Non-Negotiable Integrity Rules
- Never approve a gate solely because the authoring Lead recommended approval.
- Never label self-review as independent review.
- If independent review cannot run due to platform limits, disclose the gap explicitly and never claim the independent-review requirement was satisfied.

---

## 3. Phase Gate Checklists

### Gate 1: Problem Analysis (`bralti-problem-analyst`)
- [ ] **Problem space preserved:** Root problem is separated from premature solutions (while preserving user-mandated constraints).
- [ ] **Codebase reality verified:** Relevant workspace files/behaviors were inspected and cross-checked against the brief.
- [ ] **Atomic & unambiguous (ISO 29148):** Requirements express one testable thought each; zero unquantified subjective terms (*"fast"*, *"scalable"*, *"user-friendly"*, *"robust"*).
- [ ] **Verifiable:** Every requirement/acceptance criterion has an explicit verification method (`Test`, `Inspection`, `Measurement`, or `Demo`).
- [ ] **Negative & boundary paths covered:** Error states, failure modes, and out-of-scope boundaries are explicit.
- [ ] **Set consistency & TBDs:** Zero contradictions across requirements; unknowns are explicitly marked `TBD` with owner/phase rather than guessed.

### Gate 2: Research (`bralti-research-lead`)
- [ ] **Decision-driven:** Research directly resolves Phase 1 `TBD-*` and open technical decisions (zero irrelevant filler).
- [ ] **Source authority & recency:** Key claims cite verifiable T1/T2 sources (official docs, specs, papers, repo evidence) with checked versions/dates; no major recommendation rests solely on T3 SEO/marketing sources.
- [ ] **Fair comparison with Baseline:** Major choices evaluate the existing stack (Baseline) plus >= 2 alternatives using criteria anchored to Phase 1 priorities, including "Why Not" for rejected options.
- [ ] **Disconfirming evidence & limitations:** Production risks, trade-offs, version caveats, lock-in, and conflicting findings are disclosed honestly.
- [ ] **Spikes flagged for unprovable claims:** Any critical unknown that documentation cannot prove is flagged as a time-boxed Spike rather than guessed.

### Gate 3: Architecture Design (`bralti-system-architect`)
- [ ] **Traceability & simplicity:** Every `[Must]` requirement maps to architectural components with the simplest viable structure (explicit trade-offs documented; zero unnecessary layers/services).
- [ ] **Clear contracts & boundaries (C4 L1–L3):** Components, interfaces, APIs, data flows, and trust boundaries are concrete and handoff-ready (disjoint file ownership proposed for Phase 4; no brittle C4 L4 bloat).
- [ ] **Security & failure resilience:** Proportionate STRIDE controls, dependency failure handling (timeouts/retries/idempotency/SPOFs), and safe migration/rollback strategy are specified.
- [ ] **Verifiable Fitness Functions:** Critical `NFR-*` and architectural constraints have concrete objective checks defined for QA/Evaluation.
- [ ] **Traceable ADRs & approvals:** Significant decisions captured in MADR ADRs referencing Phase 2 "Why Not" alternatives; any Section 7 approval triggers explicitly flagged for user sign-off.

### Gate 4: Implementation (`bralti-dev-lead`)
- [ ] **Design fidelity & scope:** Code implements approved Phase 3 contracts/ADRs cleanly; any minor deviations documented and justified; zero unrelated refactors or silent redesigns.
- [ ] **File ownership & safety:** `git diff --stat` confirms edits stay strictly inside assigned `File Ownership`; unrelated code preserved; zero hardcoded secrets or PII leaks.
- [ ] **Defensive coding:** Boundary validation and explicit fail-early error handling applied (no swallowed errors or misleading defaults).
- [ ] **Verified builds & checks:** Real build, type-check, linter, and targeted smoke/unit commands were executed and passed (exact commands + observed outputs recorded).
- [ ] **QA handoff ready:** Risky paths, edge cases, migrations/configs, and Phase 3 Fitness Functions documented for `bralti-qa-lead`.

### Gate 5: Testing (`bralti-qa-lead`)
- [ ] **Risk-based coverage (ISTQB):** Tests map directly to `AC-*`, Phase 3 Fitness Functions, negative/error paths, boundaries (EP/BVA), state transitions, and regression risks—not just happy paths.
- [ ] **Tests-only integrity:** `git diff --stat` confirms QA touched **only** test/verification files—zero silent production code edits and zero weakened/skipped assertions.
- [ ] **Deterministic & meaningful suites (F.I.R.S.T. / AAA):** Tests assert observable behavior with real failure power (no mocked-away SUT, no hardcoded `sleep()` timers, no shared mutable state).
- [ ] **Real execution evidence:** Relevant test commands were actually executed via `run_command` with recorded pass/fail/skip counts and outputs.
- [ ] **Defects, Mock-Gaps & Live Smoke Tests disclosed:** All critical/major defects resolved and re-verified; every production security/OS/privilege guard disabled or mocked in tests is flagged as an **`Unproven Trust Boundary`** paired with a concrete runnable **Live Post-Install Smoke Test** command; untested areas disclosed honestly for Phase 6.

### Gate 6: Evaluation (`bralti-eval-lead`)
- [ ] **Outcome-based validation (IEEE 1012 + GQM):** Every original objective, `[Must]` requirement, `AC-*`, and Phase 3 Fitness Function is scored against real observed evidence (zero vanity metrics).
- [ ] **Benchmarking & metric rigor:** Performance/quality claims use tail percentiles (`p50/p95/p99`) and matched baselines with confounding factors disclosed, or explicitly marked `Not Measured`.
- [ ] **Failure-slice & operational readiness:** Any gap is attributed cleanly to its root phase/environment; rollback viability, observability, and impact of Phase 5 `Untested Areas` and `Unproven Trust Boundaries` are assessed honestly.
- [ ] **No code edits & clean separation:** Zero source-code edits by Evaluation Lead; completed verified outcomes are strictly separated from limitations and future recommendations.
- [ ] **Justified final verdict:** Final conclusion (`Achieved` / `Partially Achieved` / `Not Achieved`) is directly supported by the GQM scorecard; `Achieved` is **never** awarded while a `[Must]` **`Unproven Trust Boundary`** awaits its Live Smoke Test.

---

## 4. Remediation & Circuit Breaker Rules

When a Gate returns **FAIL**:
1. Increment the task/gate `Remediation Count` in `.workshop/STATE.md`.
2. Record failing criteria and `bralti-reviewer` findings.
3. If `Remediation Count <= 2`:
   - Assign a specific corrective task addressing root cause (must change approach).
   - Re-run `bralti-reviewer` independently after correction.
4. If the **2nd remediation attempt fails**:
   - **Stop the affected workstream immediately.**
   - Mark the gate `FAIL` or `BLOCKED` in `STATE.md`.
   - Escalate to the user with: (a) what failed across both attempts, (b) verified evidence, and (c) 2–3 concrete decision options.
