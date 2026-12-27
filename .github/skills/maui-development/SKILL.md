---
name: maui-development
description: Design, secure, test, and ship accessible .NET MAUI applications across supported Android and iOS targets.
---

# .NET MAUI Development Skill

## Purpose
Build reliable, accessible .NET MAUI applications while preserving platform conventions and the repository's existing architecture. Do not assume every app needs every native capability or that shared UI should behave identically on every platform.

## Inspect before changing

- MAUI and .NET versions, target frameworks, Android/iOS minimum and target versions, workloads, SDKs, and native dependencies.
- Existing navigation, MVVM, DI, API-client, persistence, configuration, localization, design-system, and test patterns.
- Platform-specific projects/files, manifests, entitlements, permissions, lifecycle handlers, signing, packaging, and release pipelines.
- Supported devices/form factors, primary user journeys, accessibility needs, and relevant network/offline behavior.

Verify APIs and package compatibility for the actual targets. Preserve established libraries and architecture unless there is a concrete reason to change them.

## Application structure and UI

- Keep presentation, application logic, data/API access, and platform integrations in their established boundaries. Use MVVM where it fits the existing project; do not introduce a competing state-management pattern.
- Follow the existing navigation model (such as Shell) unless requirements justify changing it. Handle navigation state, back behavior, deep links, and authentication transitions deliberately.
- Keep view models testable and avoid putting business or network logic in code-behind. Use dependency injection for meaningful service boundaries, not mechanically for every type.
- Model loading, empty, validation, success, offline, and recoverable error states where relevant. Preserve user input after recoverable failures and prevent duplicate submissions when needed.
- Support platform-appropriate accessibility: screen-reader names/semantics, keyboard and switch access where relevant, sufficient contrast, text scaling, and touch targets. Do not communicate status by color alone.
- Account for safe areas, orientation, keyboard/IME behavior, system bars, localization, and different screen sizes. Verify both shared experiences and intentional platform-specific differences.

## Async work and mobile lifecycle

- Never block the UI thread. Use asynchronous operations and the project's established async-command pattern; dispatch UI-bound updates through the appropriate MAUI/platform mechanism when required.
- Propagate cancellation and prevent stale results from updating a screen after navigation, cancellation, or app lifecycle changes.
- Treat suspension, backgrounding, process termination, and restoration as normal possibilities. Persist only the state needed to restore a useful experience; do not rely on in-memory state surviving.
- Do not assume background execution is guaranteed by iOS or Android. Use platform-supported background mechanisms only when the product requires them and respect their limits.
- Dispose event subscriptions, handlers, timers, streams, and native resources according to their ownership and lifecycle. Avoid unbounded fire-and-forget work.

## Platform capabilities and permissions

- Implement native capabilities only when the product needs them, such as camera, location, biometrics, notifications, file access, or deep links. Isolate platform differences behind focused services or platform-specific code.
- Request the least permissions necessary, in context and at the point of need. Explain the user-facing purpose, handle denial/revocation, and provide a graceful alternative where possible.
- Validate all data received from deep links, notifications, external files, clipboard, and inter-process/platform callbacks. Treat it as untrusted input.
- Verify OS-specific behavior on each supported platform. Use a simulator/emulator for suitable checks and real devices when hardware, permissions, background execution, push, biometrics, or vendor behavior requires it.

## Security, configuration, and data

- Treat the mobile binary and bundled configuration as inspectable. Never embed server credentials, signing secrets, or privileged authorization logic in the client.
- Enforce authentication and authorization on the server for protected operations; local UI checks are not a security boundary.
- Store tokens only when required by the authentication design and use platform secure storage. Understand backup, device compromise, logout, expiration, and revocation behavior; secure storage does not make a client device trusted.
- Protect local sensitive data according to its classification and platform capabilities. Avoid logging tokens, credentials, personal data, or sensitive payloads.
- Use TLS normally; never disable certificate validation to work around connectivity problems. Follow `api-security` for server/API controls and `configuration` for environment settings and secrets.
- Separate public environment-specific endpoints/settings from secrets. Verify Android and iOS configuration independently.

## Reliability and performance

- Handle connectivity loss, timeouts, server errors, cancellation, and recovery with clear UI states. Do not assume the network is available or retry every operation automatically.
- Follow `resilience-and-reliability` for remote dependencies; make retries bounded and safe for the operation.
- Measure before optimizing. Bound memory, image sizes, data loads, concurrency, and background work; avoid unnecessary UI-thread work and repeated expensive rendering.
- Use caching or offline storage only with explicit freshness, synchronization/conflict, privacy, and logout behavior.
- Follow `observability` for diagnostics, crash reporting, and telemetry; redact sensitive values and comply with the app's privacy requirements.

## Build, release, and verification

- Document the solution's actual target frameworks, required SDK/workloads, runtime identifiers where used, and the commands for relevant Android/iOS Debug and Release builds.
- Distinguish simulator/emulator builds from physical-device builds. Identify signing, provisioning, entitlements, app identifiers, permissions, and store-packaging prerequisites without placing secrets in source control.
- Verify Release packaging and startup for each supported target; a successful build or simulator run does not prove a signed store package or real-device behavior works.
- Unit-test view models and services, integration-test important API/storage boundaries, and use device-level UI/E2E tests for critical journeys when justified.
- Run the smallest relevant builds/tests available. State which target, configuration, simulator/emulator, or device was actually tested and what could not be verified.
