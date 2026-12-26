# Supported integrations and known limitations

## Integrations

| Service | Use | Needed? |
|---|---|---|
| Claude web search | Research | Yes |
| Claude artifacts with saved records | Dashboard and records | Recommended. Paid plans |
| Claude scheduled tasks, through the Claude Code Remote connector | Run Review and schedules inside the dashboard | Recommended. Paid plans |
| Google Drive | Report archive | Optional, through Claude's connector |
| Google Sheets, Notion | Backup, or shared data with another artifact | Optional, through Claude's connectors |
| Other Claude artifacts | History, portfolio and research | Optional |
| Venture Intelligence, Tracxn and similar | Extra coverage | Optional. Your own licence or export |

## Limitations

**Research**
- Small rounds, debt and undisclosed prices are often missing from public sources.
- Some sites block access, and some pages show only recent stories. Reviews list what could not be opened.
- For past periods, deleted or changed pages cannot be recovered.

**Dashboard**
- It starts reviews through Claude's cloud tasks, on paid plans, after you allow it once. On other plans or views, requests are saved and you ask Claude in a chat.
- It shows a step only after Claude records it, so a run can say "Starting" for a few minutes.
- Pause and Cancel are requests to a running review, not instant switches. Claude checks before each step and during long ones. To end a session at once, open the task at claude.ai/scheduled-task.
- A resumed review continues from the last finished step. Work inside an unfinished step may be repeated.
- Each person's schedule lives in their own Claude account. A colleague cannot pause yours.
- Google Drive and connected artifacts are handled during a run, not by the page itself.
- Without saved records it is a snapshot, and changes stay in your browser until you copy them to Claude.
- Records belong to your Claude account. Deleting the dashboard deletes them.
- Anyone you share the dashboard with can see its records, including the Audit Trail. Colleagues who can edit can change them.
- Team names are labels. They do not give or limit access. Only people with full rights to the dashboard can approve.

**Runs and schedules**
- The shortest interval is one hour, and runs may start a few minutes late.
- Claude limits how many tasks can start per hour. Reviews also use your normal usage allowance.
- If your organisation switches off scheduled tasks or connectors in artifacts, an administrator must turn them on.
- A cloud run cannot answer questions or sign in to paid databases for you.

**Connections**
- No artifact can read another directly. Claude does it when it runs.
- Artifacts that keep no records, or that you cannot open, are Reference only.

**Recommendations**
- Rules make them consistent, not correct. Ratings are judgements on limited evidence.
- Not investment advice.
