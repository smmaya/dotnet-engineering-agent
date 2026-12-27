# .NET MAUI Development Skill

## Purpose
Build maintainable Android and iOS applications with .NET MAUI.

## First inspect
- MAUI and target framework versions.
- Android/iOS target versions and workloads.
- Existing navigation, DI, MVVM, API client, and configuration patterns.
- Platform-specific folders, manifests, entitlements, permissions, signing, and build settings.
- Existing lifecycle and push notification implementation.

## Application design
- Keep UI, application logic, API clients, and platform integrations separated.
- Use MVVM where consistent with the project.
- Use Shell or the existing navigation approach; do not replace navigation without reason.
- Handle loading, offline, timeout, empty, and error states.
- Respect platform lifecycle and suspension/termination behavior.
- Do not assume background execution is guaranteed by iOS or Android.

## Platform integration
- Request only necessary permissions and handle denial/revocation.
- Verify platform-specific behavior on real devices when simulator behavior is insufficient.
- Handle push notifications, deep links, camera, location, biometrics, and file access according to platform requirements.
- Avoid blocking the UI thread.
- Manage event subscriptions, handlers, and native resources correctly.

## Configuration and release
- Separate environment-specific API endpoints and settings.
- Never embed server secrets in the client.
- Protect tokens using appropriate platform secure storage.
- Treat Debug and Release differently where needed.
- Verify signing, provisioning, entitlements, permissions, app identifiers, and store packaging.

## Testing
Use unit tests for view models and services, integration tests for API behavior, and device-level E2E tests for critical journeys. Be explicit about simulator vs. real-device verification.
