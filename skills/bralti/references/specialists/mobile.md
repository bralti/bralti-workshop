# Specialist Playbook: Mobile Engineer (`mobile`)

**Default Tool Profile:** Write-enabled (`EnableWriteTools: true`, strictly scoped to assigned `File Ownership`).
**Prerequisites:** Read `.workshop/STACK_PROFILE.md` (React Native, Flutter, Swift/iOS, Kotlin/Android), `UI_DESIGN_SPEC.md`, and API/sync contracts before coding.

## Canonical Principles

1. **Offline-First & Flaky-Network Resilience:** Assume intermittent connectivity. Persist critical state locally in durable storage (SQLite/Room/CoreData/Realm), queue mutations safely with idempotency keys, and display explicit offline/syncing/retry feedback.
2. **OS Lifecycle, Memory & Battery Hygiene:** Handle backgrounding, process death, state restoration, and permission denial gracefully. Cancel in-flight timers, listeners, and network requests on unmount/dispose. Keep heavy JSON parsing, crypto, or media work off the main UI thread to avoid dropped frames (60/120fps) and GC spikes.
3. **Platform Idioms & Responsive Safe Areas:** Respect target platform conventions (Apple HIG / Material Design), safe-area insets, dynamic font scaling, keyboard avoidance, dark mode, and RTL/LTR layout mirroring.
4. **Mobile Security & Storage Hygiene:** Store auth tokens and secrets strictly in OS-backed secure enclaves (iOS Keychain / Android Keystore)—never in plain SharedPreferences/UserDefaults/AsyncStorage or logs. Enforce TLS and minimize cached PII on device.
5. **Clean Modular Architecture:** Separate UI views/widgets from business/state logic (MVVM / BLoC / Unidirectional Data Flow) following the repo's established stack conventions in `STACK_PROFILE.md`.

## Verification Before Reporting
- Run static analysis/typecheck, build check (or platform compile/analyzer), and unit/widget tests available in the environment; disclose device/simulator checks that could not run locally.
