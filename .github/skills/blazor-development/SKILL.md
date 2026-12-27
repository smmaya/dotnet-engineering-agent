# Blazor Development Skill

## Purpose
Build .NET web UIs with Blazor and Razor components, without introducing a JavaScript frontend framework.

## Preferred approach
- Use Razor components, C#, HTML, and plain CSS.
- Follow the existing Blazor hosting/rendering model and target framework.
- Use component parameters, EventCallback, forms, validation, and dependency injection appropriately.
- Keep components focused; extract reusable components when reuse or clarity justifies it.
- Handle loading, empty, error, and success states.
- Respect accessibility, semantic HTML, keyboard interaction, and responsive layouts.
- Keep CSS scoped or organized according to repository conventions.
- Avoid global CSS leakage and unnecessary styling frameworks.

## State and lifecycle
- Understand the component render mode and lifecycle before changing state behavior.
- Avoid unnecessary calls from lifecycle methods and duplicate data loading.
- Dispose subscriptions, timers, and resources correctly.
- Avoid blocking asynchronous work on the UI thread.

## JavaScript
Do not introduce React, Angular, Vue, Node.js, or a JS build pipeline.
Use JS interop only when a required browser capability is not reasonably available through .NET/Blazor. Explain why, isolate it, and keep it minimal.

## Security
- Enforce authorization on the server, not only by hiding UI.
- Treat all browser input as untrusted.
- Avoid storing sensitive tokens or secrets in unsafe browser storage.
