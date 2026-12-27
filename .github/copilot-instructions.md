# This Repository

This repository is the source of truth for reusable .NET engineering guidance.

- Shared standards live in `.github/instructions/dotnet-engineering.instructions.md`.
- The reusable agent lives in `.github/agents/`.
- Task-specific guidance lives in `.github/skills/`.
- Use `python3 scripts/sync-agent-config.py /path/to/your/project` to install or update these shared files in another repository.

Keep application-specific architecture, commands, and conventions in that application's own instructions. Do not put project-specific facts into the shared standards.
