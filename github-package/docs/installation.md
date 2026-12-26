# Installation

Checked against Claude's help pages on 26 December 2026. Menus can change.

## Before you start

- A Claude account, on the web or in the desktop app. Running and scheduling from the dashboard need a paid plan
- On a work account, scheduled tasks and artifact connectors allowed by an administrator
- Web search turned on
- **Code execution and file creation** turned on in Settings › Capabilities. Some accounts call it **Create and edit files**. On a work account, an administrator controls this.

## Install

1. Download `Deal-Intelligence-Agent-Claude-Skill.zip`. Do not unzip it. Some browsers unzip automatically; if so, turn that off and download it again.
2. Open [claude.ai/plugins](https://claude.ai/plugins) and choose **Add › Upload plugin**. If your sidebar says **Customize**, use Customize › Skills › **+** › Create skill › Upload a skill.
3. Pick the ZIP and make sure the skill is turned on.
4. Start a new chat and paste the instruction from [START-HERE.md](../START-HERE.md).

5. In Live, press **Run Review** and choose **Allow** when Claude asks. This is needed once.

Upload the skill ZIP, not a ZIP of this whole repository.

## Update

Follow the [upgrade checklist](upgrade.md).

## Remove

1. If you have a schedule, delete it in the dashboard first, and check at claude.ai/scheduled-task.
2. Turn off or delete the skill where you installed it.
3. Your dashboard is separate. Delete it from your artifacts to erase its records. That cannot be undone, so download the register first.
