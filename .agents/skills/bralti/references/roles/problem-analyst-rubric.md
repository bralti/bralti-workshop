# Problem Analyst Deep Rubric (ISO/IEC/IEEE 29148 & Wiegers)

Attach this rubric to `bralti-problem-analyst` on **Standard** and **Full** projects to audit requirement quality without bloating the subagent's baseline system prompt.

---

## 1. Ambiguity Red-Flag Table (Ban & Replace)

Every subjective word below fails Gate 1 unless replaced by a concrete metric/condition or an explicit `TBD`:

| Red-Flag Term | Why It Fails | Replace With (Examples) |
|---|---|---|
| *fast / quick / real-time* | Untestable | `p95 latency <= 200ms under 50 req/s` or `TBD (target latency)` |
| *scalable / high traffic* | Unbounded | `handle 1,000 concurrent connections without error rate > 0.1%` |
| *user-friendly / intuitive* | Subjective | `new user completes checkout in <= 3 steps` or explicit UI behavior |
| *secure / safe* | Too broad | `validate JWT RS256 signature; reject expired tokens with HTTP 401` |
| *reliable / resilient* | Unmeasurable | `retry transient 5xx up to 3 times with exponential backoff; zero data loss` |
| *handle errors appropriately* | Ambiguous | `on invalid JSON payload, return HTTP 400 with field-level error code` |
| *etc. / and so on / support all* | Open-ended scope | Enumerate exact supported items, or bound the set explicitly |

---

## 2. Disguised-Solution Detector (Wiegers Problem-Space Filter)

Users often express a solution instead of a need. Distinguish **disguised solutions** from **explicit hard constraints**:

| User Statement | Disguised Solution? | Correct Analysis Handling |
|---|---|---|
| *"Add a Redis cache to the orders API"* | Yes (if no reason given) | **Requirement:** Reduce `GET /orders` p95 latency from X to Y. **Question/TBD:** Is Redis mandated as a hard constraint, or are other caching/query fixes allowed? |
| *"Must run on our existing PostgreSQL 16 cluster (no new DBs)"* | No — Hard Constraint | Record verbatim under **Hard Constraints**; do not challenge unless infeasible. |
| *"Add a dropdown for regions"* | Yes (UI mechanism) | **Requirement:** User shall select one valid operating region from the active region catalog. |

---

## 3. ISO 29148 Requirement Formula

Use this canonical structure for complex or safety-critical requirements:

```text
[Condition / Trigger], [System / Component] shall [Observable Action] [Quantifiable Constraint]. [Must|Should] [Verify: Test | Inspection | Measurement | Demo]
```

**Examples:**
- **FR-1 (Positive):** *When a client submits a valid registration payload, the Auth service shall create the account and return HTTP `201` with a non-sensitive user ID within `300ms` (p95).* `[Must] [Verify: Test + Measurement]`
- **FR-2 (Negative):** *When a client submits an already-registered email, the Auth service shall reject the request with HTTP `409` without creating a duplicate record or leaking existing account metadata.* `[Must] [Verify: Test]`

**Modal Verb Discipline:**
- **`shall`** = Mandatory, testable requirement (must pass Gate).
- **`should`** = Desired goal / priority preference (not a hard failure if trade-off documented).
- **`may`** = Optional allowance.

---

## 4. Set-Level Completeness Quick Audit

Before returning the Phase 1 digest, verify all 6 set-level checks:
1. **Actors & Boundaries:** All human users, external systems, APIs, and scheduled jobs interacting across the boundary are named.
2. **State & Failure Paths:** Every major `FR-*` has explicit behavior for invalid input, missing dependency, permission denial, or partial failure.
3. **Data Contracts:** Required fields, types, ranges, retention, and privacy sensitivity (PII/secrets) are specified where relevant.
4. **Zero Contradictions:** No two `FR-*`/`NFR-*`/Constraints conflict (e.g., strict zero-latency vs. synchronous external API call).
5. **Traceability:** Every `AC-*` traces to at least one `FR-*`/`NFR-*`, and every `FR-*` traces to a project objective.
6. **Explicit `TBD` Ownership:** Every unresolved unknown is logged as `TBD-N` with `Impact` and `Owner` (`User` / `Research` / `Architecture`)—never silently filled in.

---

## 5. Problem Archetype Lens (Adapt Beyond Features/APIs)

Apply the matching row so analysis fits any engineering domain:

| Problem Type | Mandatory Extra Focus | Avoid |
|---|---|---|
| **Feature / System** | User/API contracts, permissions, data lifecycle, negative/error paths | Prescribing UI layout or internal classes |
| **Bug / Incident** | Observed vs. expected behavior, reproduction conditions, blast radius, regression scope | Guessing root cause before evidence |
| **Performance / Infra** | Current measured baseline, target metric (p95/throughput/cost), workload profile, rollback risk | Unquantified goals (*"make faster"*) |
| **AI/ML / Research** | Decision questions, dataset/input domain, evaluation metric & baseline, failure/hallucination tolerance | Committing to a model/algorithm prematurely |
