# Test results, version 3.2

Tested on 26 and 27 December 2026 in one paid Claude account and one desktop browser. Phone behaviour was tested in a simulated touch screen.

## Creating a task is not the same as running it

| Question | Result |
|---|---|
| Does Claude accept the corrected call? | **Yes.** Three tasks were created with it, two recurring and one on request. Each returned a task ID, appeared in Claude's own list and is set to open a new session for each run |
| Are the next run times right? | **Yes.** Daily at 2:00 am and Mondays at 5:00 am India time were both listed at the right hour, one to three minutes after |
| Does pausing and deleting work? | **Yes**, on a real task |
| Does the same call work from a page, unattended? | **Yes, in another dashboard** in the same account that makes the call the same way. Its task opened a new session, read its instructions from the dashboard, researched for eight minutes and saved its results back |
| Has this dashboard done a full unattended review? | **Not yet.** The test session was not allowed to start one by itself. It needs the account holder to press the button |

## New in 3.2, passed in a simulated Claude service

115 automated checks. The simulated service refuses a call without the session setting, with the same error, so the earlier version fails here.

| Area | What was checked |
|---|---|
| Creating | The setting is sent as a true or false value, with no session ID. Unclear answers, repeated saves and existing tasks never lead to two active tasks |
| Schedules | Create, edit, pause, resume, run now, delete, history, two at once, and changes made in Claude itself |
| Runs | Pause, resume, cancel, restart, retry and delete. Unavailable actions say why |
| Honest status | Nothing is shown as Active, Paused or Cancelled before it is. A refused pause leaves the schedule Active |
| Records | Deals, reviews and decisions were unchanged after every delete |
| Upgrade | A failed 3.1 schedule kept its settings and was finished with one task |

## From 3.1, passed with the real service

A review for 13 to 26 December 2026, requested in the dashboard and carried out from a chat, saved 23 real deals. They were read back and matched. Offered again under longer names, all 23 matched the saved ones. 11 of the 17 listed sources were not opened, so it is recorded with gaps.

## Not tested

| Area | Why |
|---|---|
| Pausing and resuming a real running review | Needs a real run first |
| Ending a session directly from the page | Claude offers it only in some accounts |

## From 3.0.1, passed

127 automated checks, in Demo and in a test Live workspace, repeated for 3.2:

| Area | What was checked |
|---|---|
| Numbers and charts | Every summary card, sector bar, date point, capital total and History number opened a list that matched the raw records |
| Names and labels | Every company link opened the right profile. Investor, sector, stage, score, confidence, recommendation, person, source, review, audit and connection links opened the right detail |
| Going back | Filters, search, page, scroll position and open panels were restored |
| Descriptions | Shown for every kind of control found, fully on screen, never two at once, by pointer, keyboard and touch |
| Safety | Unsaved text asks before leaving. Row menus do not open the deal |

Buttons labelled Close have no description, because the label says it all. External links were checked for the right address and a new tab; the publishers' pages were not reopened.

The results below are from 3.0. The dashboard and package checks were repeated for 3.2.

## From 3.0, passed

| Area | What was checked |
|---|---|
| Dashboard | 194 automated checks: every page and control, Demo and Live isolation, unsaved edits, failed saves, permissions, keyboard use, and widths of 380, 820 and 1,360 pixels |
| Scoring | The dashboard and the skill give the same score and recommendation for all 38 demonstration deals |
| Live review | One real overlapping review, 8 to 21 June 2026, saved to a real private dashboard. It found 23 deals: 14 updated and 9 new. None was counted twice |
| Added publisher | One new source was opened during that review. It worked but only listed recent stories, so it was recorded as "nothing for this period" |
| Human entries | A decision, a team deal, a custom criterion and the earlier saved review were unchanged after the second run |
| Conflicting saves | An out-of-date save was refused |
| Schedules | A real Claude scheduled task was created, set to every 2 days at 2:00 am India time, hourly and weekly, paused, resumed and deleted |
| Word and PDF | Reopened and compared: same deals, totals, tables and working links |
| Package | Clean extraction, internal links, file names, and a scan for private information |

Test records and test tasks were removed afterwards. The December review was kept, because the account holder had asked for it.

## Awaiting permission or not tested

| Area | Why |
|---|---|
| Google Drive upload and refusal | No Google Drive was connected. Only the dashboard's own messages were tested |
| Installation in a second Claude account | Needs another account |
| Google Sheets and Notion backups, paid databases | Not connected |

## Failed

None outstanding.
