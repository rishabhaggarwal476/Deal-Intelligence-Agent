# Onboarding

Find out what this account can do before promising anything: create artifacts, save records in an artifact, research the web, schedule tasks, and use Google Sheets, Google Drive or Notion.

## 1. Find an existing dashboard first

Look through the investor's artifacts for one titled "Deal Intelligence Agent" that they own. One created before the rename is titled "Deal Review"; it is the same workspace, so reuse it. If there is one with saved records, reuse it and say so. If its page is an older version, follow "Update" in `dashboard.md`. If there are several, ask which. Never create a second workspace on a repeat setup.

## 2. Create the dashboard

Follow `dashboard.md`. It opens on two choices: **Explore Demo** and **Live: my workspace**. Create it before asking anything else, because both choices need it.

## 3. Offer Demo and Live

> Your Deal Intelligence Agent dashboard is ready. Explore the Demo, a completed June 2026 review, or go to Live, your own empty workspace. For Live, say **Use recommended defaults** or tell me what to change. You can switch at any time.

**Demo.** Point to three things: a potential miss with its sources, the Criteria tab, where changing the maximum cheque from US$5m to US$20m moves GPS Renewables, and the report. The demo is built in, uses real public deals, and never mixes with Live. Nothing in it is a live connection.

**Live.** One short conversation, at most one question at a time, skipping anything already answered:

1. Fund name, or stay anonymous
2. Investment mandate: defaults, or their own words or document. Confirm anything you inferred.
3. Who is on the team, if they want names on decisions. Optional.
4. Where records live: in the dashboard (recommended). Google Sheets, Notion or Excel are optional backups.
5. Other artifacts to connect, if any. Skip by default.
6. Research frequency. Default: when asked. They can set a schedule in the dashboard, or you can with `weekly.md`.
7. Run the first review of the last 14 completed days

**Recommended defaults:** anonymous, the mandate in `assets/default-criteria.json`, records in the dashboard, no connections, no schedule, and the first review now if they asked to run it.

The investor can also do this inside the dashboard. In that case its choices are already saved and a review request is waiting: read them and carry on.

## 4. Finish

Save `settings/setup` and `criteria/v1` if they are not there. Run the review if asked. End in under 120 words: what works, what does not, and one next step. Do not claim a backup, connection or schedule that has not been checked.

## If something is missing

- **Records cannot be saved in artifacts** (Free plan, or turned off by an organisation): the dashboard still works as a snapshot. Follow "Without saved records" in `dashboard.md`.
- **Artifacts are off:** give the review in chat and as a file, and use the blank tracker.
- **Web research is off:** set everything up, and process only evidence the investor supplies.
