---
name: configuration
description: Design, validate, protect, and verify .NET application configuration across development and deployment environments.
---

# Configuration and Environment Skill

## Purpose
Make configuration predictable, secure, operationally manageable, and verifiable across the application's actual environments and hosting model.

## Inspect before changing

- Identify the target framework, host, deployment platform, environments, configuration providers, and their registration/precedence.
- Find existing options types, validation, secret sources, launch profiles, container/deployment manifests, and CI/CD configuration.
- Determine which settings are public, sensitive, environment-specific, reloadable, or required for startup.
- Preserve the established mechanism unless it is unsafe or cannot meet the requirement. Avoid adding another configuration system without a concrete need.

## Environment and provider design

- Model only environments the project actually uses, such as Development, Staging, and Production. Do not run production with development diagnostics or trust a client-controlled environment value.
- Keep safe, non-sensitive defaults and documented examples in source control. Keep environment-specific deployment values in the deployment's configuration mechanism, not in application code.
- Understand provider precedence from the application's actual registration order. Common setups let environment variables or deployment providers override JSON defaults, but do not assume precedence without inspecting the host.
- Use consistent, documented configuration keys. For environment variables, follow the platform's supported key mapping (commonly `__` for nested .NET configuration keys).
- Treat configuration as input: validate type, range, format, allowed values, and cross-setting constraints. Never use configuration as a substitute for authorization or trust validation.
- Use explicit, safe defaults for optional settings. Fail clearly when required values are absent or invalid; do not silently substitute empty strings, development credentials, or weakened security settings.
- Bound operational settings such as timeouts, retry budgets, request sizes, concurrency, and retention. Avoid unbounded or infinite values unless explicitly justified.

## Options, validation, and reload

- Prefer cohesive, strongly typed Options for related settings. Keep configuration access out of business logic and avoid scattering string keys.
- Validate required values, formats, and relationships at startup (for example, with the supported options validation and startup-validation APIs for the target framework).
- Choose `IOptions`, `IOptionsSnapshot`, or `IOptionsMonitor` according to host, lifetime, and actual reload requirements. Do not assume a configuration reload updates already-created clients, services, or static state.
- Support reload only when the application needs it. Make updates safe and consistent, and consider what should happen when a reload introduces invalid settings.
- Never log entire configuration objects or secret-bearing options. Log safe setting names or validation failures without including sensitive values.

## Secrets and cryptographic material

- Keep passwords, tokens, private keys, certificates, signing material, and secret-bearing connection strings out of source control, build artifacts, logs, screenshots, and client-distributed configuration.
- Use local development secret mechanisms for development only and an approved managed secret store or deployment identity for production. A private repository or encrypted-looking config file is not a secret store.
- Apply least privilege to secret readers and rotate/revoke credentials according to the provider and risk. Avoid copying production secrets into local development.
- Do not print secret values during startup diagnostics or configuration troubleshooting. Redact values before they reach logs.
- Protect ASP.NET Core Data Protection keys and other persistent cryptographic keys according to deployment topology. In multi-instance deployments, use an appropriately protected shared key ring and plan access, persistence, and rotation.

## Build, deployment, and operations

- Inspect launch profiles, Debug/Release settings, SDK/runtime selection, publish profiles, containers, and deployment pipelines. Do not assume Release differs from Debug only by optimization.
- Keep development-only diagnostics, developer exception pages, test credentials, and permissive settings out of production.
- Verify that production receives required settings and secrets through the intended deployment mechanism, with secure transport and least-privilege identity.
- Test missing, malformed, and invalid configuration paths; fail startup clearly when the app cannot operate safely.
- Treat configuration changes as operational changes: review who can modify them, how changes are audited, whether restart/reload is needed, and how to roll back.
- Use `global.json` or runtime settings only when the repository has a deliberate SDK/runtime support policy; keep it aligned with CI and developer tooling.

## Client-distributed applications

- Blazor WebAssembly, MAUI, and Avalonia client binaries and their bundled configuration can be inspected. Never put server secrets, privileged authorization decisions, or private service credentials in them.
- Public client settings such as an API base URL are not secrets. Enforce access and protect sensitive operations on the server.
- Store user tokens or other sensitive user data only when required by the authentication design, using platform-appropriate secure storage and a threat model. Do not treat ordinary preferences, local JSON, or browser storage as secret storage.
- For MAUI, verify platform-specific manifests, permissions, entitlements, signing, app identifiers, and environment-specific public endpoints independently for Android and iOS.
- For Avalonia, use appropriate per-user configuration/data locations and OS conventions; do not assume the working directory is the application directory.

## Verification

- Verify configuration behavior for the actual environments and deployment targets, including the effective provider precedence without exposing values.
- Check Debug and Release behavior, required settings, secret injection, logging/exception settings, HTTPS, and platform-specific packaging where applicable.
- Document required keys, purpose, sensitivity, valid format, source, and whether restart/reload is needed. Use placeholder-only examples and keep them synchronized with validation.
