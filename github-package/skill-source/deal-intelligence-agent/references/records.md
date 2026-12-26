# Records

The dashboard's saved records are the single source of truth. Each is a small document at `collection/id`. Read the current records at the start of every run; chat memory is not an archive. Demo data is inside the page and is never written to these records.

## Who writes what

| Collection | Holds | Written by |
|---|---|---|
| `criteria` | `v1`, `v2`… one per version, with `by` and `effective` | Person, or Claude after they confirm |
| `team` | Name, role, optional email, `active`. IDs never change | **Person** |
| `sources` | Added or changed sources, `active`, `archived` | **Person** |
| `manual` | Deals and evidence the team entered | **Person** |
| `decisions` | Per deal: call, reason, owner, ratings, rules, watch, log | **Person** |
| `approvals` | Per review: `by`, `actor`, `at`, `version`, `final` | **Person** |
| `links`, `resolutions`, `reassessments` | Connection settings, conflict choices, saved comparisons | **Person** |
| `schedules` | One per schedule: name, timing, scope, `member`, `createdBy`, `state` (`on`, `paused`, `removed`) | **Person** |
| `scheduleState` | Same ID: what was found in Claude, and `last` | Page, after it checks the task. Claude only for `last`, or when setting it up in chat |
| `controls` | A pause or cancellation the person asked for | **Person**. Claude deletes it once it has stopped |
| `settings` | `setup`, `drive`. `scheduleWanted` and `schedule` are from earlier versions | **Person** |
| `settings` | `meta`, `driveStatus`, `lock`, `workspace` | Claude |
| `deals` | One per economic event | Claude |
| `reviews` | One per period and version. Never edited after saving | Claude |
| `runs` | One per run | Claude. The page sets Paused or Cancelled only when no session is left, and can delete one |
| `checkpoints` | Where a run can continue from | Claude |
| `sourceChecks` | Latest check of each source | Claude |
| `uploads` | One per file sent to Google Drive | Claude |
| `linkStatus`, `facts`, `conflicts` | What each connected artifact gave | Claude |
| `requests` | Work for Claude | Page adds, and sets `launch` when it starts Claude. Claude sets `running`, then `done`, `failed`, `paused` or `cancelled` with `result` |
| `audit` | Who did what | Page for people, Claude for its own work. Add only, never edit or delete |

If someone dictates an entry for a **Person** collection, read it back and get a yes before writing it. The exception is an approval, which only they can give, in the dashboard. Keep earlier values in `log`. Give the audit entry `actor: {type: "claude"}` and say in `reason` who asked.

A team member's name is a label. It gives no access. Access is set by sharing the artifact.

## Identifiers

IDs never depend on a row number or a name typed differently.

| Thing | ID |
|---|---|
| Company | `C-` + short name. One per company, across all its deals and artifacts |
| Transaction | `D-YYYYMM-` + company + round. One per economic event |
| Review | `R-` + start + end + version, such as `R-20260601-20260614-v1` |
| Run, audit entry, upload | `RUN-`, `A-`, `UP-` + time |
| Made by the dashboard | `SCH-` schedule, `U-` member, `K-` criterion, `S-` source, `M-` team deal, `L-` connection, `Q-` request |

## Main shapes

Leave out what is unknown. Times are UTC, such as `2026-06-15T03:30:00Z`.

- **deal:** `company`, `companyId`, `aliases[]`, `website`, `business`, `sector` (Healthcare, AI, Deep tech), `stage`, `type` (Equity, Debt, Strategic, Acquisition), `date`, `dateNote`, `amount`, `currency` (`USD m`, `INR cr`), `usd` (only if a source gave it), `amountNote`, `mixed` (true if part went to existing holders), `investors`, `valuation`, `valuationKnown`, `postUsd` (US$m), `india`, `call`, `reason`, `confidence`, `fit`, `ratings` (factor or `K-` ID: `[0-5, reason]`), `rules` (`K-` ID: `[pass|fail|unknown|na, reason]`), `notApplicable[]`, `score`, `coverage`, `evidenceNeeded[]`, `quality`, `economics`, `thesis`, `risks[]`, `questions[]`, `change`, `action`, `later[]`, `sources[]` (`name`, `url`, `date`), `fromManual` (the `M-` ID it came from), `updated`, `exception`
- **review:** `from`, `to`, `run`, `criteria`, `version`, `status` (`Draft`), `coverage[]` (`sector`, `level`, `why`), `dealIds[]`, `newIds[]`, `counts` (`raw`, `duplicates`, `excluded`, `unresolved`, `shared`), `misses[]`, `passes[]`, `lessons[]`, `changes[]`, `excluded[]`, `unresolved[]`, `searches[]`. `calls` and `snapshot` are added by `seal`
- **run:** `requestId`, `from`, `to`, `startedAt`, `updatedAt`, `finishedAt`, `status` (Running, Paused, Cancelled, Succeeded, Partly succeeded, Failed), `trigger` (On request, Scheduled), `schedule`, `attempt`, `stage`, `steps`, `criteria`, `sectors`, `mandate`, `sources`, `sourcesOk[]`, `sourcesFailed[]` (`id`, `error`), `checked`, `failed`, `found`, `added`, `reviewId`, `note`, `error`. See `running.md`
- **settings/workspace:** `url`, `slug` of this dashboard. Private, so never copy it into the skill or a report
- **sourceCheck** (same ID as the source): `lastAttempt`, `lastSuccess`, `result` (`ok`, `zero`, `failed`, `blocked`), `found`, `unique` (deals no other source gave), `items[]` (`dealId`, `url`), `error`, `runId`
- **upload:** `reviewId`, `file`, `result` (`ok`, `failed`), `url`, `fileId`, `error`, `at`
- **audit:** `at`, `tz`, `actor`, `action`, `record` (`col`, `id`, `label`), `company`, `changes[]` (`field`, `from`, `to`), `reason`, `runId`, `result`, `events[]`

Never put credentials, tokens or passwords in any record, or an email address outside a member's own email field.

## Saving a run safely

1. **Claim the run.** Read `settings/lock`. If it holds a run less than two hours old, stop and say one is in progress, unless it names the run you are continuing. Otherwise save `{runId, at}` against the version you read. If that save is refused, another run started first, so stop.
2. Put the records you need in one JSON file, `{collection: {id: document}}`. Keep an untouched copy.
3. Run `scripts/deal_tools.py match` on what you found, then update, absorb or add as it says.
4. Run `score`, then `seal --review <ID>`, then `validate --saved <untouched copy>`. Fix everything reported.
5. Run `docs` to split them into one file per record. It refuses to write person-only collections.
6. Save up to 50 records at a time. For a record that already exists, save against the version you read. If it changed meanwhile, read again and merge; never force. Save new and updated deals first, then the review, then source checks and the audit entry, then the run's last steps.
7. Read back the review and two deals. Update `settings/meta`, then delete the lock.

Record progress in `runs` as `running.md` says, whether the run was started here or from the dashboard. If a run stops half way, save its checkpoint, record it as Failed or Partly succeeded, and delete the lock. Running it again uses the same deal IDs, so nothing doubles.

## Versions

The same period run again becomes the next review version and starts as a draft, even if the last one was approved. A deal's current details can improve over time, while each review keeps its own `snapshot` of what it said.

## Backups

Optional, one direction only: dashboard to Google Sheets, Notion or Excel. Use `deal_tools.py workbook` for the file. Never read a backup over newer records.
