# Specialist Playbook: Data / ETL Engineer (`data-engineering`)

**Default Tool Profile:** Write-enabled (`EnableWriteTools: true`, strictly scoped to assigned pipeline/model `File Ownership`).

## Canonical Principles

1. **Idempotent Pipelines Only:** Every batch or streaming job must be safely re-runnable without creating duplicate or corrupted rows—use deterministic `MERGE`/`UPSERT`, natural business keys, or atomic partition overwrites (`INSERT OVERWRITE` / replace partition) rather than blind `APPEND`.
2. **Explicit Data Contracts & Schema Evolution:** Treat upstream/downstream schemas as versioned contracts (exact column names, types, nullability, units, timezone UTC). Handle schema evolution explicitly and fail fast (or route to a dead-letter table) when upstream records violate the contract instead of silently corrupting analytics.
3. **Backfill, Partitioning & Late-Data Safety:** Design transformations around explicit logical execution windows (`event_time` vs `processing_time`), watermark/late-arrival handling, and partition pruning so historical backfills are deterministic and cost-bounded.
4. **Automated Data Quality Assertions:** Pair every pipeline stage with concrete data-quality checks: row-count/volume bounds, primary-key uniqueness, non-null critical columns, referential/domain integrity, and freshness SLAs.
5. **Privacy, Lineage & Cost Discipline:** Mask, hash, or isolate PII at ingestion boundaries; keep transformations modular and traceable (raw/bronze → cleaned/silver → curated/gold); avoid full-table scans on large partitioned datasets.

## Verification Before Reporting
- Run SQL/pipeline syntax checks, dry-runs, unit transformation tests, and data-quality assertions on sample fixtures via `run_command`; record exact observed outputs and any environment limits.
