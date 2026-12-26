# Troubleshooting

| Problem | Try this |
|---|---|
| The upload is refused | Upload `Deal-Intelligence-Agent-Claude-Skill.zip` itself, still zipped, not the whole repository. On a work account, ask an administrator to allow uploads. |
| Claude ignores the skill | Check it is turned on, start a new chat, and name it: "Use the Deal Intelligence Agent skill". |
| Claude cannot create the dashboard | Turn on code execution and file creation in Settings › Capabilities. |
| "Saved records are not available in this view" | Your plan or view does not support saving. Copy your changes to Claude, or open the dashboard on the web while signed in. |
| "Not saved" | You may have view-only access, or the connection dropped. Nothing was changed. Try again. |
| Run Review asks for permission | Expected the first time. Choose **Allow**. If you declined, press the button again. |
| Run Review offers only **Copy for Claude** | This view or plan cannot start tasks. Open the dashboard on claude.ai while signed in to a paid plan. Otherwise paste the copied text into a chat. |
| "Not available for your account" or connector missing | On a work account, ask an administrator to turn on scheduled tasks and artifact connectors. |
| "This call is not tied to a session" | Fixed in 3.2. Your dashboard is an older version: follow the [upgrade checklist](upgrade.md). Nothing was created, and your settings are kept. |
| Pause or Cancel says "requested" | Claude stops at its next check. If nothing changes for 15 minutes, press **Check status**. If the session has ended, the status changes at once. |
| An action is greyed out | Rest the pointer on it, or tap it, to see why. |
| A review says "Queued" | Another one is running. It is next. If it does not start, choose **Start now**. |
| It stays on "Queued" with "Claude is starting" | Wait five minutes, then press **Check status**. If the run ended without recording anything, open it at claude.ai/scheduled-task to see why, then **Retry failed run**. |
| A run stopped part way | Open it, read the reason and choose **Retry failed run**. Confirmed deals are kept and not duplicated. |
| Too many runs started | Claude limits runs per hour. Wait and try again. |
| A request is still waiting | Open it and press **Start now**. |
| I see sample deals, not mine | You are in Demo. Choose **Live** in the switch. |
| My added deal is not in the totals | It is still a lead. Open it and mark the facts verified. A saved review also needs a new version to include it. |
| A source shows "Check failed" or "Access blocked" | Retry it, check the link is a news page, or paste the article into the deal. |
| Schedule says "Setup required" | Your choices are saved but no task exists. Open it, press **Finish setting up** and choose **Allow**. |
| A schedule did not run | See [Schedules](schedules.md#if-a-run-is-missed). |
| Drive says "Permission required" | Allow Google Drive in Claude's connector settings, or choose a folder you can edit. |
| Approve is refused | Only people with full rights to the dashboard can approve. |
| A connection is Reference only | That artifact keeps no readable records. Use a shared Google Sheet or paste an export. |
| Few deals found | Ask for a second pass on the thin sector, or add a source. |
| Two dashboards | Tell Claude which to keep. Download the register from the other first. |
| A download does not start | Open the dashboard in a desktop browser while signed in. |
