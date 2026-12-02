# Independent Reviewer Deep Rubric (IV&V, Chain-of-Evidence & Anti-Bias Protocol)

Attach this rubric to `bralti-reviewer` alongside `quality-gates.md` on **Standard** and **Full** projects to eliminate both rubber-stamping and noisy nitpicking.

---

## 1. Anti-Bias Guardrails (LLM-as-a-Judge Hygiene)

Run these 4 mental checks before finalizing any Gate recommendation:
1. **Strip Tone & Length (Verbosity / Sycophancy Check):** Ignore confident language, long summaries, and *"All checks passed!"* claims. Ask: *Where is the raw file/log proof?*
2. **Proof-of-Read Check (Anti-Hallucination):** Every finding and every `Verified` row must point to an exact file path and line/section you actually read. Never guess unseen code.
3. **No Bikeshedding (Google `eng-practices`):** Before marking any finding `Critical` or `Major`, verify it threatens correctness, security, data integrity, maintainability, `[Must]` requirements, or gate evidence—otherwise downgrade to non-blocking `Minor (Nit)`.
4. **Deterministic Override Rule:** A failing or absent mandatory build/lint/test check automatically blocks `PASS` regardless of author narrative.

---

## 2. Cross-Gate Red-Flag Cheat Sheet (Falsification Triggers)

Watch specifically for these highest-frequency failure patterns per Gate:

| Gate | High-Risk Red Flags (Auto-Check!) |
|---|---|
| **Gate 1 (Problem Analysis)** | Vague unquantified terms (*fast/scalable/secure*), disguised solution without root need, missing negative/error paths, unowned unknowns |
| **Gate 2 (Research)** | Major choice backed only by T3 SEO blogs, missing Baseline comparison, zero counter-evidence/limitations, fabricated version/API claims |
| **Gate 3 (Architecture)** | Unjustified over-engineering/extra services, missing rollback/migration plan, missing STRIDE/timeouts/idempotency, unflagged Section 7 approval trigger |
| **Gate 4 (Implementation)** | Silent architecture drift, edits outside `File Ownership`, swallowed errors (`catch {}`), hardcoded secrets, test-only security/privilege bypass flags left undocumented, claimed build/check with no observed output |
| **Gate 5 (Testing)** | QA edited production code to pass tests, weakened/skipped assertions, happy-path-only suite, mocked-away SUT, **disabled/mocked prod security/OS guard (`Unproven Trust Boundary`) with no mandatory Live Smoke Test**, hardcoded `sleep()` waits |
| **Gate 6 (Evaluation)** | Vanity metrics instead of GQM, misleading averages hiding tail stalls, **`Achieved` verdict awarded despite an unexecuted `[Must]` `Unproven Trust Boundary` Live Smoke Test** or unmet `AC-*` |

---

## 3. Re-Review Protocol (Remediation Cycles 1 & 2)

When auditing a deliverable after a prior `FAIL` (Circuit Breaker attempt 1 or 2):
1. Audit **every prior `Critical` and `Major` finding** individually (`Resolved` / `Still Open` / `Masked/Bypassed`).
2. Inspect modified areas for **regressions** introduced by the fix.
3. If an author "fixed" a failure by deleting a test, relaxing a `[Must]` criterion without user approval, or ignoring root cause, keep status **`FAIL`** and flag the bypass explicitly to the Orchestrator.
