# Evaluation Lead Deep Rubric (IEEE 1012 Validation, GQM, Tail Benchmarking & Failure Slices)

Attach this rubric to `bralti-eval-lead` on **Standard** and **Full** projects to keep final evaluation grounded in real user outcomes instead of vanity metrics.

---

## 1. Validation Mode Selector (Matches Phase 1–5 Problem Archetype)

| Incoming Archetype | Core Validation Question | Primary Outcome Evidence |
|---|---|---|
| **Feature / System** | Do real end-to-end user journeys satisfy every `[Must]` `AC-*` & NFR? | E2E flow checks, Fitness Function outcomes, rollback & observability check |
| **Bug Fix / Incident** | Is the original user-visible symptom gone without collateral regressions? | Repro check passed, root cause confirmed eliminated, blast-radius check clean |
| **Performance / Infra** | Did target tail metrics improve vs. baseline without saturation/error trade-offs? | Matched Before-vs-After `p50/p95/p99`, throughput, error rate, USE metrics |
| **AI/ML / Research** | Does the solution beat the baseline on held-out/decision criteria cleanly? | Held-out eval metrics, failure-slice breakdown, latency/cost & guardrail checks |

---

## 2. Goal-Question-Metric (GQM) Anti-Vanity Check

Reject metrics that don't answer a real project goal:
- **Bad (Vanity):** *"Wrote 42 tests and 1,200 lines of code; average latency 18ms."*
- **Good (GQM):** *"Goal: Reliable checkout under peak load → Question: Does `POST /orders` stay within NFR-1 without duplicate charges? → Metric: `p95=142ms`, `p99=210ms` (target `<=300ms`), `0` duplicates across 100 concurrent retry requests."*

---

## 3. Benchmarking Integrity Rules (Brendan Gregg)

Whenever running or auditing benchmarks, verify all 5 rules (disclose any rule that could not be met):
1. **Tail Over Mean:** Report `p50`, `p95`, `p99` (not just average, which hides catastrophic stalls).
2. **Matched Baseline:** Same hardware/container limits, build flags, and dataset shape for Before vs. After.
3. **Warm-Up & Repeatability:** Discard cold-start/JIT warm-up runs; execute multiple iterations (>= 3) and note variance.
4. **Watch Side Effects (USE Method):** Check CPU/memory/I/O saturation and error rate during load—not latency alone.
5. **Confounding Factors Disclosed:** Explicitly note local dev hardware, synthetic datasets, or mocked external dependencies that differ from production.

---

## 4. Verdict Thresholds & Failure-Slice Attribution

- **`Achieved`:** 100% of `[Must]` objectives & `AC-*` verified `Met` by real evidence; zero unresolved critical/major defects; zero unexecuted `[Must]` **`Unproven Trust Boundaries`**; operational/rollback readiness confirmed.
- **`Partially Achieved`:** Core `[Must]` value delivered, but non-fatal limitations, unbenchmarked local constraints, `[Should]` compromises, or an unexecuted **`Unproven Trust Boundary`** needing a live post-install smoke test remain (present the exact runnable smoke-test command clearly for user execution).
- **`Not Achieved`:** Any `[Must]` objective failed or unverified due to a real defect → attribute root cause cleanly (`Implementation / Phase 4`, `Architecture / Phase 3`, `Requirements / Phase 1`, `Test Blind Spot / Phase 5`, or `Environment`) and recommend returning to that exact phase.
