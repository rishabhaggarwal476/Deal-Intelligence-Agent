# Run and schedule reviews

Both work inside the dashboard on a paid Claude plan. There is nothing to copy or paste.

## The first time

1. Press **Run Review** or **Schedule**.
2. Claude asks whether this dashboard may use **Claude Code Remote**, the Claude service that runs tasks in the cloud. Choose **Allow**.

Everyone who uses a dashboard is asked separately, and tasks belong to the account of the person who pressed the button.

## Run a review

Choose the period, sectors, mandate and sources, then **Run review now**. The page moves through ten steps, from "Initialising review" to "Review completed". A step is ticked only when Claude has saved it as finished. You also see sources opened, sources that failed and why, and a **Try again** button if a run stops.

You can close the page. The run continues in the cloud.

## Schedule reviews

1. Press **Schedule**. Set how often, the start date, time and time zone.
2. Choose how many days each run reviews, the sectors, mandate, sources, owner and where the report goes.
3. Check the next three run times and press **Create schedule**.

| You want | Set |
|---|---|
| Every 2 days at 2:00 am India time | Every 2 days, 02:00, Asia/Kolkata |
| Every Monday at 7:00 am | Every 1 week, Monday, 07:00 |
| Every 6 hours | Every 6 hours, from your start time |

You can have several schedules. Each has its own task in Claude.

## Manage schedules

Open **Schedules and Runs** and choose **⋯** beside a schedule.

| Action | What happens |
|---|---|
| Run now | Starts one review. The timetable stays as it is |
| Edit | Changes the settings and the same task |
| Pause, Resume | Switches the task off or on in Claude |
| Delete | Deletes the task and its chats in Claude. Reviews, reports, decisions and past runs stay |
| View run history | Shows only that schedule's runs |

Pause, Resume and Delete act on the task first. If Claude refuses, the schedule stays as it was and you see why.

## Manage runs

Every review you started, and every scheduled one, is in the same place.

| Action | When | What happens |
|---|---|---|
| Pause | Running | Claude stops after its current step and saves its place |
| Resume | Paused | A new session continues after the last finished step |
| Cancel | Queued, running or paused | Claude stops at its next check. Confirmed deals stay |
| Retry | Failed | Continues after the last finished step |
| Restart | Ended or paused | Starts a new run from the first step |
| Delete | Not running | Removes the progress record. Results stay |

**Pausing and cancelling are not instant.** Claude has no pause button for a session that is already working, so it looks for your request before each step and during long ones. Until it has stopped you see "Pause requested" or "Cancellation requested". In accounts where Claude lets a page end a session, Cancel uses that.

Only one review runs at a time. A second one is **Queued** until the first ends.

## Saved is not the same as active

| Status | Meaning |
|---|---|
| Setup required | Your choices are saved, but no working task was found in Claude. Nothing will run |
| Active | The task was found in your Claude account, switched on, at the time shown |
| Paused | The task exists but will not run |

**Check status** looks again. If you pause or delete the task in Claude itself, the dashboard notices when you check.

## Good to know

- Claude's scheduler works hourly, daily or weekly. For anything in between, such as every 2 days, a short check runs once a day and stops at once if no review is due.
- Runs can start a few minutes late. The shortest interval is one hour.
- If a run needs approval for something, it waits. Open the task at claude.ai/scheduled-task to answer or to choose automatic approval. A connector you have set to ask every time still waits for you.
- Every run opens a new Claude session and reads your criteria, sources, decisions and past deals from the dashboard. You can close or delete the chat you set it up from.
- Overlapping periods do not create duplicates. Matching deals are updated.
- Every review is a draft. Nothing is approved or sent.

## If a run is missed

Open **Schedules and Runs** and look at its run history, then press **Check status**. If a run started but recorded nothing, open it at claude.ai/scheduled-task to see why. Reviews cover 14 days by default, so the next run picks up what was missed.
