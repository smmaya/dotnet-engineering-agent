# .NET Engineering Agent

A reusable, .NET-first engineering agent configuration for GitHub Copilot and JetBrains Rider workflows.

## What this repository contains

- A universal `dotnet-developer` custom agent.
- Reusable GitHub Copilot agent skills.
- Shared engineering principles and coding conventions.
- Project-instruction templates for individual repositories.
- A recommended solution architecture reference.

## Important: source of truth vs. installation

This repository is the **source of truth** for your standards. Copilot and Rider do not automatically read configuration from an unrelated repository just because it exists on GitHub.

For a repository to use these instructions and skills, copy or sync the relevant `.github` files into that repository. The included `templates/project/.github/copilot-instructions.md` and `AGENTS.md` are starting points for project-specific context.

GitHub Copilot supports repository custom instructions, custom agents, and agent skills in their documented locations. Rider's support depends on the selected AI agent and integration version. In Rider, verify which instruction and skill formats are recognized by your current Copilot/agent integration; do not assume every GitHub Copilot feature is supported identically.

## Quick start

1. Review ` .github/copilot-instructions.md` and customize only if needed.
2. Open this repository in GitHub Copilot and select `dotnet-developer` if custom agents are available in your Copilot experience.
3. For an application repository, copy the contents of `.github/agents/` and `.github/skills/` into that repository's `.github/` folder if you want repository-local discovery.
4. Add project-specific facts to that application's `.github/copilot-instructions.md`.
5. Add or adapt `AGENTS.md` for tools that recognize it, including supported Rider agent workflows.
6. Test discovery with a prompt such as: "Inspect this repository, summarize its architecture, and identify which engineering skills apply. Do not modify files."

## Directory layout

```text
.github/
├── copilot-instructions.md
├── agents/
│   └── dotnet-developer.agent.md
└── skills/
    ├── dotnet-architecture/SKILL.md
    ├── dotnet-development/SKILL.md
    ├── api-development/SKILL.md
    ├── shared-project-design/SKILL.md
    ├── blazor-development/SKILL.md
    ├── avalonia-development/SKILL.md
    ├── maui-development/SKILL.md
    ├── configuration/SKILL.md
    ├── testing/SKILL.md
    ├── debugging-and-review/SKILL.md
    ├── api-security/SKILL.md
    ├── api-gateway/SKILL.md
    ├── resilience-and-reliability/SKILL.md
    └── observability/SKILL.md
```

## Working principles

- Industry best practices are the baseline.
- Project conventions and explicit user decisions take precedence where safe and reasonable.
- Prefer C#/.NET solutions. Do not introduce React, Angular, Vue, Node.js, Electron, or a JavaScript frontend stack unless explicitly requested.
- Use JavaScript interop only when a required browser capability cannot reasonably be accessed through .NET/Blazor APIs; explain why.
- Do not impose every technology or project type on every solution.
- Inspect before changing. Verify before claiming success.

## Updating the standards

Make changes here first, review them, then sync the relevant files into application repositories. Keep project-specific facts in those application repositories rather than adding them to the shared standards.

## References

The files are practical guidance, not a substitute for checking current official documentation. For framework-specific recommendations, prefer current Microsoft, GitHub, JetBrains, Avalonia, and NUnit documentation.
