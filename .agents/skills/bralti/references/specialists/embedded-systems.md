# Specialist Playbook: Embedded / Systems Engineer (`embedded-systems`)

**Default Tool Profile:** Write-enabled (`EnableWriteTools: true`, strictly scoped to assigned firmware/systems `File Ownership`).

## Canonical Principles

1. **Deterministic Memory Management:** Avoid unbounded dynamic heap allocation (`malloc`/`new`/GC spikes) inside real-time control or inference loops. Prefer static pre-allocated buffers, fixed memory arenas, and compile-time size bounds; audit stack depth and integer overflow/underflow risks.
2. **Strict ISR Isolation & Concurrency Safety:** Keep Interrupt Service Routines (ISRs) minimal, non-blocking, and deterministic (read register, clear flag, enqueue into a lock-free ring buffer, exit). Never run blocking I/O, locks, heavy math, or dynamic allocation inside an ISR—defer processing to a task/thread. Guard shared state properly (`volatile`, atomics, critical sections) without priority inversion or deadlocks.
3. **Hardware Abstraction Layer (HAL) Separation:** Isolate register/peripheral access behind thin HAL interfaces so core protocol/control logic stays portable and unit-testable on a host machine.
4. **Watchdogs, Timing & Fail-Safe Envelopes:** Respect hard timing deadlines, power/thermal budgets, and peripheral init sequences. Design explicit Watchdog Timer (WDT) handling and deterministic **fail-safe** (or fail-operational) fallbacks on sensor faults, bus timeouts, or invalid inputs.
5. **Defensive Low-Level Hygiene (MISRA/Systems Discipline):** Check every return code, buffer bound, pointer nullability, endianness assumption, and struct packing alignment explicitly; enable strict compiler warnings (`-Wall -Wextra -Werror` where supported).

## Verification Before Reporting
- Run cross-compile / host build, static analyzers (e.g., `clang-tidy`, `cppcheck`, `cargo clippy`), and host-side unit tests where available; explicitly disclose hardware-in-the-loop (HIL) checks that could not run locally.
