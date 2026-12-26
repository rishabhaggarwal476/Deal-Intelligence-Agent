# Upgrade checklist

## Your Claude account

1. Download the register from your current dashboard, as a backup.
2. Install `Deal-Intelligence-Agent-Claude-Skill.zip`, then delete the earlier version of this skill. The skill has a new name, so it does not replace the old one by itself.
3. In a new chat, say: **"Update my Deal Intelligence Agent dashboard to the new version and keep all my records."**
4. Check that your deals, decisions and reviews are still there.
5. Press **Run Review** or open **Schedule**, and choose **Allow** when Claude asks. This is needed once.
6. If you already have a schedule, it is under **Schedules and Runs** with its settings kept. If it says Setup required, open it and press **Finish setting up**; otherwise save it once. The dashboard says Active once it has found the task. Then look at claude.ai/scheduled-task and delete any older task for this agent, so reviews do not run twice.

| Replaced | Kept |
|---|---|
| The skill | Deals, reviews and approvals |
| The dashboard page | Decisions, comments and watchlist |
| The Demo | Criteria versions |
| | Connections and the dashboard link |

Do not delete the old dashboard. Its records live inside it.

## Your GitHub repository

1. Extract `Deal-Intelligence-Agent-GitHub-Package.zip`.
2. Replace the whole contents of the repository with the extracted files, so `README.md` sits at the top level. Remove files that are no longer in the package.
3. Keep anything you added yourself, such as your own licence choice.

Never upload your dashboard, its link, exported live reports or a filled tracker to the repository.
