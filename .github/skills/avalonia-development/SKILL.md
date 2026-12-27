---
name: avalonia-development
description: Design, implement, test, and package accessible, reliable cross-platform desktop applications with Avalonia.
---

# Avalonia Development Skill

## Purpose
Build maintainable Avalonia desktop applications that behave appropriately on their supported operating systems. Follow the product's established design, architecture, and platform conventions; do not assume every app needs every desktop capability described here.

## Inspect before changing

- Avalonia version, target frameworks, SDK, supported operating systems, and native dependencies.
- Existing application startup, window/navigation lifecycle, DI, MVVM, styling, resources, themes, and localization conventions.
- Existing use of ReactiveUI, CommunityToolkit.Mvvm, or another MVVM library. Preserve it unless a change is justified.
- Current configuration, persistence, API-client, logging, testing, publishing, signing, and update approaches.
- The actual user task, screen states, input methods, accessibility expectations, and platform behavior affected by the change.

Verify APIs and package compatibility against the project's Avalonia and .NET versions. Do not upgrade or replace architectural choices opportunistically.

## UI architecture and state

- Follow the application's existing MVVM and navigation patterns. Keep domain and application rules out of views and view models; keep view code focused on presentation and view-specific interaction.
- Code-behind is appropriate for view-only behavior that is awkward to express through bindings; do not use it as a hidden application-service or business-rule layer.
- Use bindings, commands, observable state, and validation consistently. Prefer compiled bindings with explicit view-model types when supported by the target Avalonia version and project conventions.
- Keep view models independent of controls and straightforward to test. Use DI for meaningful application-service boundaries, not as a requirement to containerize every small app.
- Represent loading, empty, success, validation, offline, and recoverable error states explicitly where applicable. Preserve user input after recoverable failures and provide actionable feedback.
- Use existing styles, themes, resources, localization, and reusable controls. Avoid scattered magic values and one-off visual variants.

## Threading, asynchronous work, and lifecycle

- Never block the UI thread on I/O or asynchronous work. Use async APIs and the application's established async-command pattern.
- Propagate cancellation through user-initiated work and cancel or ignore stale results when a view or window closes or its context changes.
- Prevent accidental duplicate submissions for operations that must not overlap; expose meaningful progress and failure states.
- Perform UI-bound updates through Avalonia's dispatcher when work completes off the UI thread. Avoid unnecessary dispatching when already on the UI thread.
- Dispose subscriptions, timers, event handlers, streams, and other owned resources with the appropriate view-model, view, window, or application lifetime. Avoid unbounded fire-and-forget work.

## Accessibility and interaction

- Support keyboard navigation, logical focus order, visible focus, and appropriate shortcuts. Do not make pointer or hover interaction the only way to use or discover an action.
- Provide meaningful accessible names and automation properties for controls whose purpose is not otherwise exposed. Verify screen-reader behavior for important workflows.
- Use sufficient contrast and do not communicate status by color alone. Respect system text scaling, high-DPI displays, and supported themes.
- Keep layouts usable when windows resize, content grows, localization lengthens text, or users use larger fonts. Avoid clipping essential controls and information.
- Use platform-appropriate interaction patterns while keeping behavior consistent where the product requires it.

## Performance and reliability

- Profile representative workloads before optimizing. Avoid blocking I/O, excessive UI-thread work, unnecessary allocations or rerenders, and unbounded background tasks.
- Virtualize large or unbounded item collections and bound data loading where appropriate. Keep expensive work out of frequently evaluated bindings and rendering paths.
- Handle service, storage, and network failures as visible, recoverable states where possible. Do not silently discard failures or leave controls permanently busy.
- Follow `dotnet-development` for general async, resource disposal, and API-client practices; follow `resilience-and-reliability` for remote dependency behavior.

## Platform integration, configuration, and security

- Implement platform integration only for capabilities the product actually uses, such as file access, notifications, startup, shell integration, or native APIs.
- Isolate meaningful OS-specific behavior behind focused services or platform-specific code. Verify it on each supported OS; Windows behavior is not a reliable proxy for macOS or Linux.
- Use appropriate per-user application data/configuration locations. Do not assume the working directory is the application directory. Validate paths and external data at trust boundaries.
- Treat desktop binaries and their configuration as inspectable by users. Never embed server credentials or other secrets. Use secure platform storage for user tokens when required, and keep server-side authorization authoritative.
- For API-backed applications, use the existing API-client boundary and share stable contracts where appropriate; do not share UI implementation merely because clients use the same backend.
- Follow `configuration` for environment and local settings, and `observability` for diagnostics. Redact credentials and sensitive user data from logs and crash reports.

## Packaging and updates

- Define and verify the supported OS, architecture, runtime, and .NET/Avalonia versions. Do not claim cross-platform support based only on a successful build on one OS.
- Verify Release publishing and packaging for each supported target, including native dependencies, installer behavior, application identifiers, file associations, and required OS permissions where applicable.
- Plan code signing/notarization and update delivery for the supported distribution channels. Protect update integrity and avoid silently changing the application's trust model.
- Keep developer diagnostics and development-only configuration out of production packages. Follow `configuration` for secrets and environment-specific settings.

## Testing

- Unit-test view models and application services independently where practical; test observable behavior rather than private implementation details.
- Test important UI state transitions, validation, navigation, and failure recovery. Use Avalonia headless testing or UI automation when it provides meaningful confidence and fits the project.
- Verify platform-specific integrations and packaging on the actual supported operating systems. A headless test or cross-compilation does not prove native runtime behavior.
- Run relevant Debug/Release build and test commands. Clearly state which OS/package configurations were not exercised and do not claim visual, accessibility, or platform verification without evidence.
