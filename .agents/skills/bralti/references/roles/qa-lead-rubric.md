# QA Lead Deep Rubric (ISTQB Risk-Based Design, Testing Pyramid/Trophy & Anti-Flaky Rules)

Attach this rubric to `bralti-qa-lead` on **Standard** and **Full** projects to ensure tests catch real defects rather than inflating vanity coverage.

---

## 1. Risk-Based Technique Selector (ISTQB)

Match test design techniques to risk instead of testing blindly:

| Target Surface | Mandatory Technique | What It Catches |
|---|---|---|
| **Inputs, limits, quotas, dates, pagination** | **Equivalence Partitioning + 3-Value BVA** (`min-1, min, min+1`, `max-1, max, max+1`, empty/null) | Off-by-one (`<` vs `<=`), overflow, missing validation |
| **Workflows, auth, orders, sessions, jobs** | **State Transition Testing** (valid + **illegal** transitions) | Duplicate execution, bypassing auth/payment states, race bugs |
| **Multi-condition business rules / policies** | **Decision Table Testing** | Missing rule combinations and contradictory branches |
| **API / Service / DB boundaries** | **Contract & Integration Tests** + negative/timeout/idempotency tests | Serialization mismatches, N+1/DB constraint errors, broken error shapes |

---

## 2. QA Mode Selector (Matches Phase 1–4 Problem Archetype)

| Incoming Archetype | Priority Test Layers | Mandatory Verification Focus |
|---|---|---|
| **New Feature / System** | Testing Trophy/Pyramid (Static + Unit + Integration + critical E2E) | Every `AC-*`, Phase 3 Fitness Functions, auth/error paths, regression |
| **Bug Fix / Incident** | Targeted Regression Test first | Verify regression test **reproduces original failure** (conceptually/historically) and passes with fix + sibling paths unaffected |
| **Performance / Infra** | Config/dry-run validation + smoke/load/rollback checks | Verify non-functional thresholds, health probes, and failure handling |
| **AI/ML / Data Pipeline** | Data-contract assertions + schema/leakage/determinism tests | Verify null/duplicate/malformed inputs, schema guardrails, fallback paths |

---

## 3. Anti-Pattern & Flaky-Test Killer Checklist

Reject any test you write if it exhibits these failure modes:
1. **Mocking Away the System Under Test:** Never mock the core logic being verified; mock only true external boundaries (network, clocks, third-party APIs).
2. **Assert-Free / Mutation-Weak Tests:** Ask *"If a developer flipped `>` to `>=` or deleted an auth check, would this test fail?"* If no, strengthen the assertion.
3. **Hardcoded Sleeps (`sleep(2000)`):** Ban fixed timing delays; use deterministic waits, fake clocks, or event/state assertions.
4. **Shared Mutable State:** Every test must clean up or run in an isolated fixture/transaction so test execution order never changes outcomes (**F.I.R.S.T.**).
5. **Testing Private Internals:** Assert public contracts, DOM/user-visible behavior, HTTP status/body, or persisted state—not private helpers or CSS class names.
6. **Silent Mock / Bypassed-Guard Gap (`Unproven Trust Boundary`):** If a test disables a production security, privilege, OS/Session-0, or ACL/owner check (e.g., `verifyX: false`) because the test runner lacks privileges or live OS state, **explicitly flag it as an `Unproven Trust Boundary`** and write the exact post-install **Live Smoke Test** command required to prove it against the real runtime.

---

## 4. Defect Classification (Severity vs. Priority)

Keep **technical severity** distinct from **urgency**:
- **Critical (Blocks Gate 5):** Data loss/corruption, security/auth bypass, crash, broken `[Must]` `AC-*`, or regression breaking existing core functionality.
- **Major (Blocks Gate 5 unless explicitly waived):** Significant edge-case failure, broken contract/error handling, or failed Fitness Function.
- **Minor (`PASS WITH ACTIONS` candidate):** Cosmetic/non-blocking edge defect with clear workaround and zero safety impact.
