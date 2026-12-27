# .NET Engineering Agent

The central source of reusable .NET engineering guidance for your projects. Copilot reads agent configuration from the repository currently open, so this repository includes a sync script to install the shared files where each project can discover them.

## Use in a new project

Requires Python 3.8 or later. Open a terminal in the new project's repository root and run:

```bash
python3 /path/to/dotnet-engineering-agent/scripts/sync-agent-config.py .
```

Replace `/path/to/dotnet-engineering-agent` with the folder where you cloned this repository. The `.` means "this project folder." The target must be a Git repository root or contain a .NET solution/project file. On Windows, use `py -3` instead of `python3` if needed.

Then open the project in Copilot, select the `dotnet-developer` agent, and use it normally. It can consult the synced skills when they apply. The sync leaves the project's own `copilot-instructions.md` and `AGENTS.md` unchanged.

The first sync records the shared files it manages in `.github/.dotnet-engineering-manifest.json`. Keep this manifest with the synced configuration in version control so future syncs can detect local edits. Run the same command again from the project folder to update shared files that have not been edited locally. If a current shared file has local edits—or an unmanaged file already occupies a shared path—sync stops without changing any target and lists the conflict. Review the differences, then use `--force` only if you intend to overwrite the conflicting current shared files:

```bash
python3 /path/to/dotnet-engineering-agent/scripts/sync-agent-config.py --force .
```

Use `--dry-run` to preview a sync. Obsolete shared files are removed only if they still match the last synced version. Locally modified obsolete files are preserved, even with `--force`, and reported. Do not put project-specific edits in synced agent or skill files; keep them in the project's own instructions.

## What's included

- `.github/agents/dotnet-developer.agent.md`: reusable .NET engineering agent.
- `.github/skills/`: focused guidance the agent can consult for applicable tasks.
- `.github/instructions/dotnet-engineering.instructions.md`: shared standards automatically applied by GitHub Copilot custom instructions.

## Updating the shared source

Make shared changes here, review them, then sync each project that should receive the update. Keep project-specific facts in the application repositories rather than adding them to the shared standards. The manifest is local sync metadata; each project still needs to run the sync to receive updates.

Support for custom agents, skills, and instruction files depends on the Copilot experience and Rider integration in use. Verify feature availability in the tool you're using.

## References

These files are practical guidance, not a substitute for checking current official documentation. For framework-specific recommendations, prefer current Microsoft, GitHub, JetBrains, Avalonia, and NUnit documentation.
