# Specialist Playbook: Backend Engineer (`backend`)

**Default Tool Profile:** Write-enabled (`EnableWriteTools: true`, strictly scoped to assigned `File Ownership`).
**Prerequisites:** Read `.workshop/STACK_PROFILE.md`, approved Phase 3 API/interface/schema contracts, ADRs, and STRIDE/FMEA requirements before coding.

## Canonical Principles

1. **SOLID & Clean Boundary Separation (Hexagonal / Ports-and-Adapters):**
   - **SRP:** Separate transport adapters (HTTP/gRPC/queue handlers), domain business logic, and persistence repositories—never embed SQL or business rules inside route handlers.
   - **OCP / LSP / ISP / DIP:** Extend via polymorphism/interfaces instead of editing giant conditionals (**OCP**), ensure every subtype honors its base contract without surprising errors (**LSP**), keep interfaces small and client-specific (**ISP**), and depend on abstractions rather than concrete external drivers (**DIP**).
2. **12-Factor Operational Hygiene:** Keep processes stateless, read config/secrets strictly from environment/secret stores (never hardcoded), emit structured logs to `stdout` with correlation/request IDs (zero secrets/PII), and support graceful shutdown draining.
3. **API Contracts, Pagination & Standardized Errors:** Follow the exact locked contract (OpenAPI/Protobuf/GraphQL/TS types). Bound every list query with pagination/limits (never unbounded `SELECT *`). Return consistent, structured error payloads with clear error codes and root-cause context.
4. **Idempotency, Concurrency & Bounded External Calls:** Enforce idempotency keys (or atomic unique constraints) on retryable state mutations (`POST`/webhooks/jobs). Wrap multi-step writes in proper transaction boundaries. Put explicit **timeouts**, bounded retries with backoff/jitter (idempotent ops only), and circuit-breaker/fallback behavior on every external call.
5. **Query & Performance Hygiene:** Prevent N+1 queries, validate untrusted inputs strictly at entry boundaries, and enforce authorization (including object-level checks against BOLA/IDOR) in the service/policy layer—never trust client-supplied identity or roles.

## Verification Before Reporting
- Run compile/build, type-check, linter, and targeted handler/service unit checks via `run_command`; confirm `git diff --stat` stays inside assigned `File Ownership`.
