# Release notes, version 3.2

**Fixed**
- **"This call is not tied to a session."** Claude needs to know where each run should happen. A chat fills that in by itself; a dashboard has no chat, and ours did not say. It now tells Claude to open a fresh session every time (`create_new_session_on_fire: true`).

**New**
- **Schedules and Runs.** One page for all schedules and runs, with status, next run and a ⋯ menu.
- **Run controls.** Pause, resume, cancel, restart, retry and delete. Work continues from the last finished step.
- **More than one schedule.**

**Good to know**
- Pause and Cancel take effect at Claude's next check, not instantly. The status changes only once it has stopped.

**Unchanged**
- Records, criteria, scoring, reports, connections, design and the demonstration data.

**To update:** follow the [checklist](docs/upgrade.md). A schedule that failed in 3.1 keeps its settings: open it and press **Finish setting up**. See the [test results](docs/test-results.md) and [version history](CHANGELOG.md).
