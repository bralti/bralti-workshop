# Research Lead Deep Rubric (EBSE, Source Authority & Trade-Offs)

Attach this rubric to `bralti-research-lead` on **Standard** and **Full** projects to enforce source rigor, neutralize confirmation bias, and structure objective comparisons without bloating the subagent's baseline prompt.

---

## 1. Source Authority Hierarchy (Check Before Citing)

| Tier | Source Types | Usage Rule |
|---|---|---|
| **T1 — Primary Authoritative** | Official specs/RFCs, official library/platform docs, peer-reviewed papers, inspected codebase/runtime outputs, reproducible benchmarks | Preferred basis for recommendations and API/limit claims. Verify exact version/date. |
| **T2 — Empirical Secondary** | Production engineering post-mortems, official release changelogs, maintainer GitHub issues/RFCs, real-world case studies | Strong for operational risks, edge cases, and real failure modes. Cross-check against T1 docs. |
| **T3 — Low-Trust / Marketing** | SEO listicles, vendor marketing pages, undated tutorials, unverified forum opinions | **Never** rely on T3 alone for major decisions. Flag as `T3 / Needs T1 verification` if unavoidable. |

---

## 2. Criteria-First Weighted Decision Matrix (Pugh Style)

Always lock criteria and weights (`1–5`, anchored to Phase 1 `[Must]`/`[Should]` items) **before** scoring options, and always include the **Baseline (Status Quo)**:

| Criterion | Weight (1–5) | Baseline (Existing) | Option A | Option B |
|---|---:|---|---|---|
| Requirement Fit (`[Must]`) | 5 | 2 (10) | 4 (20) | 5 (25) |
| Operational Simplicity & Maintenance | 4 | 5 (20) | 4 (16) | 2 (8) |
| Security / Compliance / Lock-In | 4 | 4 (16) | 4 (16) | 3 (12) |
| Performance / Cost (TCO) | 3 | 3 (9) | 4 (12) | 4 (12) |
| **Weighted Total** | — | **55** | **64** | **57** |

*Rule:* Scores expose trade-offs rather than making decisions blindly. Any `[Must]` hard-constraint violation automatically disqualifies an option regardless of total score.

---

## 3. Bias-Mitigation Checklist (4 Fast Checks)

Before recommending a leading option, run all four checks:
1. **Disconfirming Search:** Run at least one explicit counter-query (e.g., `"<tech> limitations"`, `"<tech> production issues"`, `"<tech> migration pain"`, `"<tech> CVEs OR breaking changes"`).
2. **Version & Ecosystem Health:** Check latest stable release, deprecation notices, breaking changes against the project's actual runtime, and active maintenance status.
3. **Hidden Cost & Lock-In Check:** Surface licensing traps, paid tier limits, operational overhead, and exit/rollback difficulty—never ignore total cost of ownership (TCO).
4. **Anti-Hype Baseline Check:** Ask explicitly: *"Does the winning option beat the existing stack by enough margin to justify added complexity and learning curve?"*

---

## 4. Research Mode Selector (Matches Phase 1 Problem Archetype)

Adapt the synthesis format to the incoming Phase 1 problem type instead of forcing a single template:

| Incoming Archetype | Research Deliverable Shape | Key Evidence Required |
|---|---|---|
| **Feature / System / Tech Choice** | Weighted Decision Matrix (Baseline vs. alternatives) + "Why Not" | T1 docs, compatibility, TCO, maintenance health, lock-in |
| **Bug / Incident / Performance** | Ranked root-cause hypotheses + verified fixes/workarounds | Official changelogs, upstream issues/CVEs, profiler/spec limits |
| **AI/ML / Scientific** | Literature & benchmark synthesis + baseline vs. candidate trade-offs | Peer-reviewed/T1 papers, dataset/eval caveats, reproducibility limits |

---

## 5. When to Propose a Time-Boxed Spike

Propose a **Spike** (instead of guessing) whenever a high-impact decision depends on an unverified runtime reality (e.g., throughput under real data shape, library compatibility on target OS, undocumented API limit):

```markdown
- **Spike ID:** SPK-1
- **Single Question:** <Exact empirical unknown to answer>
- **Pass / Fail Metric:** <Measurable threshold proving viability>
- **Scope:** Throwaway minimal prototype/benchmark only (discard spike code afterward)
- **Blocks:** <Which Phase 3/4 decision depends on this answer>
```
