# Dashboard

`assets/dashboard.html` is complete. Create the artifact from it unchanged. Do not rebuild, restyle or shorten it, and do not write deals into it: the page reads saved records and updates itself when you save them.

## Create it

1. Create a new private artifact titled **Deal Intelligence Agent** from the file itself, not retyped.
2. Publish `assets/agent-bundle.json` with it, at `agent/bundle.json`. Runs started from the dashboard read their instructions there.
3. Turn on four abilities: **saved records** (`db`), **downloads**, **user**, and **connections** (`mcp`), exactly `{"servers": [{"server": "Claude Code Remote", "tools": ["create_trigger", "update_trigger", "delete_trigger", "fire_trigger", "list_triggers", "list_environments", "cancel_trigger_run"]}]}`. The last one exists only in some accounts; the page checks before using it. Give `db` one rule, `{"path": "approvals", "write": "admin"}`, so only people with full rights to the artifact can approve. If an ability is refused, leave out `mcp` first, then `user`, then `downloads`, and say what will not work. Without `mcp` the buttons fall back to copying text for Claude.
4. Save `settings/workspace` with the dashboard's `url` and `slug`, then read it back. The buttons use it to point Claude at the right dashboard. Never put either in the skill.

## Update

1. Find the existing Deal Intelligence Agent artifact. If it still has the earlier title, "Deal Review", change the title when you update it. Never create a second one.
2. Count its saved records.
3. Turn on any ability above that is missing. Then replace the page with the new `assets/dashboard.html` and `agent/bundle.json` with the new `assets/agent-bundle.json`, and save `settings/workspace` if it is missing. The link and saved records stay.
4. Count again and confirm nothing was lost. Older records need no conversion. A schedule saved by an earlier version appears under Schedules and Runs as "Weekly review"; if it says Setup required, the person opens it and chooses Finish setting up.

Never republish the page to show new results. Save records as `records.md` says, and open dashboards update within moments.

## What it contains

| Page | Purpose |
|---|---|
| Overview | Lead finding, counts, passes, lessons, coverage, report, approval |
| Deals | + Add Deal, search, filters, full record, evidence, ratings and the team's decision |
| History | Past reviews, runs, overrides, blind spots, historical comparisons |
| Schedules and Runs | Every schedule and run, with status and actions |
| Criteria | Mandate, weights, custom criteria and rules, effect before saving |
| Sources | Every source, its last check, and what it contributed |
| Team | Members and what they have done |
| Connected Artifacts | Connections, true status, last sync, conflicts |
| Audit Trail | Every change, with filters |
| Guide, Settings | Help; schedule, Google Drive, workspace, demo reset |

Numbers, names, labels and chart parts open the deals or details behind them, and **Back** returns to the same filters and place. Resting the pointer on something, moving to it with Tab, or pressing and holding on a phone shows a short description. All of this is inside the page and needs no setup or saved records.

**Demo** and **Live** are separate, and the switch is always visible. Demo changes stay in the viewer's browser and never reach saved records.

## What the page does by itself, and what needs Claude

By itself: everything a person enters, approval, comparisons, audit entries, Word, PDF and other downloads.

Starts Claude: **Run Review** and **Start now** begin a cloud session that does the research and records each step. **Create schedule**, Edit, Pause, Resume and Delete change a real scheduled task. Every task the page makes is told to open a fresh session for each run (`create_new_session_on_fire: true`), because a page has no chat of its own. **Pause run** and **Cancel run** save a request that the running session looks for (`running.md`, "Stopping"); the status changes only once it has stopped. Both use the viewer's own account, and Claude asks them to allow it the first time. Source checks, Google Drive, connections and backups are saved as **requests** and started the same way. See `running.md`.

If the page cannot start Claude in someone's account, it says why and offers **Copy for Claude**. Then they say "Process my waiting Deal Intelligence Agent requests" or paste the text.

## Without saved records

Fill the block with id `own-data` using the same shape as `records.md`, as valid JSON with every `<` written `\u003c`, and publish the page again after each review. The page labels itself a snapshot, keeps edits in the browser, and includes them in the copied request. Apply those edits, and keep the blank tracker (`assets/deal-intelligence-agent-tracker.xlsx`) as the lasting record.

## Check before saying it is ready

Record counts match, one deal opens with its sources, and one saved decision is still there. Say which controls you did not check.
