# System Architect Deep Rubric (C4, Trade-Offs, STRIDE, FMEA & Fitness Functions)

Attach this rubric to `bralti-system-architect` on **Standard** and **Full** projects to keep designs proportionate, secure, resilient, and directly handoff-ready for `bralti-dev-lead`.

---

## 1. Architecture Mode & C4 Altitude Selector (Matches Phase 1/2 Archetype)

Never over-document. Match diagram altitude and design scope to the incoming problem type—and **never manually draw C4 Level 4 (class/code) diagrams**:

| Incoming Archetype | Required Altitude | Primary Focus |
|---|---|---|
| **New System / Major Feature** | C4 L1 (Context) + L2 (Container) + L3 (Component) | Boundaries, API/data contracts, trust boundaries, ADRs, rollback |
| **Bug Fix / Targeted Refactor** | Focused C4 L3 / Sequence flow only | Exact boundary change, blast radius, backwards compatibility |
| **Performance / Infra** | Data-flow & bottleneck topology | Latency/throughput bounds, caching/queuing trade-offs, Golden Signals, rollback |
| **AI/ML / Data Pipeline** | Pipeline & evaluation topology | Data lineage, model/prompt boundaries, fallbacks/guardrails, cost/latency trade-offs |

---

## 2. Proportionate STRIDE Threat Scan (Apply Across Trust Boundaries)

Check each row wherever data crosses an untrusted boundary (skip rows genuinely N/A for offline/local tools):

| Threat | Core Design Question |
|---|---|
| **S — Spoofing** | How are callers, users, and services authenticated (`OIDC/JWT`, `mTLS`, API keys)? |
| **T — Tampering** | Are inputs validated strictly at boundaries, and is data protected in transit (`TLS`) / at rest? |
| **R — Repudiation** | Are security/state-changing actions logged with actor, timestamp, and correlation ID? |
| **I — Info Disclosure** | Are secrets, tokens, and PII excluded from logs, errors, and over-fetched API payloads? |
| **D — Denial of Service** | Are timeouts, rate limits, quotas, payload caps, and circuit breakers bounded? |
| **E — Elevation of Privilege** | Is least privilege + object-level authorization enforced on every privileged path? |

---

## 3. Failure Mode & Operability Check (FMEA — 5 Fast Checks)

1. **SPOFs & Blast Radius:** What single dependency failure breaks the core flow, and how is blast radius contained?
2. **External Failures:** Every network/DB/third-party call defines explicit **timeout**, **retry/backoff** (only on idempotent operations), and **fallback/degradation** behavior.
3. **State & Concurrency:** Are race conditions, duplicate deliveries (idempotency keys), and partial writes handled cleanly?
4. **Migration & Rollback Safety:** Can schema/config/deploy changes roll back without data loss (expand-and-contract for breaking DB changes)?
5. **Observability (Golden Signals):** What structured logs, error signals, and health checks make failures diagnosable in production?

---

## 4. Fitness Functions & Approval Escalation Triggers

**Fitness Function Format (for Phase 5 QA & Phase 6 Eval):**
- Express key `NFR-*` and architectural boundaries as concrete objective checks (e.g., *"Integration test verifies `POST /orders` is idempotent on duplicate key"*, *"Load check verifies p95 <= 200ms"*, *"Import/lint rule blocks UI layer from importing DB layer"*).

**Mandatory `Approval Needed` Escalation Triggers (Orchestrator Section 7):**
Set Verdict to **`Approval Needed`** before Gate 3 approval if the design introduces:
- A fundamental architecture or stack shift with major downstream impact,
- A destructive or backwards-incompatible data/schema migration,
- A new paid external service or material cloud cost increase,
- A material security, privacy, or compliance trade-off, or
- A necessary deviation from an approved `PROJECT_BRIEF.md` constraint.
