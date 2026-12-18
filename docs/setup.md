# Setup

About an hour the first time. Most of it is filling in your own information.

## What you need

- A Claude plan with Projects and scheduled tasks (see "Limitations" in the README).
- A browser Claude can use to open job sites and fill forms (for example Claude in Chrome, or the browser built into the Claude desktop app).
- A Google account for the tracker (Google Sheets connector). Gmail connector is optional.
- A folder on your computer for resume files.
- Python 3 with `python-docx`, plus LibreOffice, if you want to run `scripts/check_resume.py`.

## Steps

### 1. Fill in your templates (keep these private)

Copy each file in `templates/` and drop `.template` from the name:

| Template | Becomes | What to put in it |
|---|---|---|
| `profile.template.md` | `profile.md` | Your targets, locations, limits, pay floors, tracker ID, resume folder |
| `master-resume.template.md` | `master-resume.md` | **All** your experience, with several bullet versions where useful |
| `qa-bank.template.md` | `qa-bank.md` | Your answers to common application questions |

Don't commit these filled-in files to a public repo. The `.gitignore` here already ignores `profile.md`, `master-resume.md`, and `qa-bank.md`.

### 2. Create the tracker

1. Create a new Google Sheet.
2. Make three tabs: `Applications`, `Daily Count`, `Events`.
3. Import the matching CSV from `templates/` into each tab (File → Import → Replace current sheet).
4. Copy the sheet's ID (the long string in its URL) into `profile.md`.

### 3. Create the Claude Project

1. New Project. Paste `CLAUDE.md` into the project instructions.
2. Upload `profile.md`, `master-resume.md`, `qa-bank.md`, `docs/playbook.md`, and `docs/guardrails.md` as project files.
3. Connect Google Sheets (and Gmail if you want).

### 4. Build your first resume

In the project, ask Claude to build the `general` library version from your master resume, then check it:

```bash
python3 scripts/check_resume.py path/to/First_Last_Resume.docx
```

Fix anything that reads out of order or runs over one page.

### 5. Do a manual run

Paste the prompt from `prompts/daily-run.md` into a chat in the project. Review the batch closely: fit scores, resume choices, and any skipped jobs. Correct anything that's off. Every correction should become a rule in your profile or Q&A bank.

### 6. Schedule it

Create a daily scheduled task with the same prompt. Pick a time after your usage limit usually resets.
