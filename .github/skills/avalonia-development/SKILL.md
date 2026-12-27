# Avalonia Development Skill

## Purpose
Build cross-platform desktop applications using Avalonia UI and C#.

## First inspect
- Avalonia version and target frameworks.
- Existing MVVM, DI, navigation, styling, and resource conventions.
- Supported target platforms and packaging approach.
- Existing use of ReactiveUI, CommunityToolkit.Mvvm, or another MVVM library. Do not replace it casually.

## UI and MVVM
- Prefer clear MVVM separation where it fits the application.
- Keep view code focused on presentation.
- Use bindings, commands, observable state, and validation appropriately.
- Avoid putting business logic in code-behind.
- Use dependency injection for application services where appropriate.
- Keep view models testable and avoid coupling them directly to controls.
- Use styles, themes, resources, and reusable controls consistently.
- Consider keyboard navigation, accessibility, scaling, and window resizing.

## Platform behavior
- Verify APIs and capabilities for each target OS.
- Handle file system paths, permissions, notifications, startup, updates, and native integrations per platform.
- Do not assume Windows behavior is identical on macOS or Linux.
- Plan signing, packaging, and publishing for each supported OS.

## API-backed applications
- Use a dedicated API client layer.
- Keep authentication and token handling secure.
- Do not embed server secrets in desktop binaries.
- Reuse shared DTOs/contracts where appropriate, not UI implementation.

## Testing
Test view models and application services independently where possible. Add UI automation only where it provides meaningful coverage.
