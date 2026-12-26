# Reports, approval and history

## The report

It is built from one saved review version, so there is nothing to upload. It holds the period, status and counts; up to three potential misses; two or three justified passes; up to three lessons; every deal with a source link; and coverage. Give fewer if the evidence does not support them.

**Open report** in the dashboard downloads **Word** and **PDF** with the same content, plus a web page, a register for Excel or Sheets, and plain text. This needs neither you nor Google Drive. The PDF writes the rupee sign as "Rs". Demo files say SAMPLE; unapproved files say DRAFT.

If asked for the files in chat, use `deal_tools.py export RECORDS --review ID --out DIR`. It makes the same documents and names. Never retype a report from memory.

## Google Drive

Optional. It needs Google Drive connected in Claude. The person sets `settings/drive`: `folder`, `format` (Word, PDF, or Word and PDF), `auto` (save each finished review), `state`.

**Check:** open the folder and confirm from its details that you may add files. Leave no test file behind. Save `settings/driveStatus`: `result` (`ok`, `readonly`, `permission`, `failed`), `folderName`, `message`, `checkedAt`. If they decline access, save `permission`, stop asking, and carry on without Drive.

**Upload:**
1. Look in `uploads` for the same review version and format with result `ok`. If that file still exists, stop.
2. Look in the folder for the same file name. If found, record it and stop.
3. Otherwise upload, then read the uploaded file's details to confirm it exists. Only then save `uploads/<ID>` with `result: "ok"`, `file`, `fileId` and `url`.
4. If it fails, save `result: "failed"` with the reason. A retry updates the same upload ID.

An approved version is a separate file from its draft. Never change folder sharing. Never send a report to anyone unless told to.

## Approval

Only a person approves. In the dashboard they press **Approve** and choose the approver. That records the version and the final recommendations at that moment. A recommendation and an approval status are separate things. Approval sends nothing, and a later version needs its own. Never fill in an approval for someone, or press Approve in a browser.

## Decisions

The team can change a call, rate criteria, assign an owner, comment, watch a deal and set our history. The original recommendation always stays beside theirs. Earlier versions are kept.

## Looking back

For a past period, follow `research.md` with those dates and only evidence from that time. Save it as its own review. To check whether a miss still matters, look for new rounds, whether the original objection still holds, and whether an entry is still possible.
