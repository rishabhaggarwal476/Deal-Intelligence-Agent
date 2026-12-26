# Deal Intelligence Agent

**Which Indian venture deals did we miss, and which were we right to pass on?**

Deal Intelligence Agent is a Claude Skill for venture capital and private equity teams. It researches funding rounds and acquisitions in healthcare, AI and deep tech, tests each one against your criteria, and shows the reasoning and sources in a private dashboard. On a paid Claude plan you start and schedule reviews inside the dashboard.

![Dashboard overview](screenshots/1-overview.png)

**[Quick start](#quick-start)** · **[Try the demo](#try-the-demo)** · **Sample report: [Word](samples/Sample-Deal-Intelligence-Agent.docx), [PDF](samples/Sample-Deal-Intelligence-Agent.pdf), [web](samples/sample-review.md)** · **[Known limitations](docs/integrations-and-limitations.md)**

## Quick start

1. Download **[Deal-Intelligence-Agent-Claude-Skill.zip](Deal-Intelligence-Agent-Claude-Skill.zip)**. Do not unzip it.
2. In Claude, open [claude.ai/plugins](https://claude.ai/plugins), choose **Add**, then **Upload plugin**, and pick the ZIP. If your sidebar says **Customize**, use Customize › Skills › **+** › Create skill › Upload a skill.
3. Start a new chat and paste the instruction in [START-HERE.md](START-HERE.md).
4. Choose **Demo** or **Live**.

To run a review, press **Run Review**. The first time, Claude asks whether the dashboard may start tasks for you: choose **Allow**.

Nothing to host or code. Upgrading from an earlier version? Use the [upgrade checklist](docs/upgrade.md). Stuck? See [Installation](docs/installation.md) or [Troubleshooting](docs/troubleshooting.md).

## Try the demo

**Without a Claude account:** download [demo/dashboard-demo.html](demo/dashboard-demo.html), open it in your browser and choose **Explore Demo**.

**With the skill installed:** say "Explore the Deal Intelligence Agent demo".

The demo is a completed review of June 2026: 38 real deals, each linked to its public sources. Try four things:

1. Click any number, bar, investor or score to see what is behind it, then choose **Back**.
2. Open **Rekise Marine** and follow its source links.
3. In **Criteria**, change the maximum cheque from 5 to 20. GPS Renewables moves from "Right to pass" to "Should have looked closer".
4. Open the report and download it in Word or PDF.

Not sure what something means? Rest your pointer on it. On a phone, press and hold.

![Clicking and descriptions](screenshots/6-explore.png)

## Example recommendations

| Deal | Recommendation | Why |
|---|---|---|
| Rekise Marine, seed, US$9.7m | Should have looked closer | Says it has delivered a vessel. Order value and price undisclosed. |
| Immuneel Therapeutics, Series B, ₹100 crore | Should have looked closer | Approved cell therapy on sale. Patient numbers and price undisclosed. |
| Ethereal Machines, Series B, US$28.5m | Right to pass, on price | Valued at about 128 times reported FY25 revenue. |
| Sarvam AI, Series B, US$234m | Right to pass, on mandate | A US$5m cheque would buy about 0.3%. |

None of the 38 reached "Should have done". Undisclosed prices were the main reason. A [full assessment](samples/sample-assessment.md) shows the working.

![Deal assessment](screenshots/2-assessment.png)

## Demo and Live

One switch, always visible. **Demo** is sample data you can change and reset. **Live** is your own workspace, empty until you run a review or add a deal. Neither can change the other, and demo downloads are marked as samples.

## What to say to Claude

Reviews and schedules run from the dashboard. These also work in a chat:

- "Run this week's review"
- "Review 1 to 14 March 2026"
- "Connect my deal sourcing artifact"
- "Process my waiting Deal Intelligence Agent requests", if your plan cannot start tasks from the dashboard

## Make it yours

- **Criteria.** Nine factors add up to 100 points, all editable. Add your own weighted criteria, rules that must pass, and notes. You see what would change before saving. Missing evidence is never treated as a failure.
- **Deals.** Add a deal with a company name and one link. It stays a lead, outside the totals, until someone verifies it. Possible duplicates are flagged first.
- **Team.** Name owners, reviewers and approvers. History stays when someone leaves.
- **Sources.** Add any news or announcements page. Each run shows what it gave, and tells "nothing found" apart from "could not open".

![Changing criteria](screenshots/3-criteria.png)

Read how deals are assessed in the [methodology](docs/methodology.md).

## Run and schedule reviews

1. Press **Run Review**. Choose the period, sectors, mandate and sources, then **Run review now**.
2. Watch the ten steps. Each is ticked only when Claude records it as finished, with what it found and any source that failed.
3. Close the page if you like. The review runs in the cloud and the results appear in the dashboard.

**[Schedules](docs/schedules.md)** work the same way: any whole number of hours, days or weeks, such as every 2 days at 2:00 am India time. Each run opens a fresh Claude session, so nothing depends on a chat staying open.

**Schedules and Runs** lists them all. The ⋯ menu runs, edits, pauses, resumes or deletes a schedule, and pauses, resumes, cancels, restarts, retries or deletes a run.

![Schedules and runs](screenshots/7-runs.png)

## Reports and records

- **[Reports](docs/reports.md).** Word and PDF from the same saved version. Google Drive is an optional archive.
- **Audit Trail.** Who changed what and when, with the old and new values.

![Sources](screenshots/4-sources.png)

## Other artifacts

[Connect](docs/connected-artifacts.md) a sourcing, outreach, portfolio or CRM artifact to see whether you had already met or rejected a company. Claude does the exchange and the dashboard shows the true status. Some can only be linked, and are labelled **Reference only**.

## Privacy

- **This download** holds public June 2026 research, and no fund data, accounts or keys.
- **Your records** stay in your own private dashboard. They never come back here.
- Claude does not contact founders, approve reviews or share anything by itself.

## What your Claude plan allows

| | Free | Paid plans |
|---|---|---|
| Demo, criteria, scoring, Word and PDF | Yes | Yes |
| Research | Within your usage limits | Within your usage limits |
| Records saved in the dashboard | No. Snapshot plus workbook | Yes |
| Run Review and schedules inside the dashboard | No. Ask in a chat | Yes |

Plans change; [Claude's help centre](https://support.claude.com) is the authority. Work accounts may need an administrator to allow uploads.

## Known limitations

- Public sources miss small rounds and most valuations. Each review says where coverage is thin.
- Reviews use your Claude usage allowance. Running and scheduling from the dashboard need a paid plan and your permission once.
- Recommendations are research support, not investment advice.

[Full list](docs/integrations-and-limitations.md) · [Release notes](RELEASE-NOTES.md) · [Test results](docs/test-results.md) · [Version history](CHANGELOG.md) · [Licence](LICENSE)

## In this repository

| Item | Use |
|---|---|
| **Deal-Intelligence-Agent-Claude-Skill.zip** | **The only file to upload to Claude** |
| START-HERE.md | The instruction to paste after installing |
| demo/ | Dashboard you can open in a browser |
| samples/ | June 2026 report in three formats, one assessment, deal register |
| docs/ | Guides and test results |
| skill-source/ | The same skill, unzipped, for reading |
