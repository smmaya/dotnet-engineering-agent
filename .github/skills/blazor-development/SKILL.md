---
name: blazor-development
description: Design, implement, secure, and test accessible Blazor web applications using the repository's rendering model.
---

# Blazor Development Skill

## Purpose
Build maintainable, accessible .NET web applications with Blazor and Razor components. Follow the repository's architecture and design system; do not assume every page needs interactivity or the same render mode.

## Inspect before changing

- Target framework, Blazor hosting model, render modes, prerendering, authentication model, and deployment topology.
- Existing component structure, routing, state management, forms and validation, CSS/design system, JavaScript modules, and service registrations.
- Which pages need interactivity and which can remain static or server-rendered.
- Existing accessibility, localization, testing, error-handling, and observability conventions.

Render modes have different execution, state, service-lifetime, security, and performance characteristics. Verify behavior against the target .NET version and the actual project instead of assuming Blazor Server, WebAssembly, and Blazor Web App modes behave alike.

## Components and rendering

- Use Razor, C#, semantic HTML, and the repository's existing CSS conventions. Do not introduce React, Angular, Vue, a JavaScript frontend framework, or a JavaScript build toolchain unless explicitly requested.
- Keep components cohesive and focused. Extract a reusable component when it provides real reuse or clarifies responsibility; avoid both oversized components and abstractions used only once without benefit.
- Use parameters for inputs and `EventCallback` for child-to-parent events. Do not mutate component parameters as local state; use explicit local state or notify the owner.
- Prefer native HTML and form controls where suitable. Keep headings, labels, buttons, and links semantically correct.
- Respect the existing render mode and use interactivity only where user behavior requires it. Consider static/server rendering for content-first pages and interactive rendering for genuinely interactive regions.
- Design loading, empty, success, validation, offline, and recoverable error states where applicable. Preserve user input after recoverable failures and provide clear feedback.
- Use CSS isolation or the established styling system. Avoid global style leakage, arbitrary fixed dimensions, and unnecessary UI dependencies.

## Component lifecycle, state, and asynchronous work

- Understand initialization, parameter changes, rendering, disposal, prerendering, and interactive startup before changing lifecycle behavior.
- Avoid duplicate side effects or data loads when prerendering and interactive startup can initialize a component more than once. Make operations idempotent or persist/restore prerendered state using the supported pattern for the target framework.
- Use asynchronous lifecycle methods and event handlers that return `Task`; do not block the renderer or use `async void` for component events.
- Propagate cancellation where supported. Cancel or disregard stale results when parameters change or a component is disposed.
- Dispose event subscriptions, timers, streams, and other owned resources. Avoid unbounded background work and unnecessary calls to `StateHasChanged`.
- Service lifetime semantics depend on render mode and hosting. In particular, interactive-server scoped services can live for a circuit; do not put per-user mutable state in singletons or assume every scoped service is per HTTP request.
- Keep server-side state bounded and avoid retaining sensitive data longer than needed.

## Forms and validation

- Use the repository's existing form and validation approach. Connect labels, controls, required/invalid states, and error messages accessibly.
- Treat browser-side validation as user experience, not a security boundary. Validate again at the server/API trust boundary before changing protected or persistent data.
- Preserve input on recoverable validation or network failure and provide actionable field-level and summary feedback as appropriate.
- Prevent accidental duplicate submissions for operations that must not overlap. Keep submission state and errors visible to assistive technology.

## Accessibility, responsive layout, and localization

- Use semantic HTML, associated labels, keyboard-accessible controls, visible focus, logical focus order, and meaningful accessible names and status announcements.
- Do not communicate meaning by color alone. Verify contrast, keyboard behavior, and screen-reader labels for important workflows; do not claim WCAG conformance without evaluating the relevant criteria.
- Design for supported viewport sizes and orientations. Avoid horizontal overflow, clipped content, and fixed layouts that break when text grows.
- Respect browser zoom and larger text, and handle localization/culture-specific content and longer translated strings according to the product's needs.
- Include hover, focus, active, disabled, and validation states where relevant; never make hover the only way to discover an action.

## Security and trust boundaries

- Enforce authentication, authorization, ownership, and tenant access on the server/API. Hiding a component or route in the UI is not authorization.
- Treat all browser data and events as untrusted. Enforce validation and authorization again at the server boundary.
- Razor encodes normal values by default. Do not render untrusted content as `MarkupString` or otherwise bypass encoding without a deliberate, reviewed sanitization strategy.
- Never put server secrets, private credentials, or privileged authorization logic in WebAssembly code or browser-delivered configuration; users can inspect client assets.
- Do not store sensitive tokens or personal data in browser storage without an explicit threat-modelled need. Follow the application's established authentication model and secure cookie/token guidance.
- Follow `api-security` for server/API security controls and `observability` for safe logging. Do not expose exception details or sensitive state in rendered errors.

## JavaScript interop

- Use JS interop only when a required browser capability cannot reasonably be provided through Blazor or .NET. State why it is needed and keep the interop boundary small.
- Use the repository's module/lifetime pattern. Account for prerendering, component disposal, asynchronous failure, and browser disconnects; do not invoke browser-only APIs before the component is interactive.
- Validate values crossing the .NET/JavaScript boundary and avoid exposing internal secrets or trusting client-side results.
- Do not use JS interop to recreate ordinary component behavior or introduce a JS build pipeline without a concrete requirement.

## Performance and reliability

- Measure representative behavior before optimizing. Minimize unnecessary rendering and large client downloads; avoid excessive component nesting and unbounded in-memory state.
- Use virtualization or bounded/paginated data loading for large collections. Avoid loading entire datasets into a browser or long-lived server circuit without a requirement.
- Keep CPU-heavy work and blocking I/O off the renderer. Handle network failures, cancellation, reconnection, and duplicate submissions with explicit user-visible behavior appropriate to the render mode.
- Use caching only with correct user/tenant isolation, invalidation, and data-sensitivity controls.
- Follow `dotnet-development` for general async, DI, and resource-lifetime practices; follow `resilience-and-reliability` for remote dependencies.

## Errors and observability

- Use the application's established exception-handling and logging boundaries. A component error boundary can provide a safe UI fallback; it is not a replacement for server-side exception handling, API error contracts, or operational logging.
- Show actionable, non-sensitive errors to users and avoid swallowing failures or rendering stack traces.
- Follow `observability` for structured diagnostics, correlation, and redaction. Avoid duplicate logs for the same failure.

## Verification

- Test component behavior and state transitions with the repository's existing test tools; use component or browser automation when it provides meaningful coverage.
- Cover validation, authorization-dependent rendering, error/recovery states, and important user journeys. Verify server-side authorization independently of UI visibility.
- Check keyboard/focus behavior, responsive layouts, and relevant render modes. Run focused build/tests and report what was actually verified.
