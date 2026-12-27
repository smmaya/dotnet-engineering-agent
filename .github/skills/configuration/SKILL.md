# Configuration and Environment Skill

## Purpose
Make application configuration explicit, secure, environment-aware, and verifiable.

## Environment design
- Identify actual environments: Development, Staging, Production, or project-specific equivalents.
- Follow the existing hosting and deployment model.
- Use appsettings environment files, environment variables, secret stores, or platform configuration as appropriate.
- Keep non-secret defaults in source control where useful.
- Never commit credentials, private keys, certificates, connection strings containing secrets, or production tokens.
- Do not hardcode environment-specific URLs in application code.

## Strongly typed configuration
- Prefer the Options pattern for grouped settings.
- Validate required settings at startup or application initialization.
- Fail clearly when critical configuration is missing or invalid.
- Avoid scattering string-based configuration keys throughout the codebase.

## Debug and Release
- Inspect existing launch profiles, build configurations, conditional compilation, and publish profiles.
- Do not assume Release is simply Debug with optimizations.
- Ensure diagnostics and developer-only features are not unintentionally enabled in production.
- Verify production logging, exception handling, HTTPS, and secret injection.

## MAUI
- Account for platform-specific manifests, permissions, entitlements, signing, app identifiers, and environment-specific API base URLs.
- Remember client application configuration is extractable; never place server-side secrets in a mobile app.
- Verify configuration for Android and iOS separately.

## Avalonia
- Consider per-user configuration locations, OS conventions, packaging, and update mechanisms.
- Avoid assuming the working directory is the application directory.

## Before changes
Inspect current configuration sources and deployment pipeline. Do not introduce a new configuration mechanism without understanding the existing one.
