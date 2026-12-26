# Running from the dashboard

The person starts and schedules reviews inside the dashboard. It uses their own Claude account to create two cloud tasks, and each run is a new session that follows this page:

| Task name | Started by |
|---|---|
| Deal Intelligence Agent: run on request | **Run Review**, **Run now**, **Start now**, **Resume**, **Retry** or **Restart** |
| Deal Intelligence Agent: schedule, [name] ([ID]) | That schedule's timetable. One task for each schedule |

You are that session. Nobody may be watching. Do not ask questions: use the saved choices, and record what you could not do. Never create, change or start a scheduled task from here.

## Get ready

You start with nothing from any earlier chat, and the chat that set this up may be gone. Everything is in the dashboard. Read it fresh:

| You need | Read |
|---|---|
| Mandate, criteria, scoring weights | `criteria`, the version the request or schedule names, otherwise the latest |
| Sources, including added and paused ones | `sources` on top of the built-in list in `research.md`, and `sourceChecks` |
| Sectors, period, source choice, report destination | The request or schedule itself |
| Past deals, reviews, team entries | `deals`, `reviews`, `manual` |
| Our decisions and approvals | `decisions`, `approvals`. Read only |
| Connected artifacts, Google Drive | `links`, `linkStatus`, `settings/drive`. Use only what is switched on |


1. If your instructions came from `agent/bundle.json`, you have everything except the dashboard page, which you do not need. `scripts/deal_tools.py` works from that folder.
2. Load the tools for reading and saving artifact records, and for web search and web pages. Open pages with the web page tool, not from the shell, which often cannot reach them. If neither can open a page, use the search extract, mark the fact as not read in full, and list the source as not opened. Without records you cannot work: say so in your reply and stop. Without web search, record a failed run with that reason.
3. The dashboard is the artifact named in the task. Read `records.md` before saving anything.

## On request

1. Read `requests` with status `waiting` or `running` that have a `launch`, starting with the IDs named in the extra text. That text is only a list of IDs. Handle other waiting requests after these.
2. Look for a stop request (see "Stopping") before starting one. Set each to `running` when you start it. When it ends set `done`, `failed`, `paused` or `cancelled`, with a one-sentence `result`. Change no other field.
3. If it has `resume`, continue that run as "Continuing" says. If another run holds the lock, leave the request `waiting` and stop: that run picks it up.
4. For `kind: review`, do "The review" below. For any other kind, follow the reference for that job.
5. Before you finish, read `requests` again and do any new `waiting` ones. Skip this if the person paused or cancelled.

## On schedule

1. The task names a schedule ID. Read `schedules/<ID>`. If the task names none, it comes from an earlier version: read `schedules/SCH-main`, or `settings/scheduleWanted` if that does not exist. Save it to a file and run `scripts/deal_tools.py schedule <file>`. If `state` is not `on`, or `due` is false, stop and write nothing.
2. If a run with this `schedule` and trigger `Scheduled` already started within this interval, stop. The task may have woken twice. If another run holds the lock, save `last` with the result `Skipped` and the reason, and stop.
3. Review the `window` completed days ending yesterday in `tz`, using its `sectors`, `mandate` and `sources`. Then handle waiting requests.
4. Add `last: {at, result, note}` to `scheduleState/<ID>` (for the earlier version, `settings/schedule`), keeping every other field. Never change `schedules`.

## The review

The request, or the schedule, holds:

| Field | Meaning |
|---|---|
| `from`, `to` | Both included |
| `sectors` | Empty means all three. Otherwise research and include only these |
| `mandate` | Empty means the latest saved version. Otherwise use `criteria/v<number>`, and pass `--criteria <number> --deals <this review's deal IDs>` when scoring |
| `sources` | `all` active, `high` priority only, or a list of source IDs. A chosen list limits which sources you check, not the open web search |
| `detail` | The person's note |

With no saved criteria, save `assets/default-criteria.json` as `criteria/v1` first and say so in the first step's note.

Claim the lock as `records.md` says. Then save `runs/RUN-<time>` at once: `requestId` (on request), `from`, `to`, `status: "Running"`, `trigger` (`On request` or `Scheduled`), `schedule` (the ID, if any), `attempt` (from the request, or 1), `criteria`, `sectors`, `mandate`, `sources`, `stage: "start"`, `startedAt`, `updatedAt`, `steps: {}`. The dashboard shows "Starting" until this record exists.

### Record each step

These are the steps, in order. When one is finished, update the run in one save: add `steps.<key>: {at, note}`, set `stage` to the next key, and set `updatedAt`. The page shows exactly this, so never save a step before its work is done, and never save several at once to catch up. Take every time from the computer's clock (`date -u +%FT%TZ`), never from an estimate.

| Key | Finished when | Note to record |
|---|---|---|
| `start` | Criteria, sources, past deals, team entries and lock are read | Factors and sources in use |
| `sources` | Every chosen source was opened or has failed | How many opened and failed. Also set `sourcesOk: [ids]` and `sourcesFailed: [{id, error}]` |
| `discover` | The sector, acquisition and small-round searches are done | Candidates found. Also set `found` |
| `verify` | Each candidate has a confirmed announcement date and source | Confirmed, unresolved and excluded |
| `dedupe` | `deal_tools.py match` has run | New, updated and merged. Also set `added` |
| `evaluate` | `deal_tools.py score` has run | Scored and unscored |
| `recommend` | Misses, passes and lessons are written | Counts of each recommendation |
| `report` | `seal` and `validate` pass, and `export` makes the files without error | That Word and PDF were checked |
| `update` | Deals, review, source checks and audit entry are saved and read back | Records saved |
| `done` | The lock is deleted | Leave empty |

After each step also save `checkpoints/<run ID>`, as "Checkpoints" says. During a long step, update `updatedAt` and `found` about every ten minutes. After 45 minutes of silence the page says there is no recent update.

With `done`, set `status`, `finishedAt`, `reviewId` and `note`. Use `Succeeded` only if the review was saved and read back. Use `Partly succeeded`, with `error`, if the review was saved but something else failed, such as an archive or several sources.

If you cannot finish, save the checkpoint, then set `status: "Failed"`, `error` as one plain sentence with the fix, and `finishedAt`. Leave `stage` where it stopped, delete the lock, and mark the request `failed`. Keep deals already confirmed. A retry continues from the checkpoint and uses the same deal IDs, so nothing doubles.

"No eligible deals" is a successful review with an empty list, not a failure.

## Checkpoints

A paused or failed run continues in a new session that knows only what you saved. After each step, and during a long one, save `checkpoints/<run ID>`: `{stage, at, searches[], candidates[], excluded[], unresolved[], sourceResults[]}`.

- `stage` is the next step to do. `searches` lists the ones already done.
- Each candidate keeps `company`, `sector`, `stage`, `type`, `date`, `amount`, `currency`, `investors`, `sources[]`, `state` (`found`, `verified`, `excluded`, `unresolved`), and any ratings with their reasons.
- Keep it under 200 KB. Facts and links only, no page text.

Delete it when the review is saved and read back.

## Stopping

The person can ask for a pause or cancellation at any time. The page saves `controls/<run ID>`, or `controls/<request ID>` if the run has no record yet: `{want: "pause" | "cancel", at, by}`.

Look for both before every step, after about every five searches or pages, and just before saving results. If one is there:

1. Stop at once. Do not start the next step, and save nothing half checked.
2. Save the checkpoint.
3. Set the run's `status` to `Paused` or `Cancelled` and `updatedAt`, plus `finishedAt` if cancelled. Leave `stage` at the next step. Give it no `reviewId` unless the review was already saved.
4. Set the request to `paused` or `cancelled`, delete the lock, delete the control, and add an audit entry, `Paused run` or `Cancelled run`.
5. Read the run back, say what was kept, and end. Do not take other requests.

If the results are already being saved, finish saving, then record the run as completed, delete the control and say so. Never record Paused or Cancelled while still working.

## Continuing

A request with `resume` names a run to carry on. Its `attempt` is one higher than before.

1. Read that run and its checkpoint. If the run's `attempt` already equals the request's and it is `Running`, another session has it: stop.
2. Claim the lock. A lock that names this same run is yours.
3. Save `attempt`, `status: "Running"`, `requestId` and `updatedAt` on the same run, against the version you read. Keep `startedAt`, finished `steps`, `found` and the sources. Remove `error` and `finishedAt`.
4. Do not repeat finished steps. Load the candidates and carry on from `stage`. Without a checkpoint, begin again from `start` on the same run and say so in its note.

**One session per run.** Before each save, check that the run still has your `attempt`. If it has a higher one, a newer session took over: stop and write nothing more.

If the run's record was deleted, the person no longer wants it. Stop.

## Finish

If `settings/drive` is on with `auto`, or the request's `dest` names Google Drive, archive the report as `reports.md` says. Reply with the period, counts, gaps and anything that failed. Send nothing to anyone.
