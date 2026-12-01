# Specialist Playbook Registry (Antigravity `define_subagent` Index)

Load **only** `_base-charter.md` + the exact domain playbook(s) needed for active tasks (zero context cost when unused). For any niche domain not listed below, use `_base-charter.md` + inline domain constraints.

| Domain Playbook | Role | `EnableWriteTools` | Typical Wave / Phase | Parallel Sharding Pattern |
|---|---|---:|---|---|
| [ui-ux.md](./ui-ux.md) | UI/UX & Design System | `false` | Phase 3 / Wave 0 | Run once *before* parallel Frontend workers to lock `UI_DESIGN_SPEC.md` |
| [frontend.md](./frontend.md) | Frontend Engineer | `true` | Wave 1–2 (Phase 4) | Shard by disjoint route/feature (`src/features/*`) against shared UI spec |
| [mobile.md](./mobile.md) | Mobile Engineer | `true` | Wave 1–2 (Phase 4) | Shard by disjoint screen/module or platform (`ios/` vs `android/`) |
| [backend.md](./backend.md) | Backend Engineer | `true` | Wave 1–2 (Phase 4) | Shard by bounded context / service module (`src/domains/*`) |
| [database.md](./database.md) | Database Engineer | `true` | Wave 0–1 (Phase 4) | Single owner per schema/migration sequence (avoid concurrent migrations) |
| [data-engineering.md](./data-engineering.md) | Data / ETL Engineer | `true` | Wave 1–2 (Phase 4) | Shard by independent pipeline/table DAG |
| [ai-ml.md](./ai-ml.md) | AI / ML Engineer | `true` | Wave 1–2 (Phase 4) | Shard data prep, model/prompt pipeline, and offline eval harness |
| [embedded-systems.md](./embedded-systems.md) | Embedded / Systems | `true` | Wave 1–2 (Phase 4) | Shard by HAL driver vs application/protocol module |
| [network.md](./network.md) | Network Engineer | `true` | Phase 4 / Incident | Single owner per firewall/routing policy set |
| [devops-infra.md](./devops-infra.md) | DevOps / Infra (IaC) | `true` | Wave 1–2 (Phase 4) | Shard by disjoint stack/module (`infra/networking` vs `infra/app`) |
| [security.md](./security.md) | Security Auditor | `false` | Phase 3 / Gate 4–5 | Parallel read-only audit across auth, API, data, and dependencies |
| [performance.md](./performance.md) | Performance Engineer | `true` | Phase 4–6 / Incident | Measure-first profiling + targeted hotspot optimization |
| [domain-researcher.md](./domain-researcher.md) | Domain Researcher | `false` | Phase 2 (Research) | Parallel fan-out across independent technical/scientific angles |
| [test-automation.md](./test-automation.md) | Test / QA Specialist | `true` (tests only) | Phase 5 (Testing) | Parallel unit/contract/integration/load/security test authoring |

## Antigravity Dispatch Reminder
- **Default:** `EnableSubagentTools: false`. Orchestrator spawns Wave 2 parallel shards via `invoke_subagent` (`Workspace="share"` when concurrent builds/edits may collide; always merge/land isolated branches into the main workspace before Wave 3) or `run_workflow` (`parallel(...)`) for 4+ shards.
- **Optional Domain Sub-Lead (Large Full Projects Only):** When one domain (e.g., Frontend) needs multi-turn steering across 4+ workers, Orchestrator may spawn a Domain Sub-Lead with `EnableSubagentTools: true` strictly scoped to that domain's folder boundary, keeping cross-domain ownership and Quality Gates centralized.
