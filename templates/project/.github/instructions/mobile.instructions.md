---
applyTo: "**/*Mobile*/**/*.cs,**/*Maui*/**/*.cs,**/Platforms/**/*.cs"
---

# Mobile-specific project instructions

- Follow the existing MAUI version, MVVM, navigation, DI, and API-client patterns.
- Verify Android and iOS behavior separately where platform-specific code is involved.
- Respect lifecycle, permissions, secure storage, signing, entitlements, and platform manifests.
- Do not assume background execution is guaranteed.
- Never embed server-side secrets in the mobile application.
- Preserve existing Debug/Release and environment-specific configuration.
