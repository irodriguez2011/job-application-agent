# Playbook

How a run works, start to finish. `CLAUDE.md` has the rules; this file has the order of steps.

## Before each run

1. Read `profile.md`, `CLAUDE.md`, and `docs/guardrails.md`.
2. Open the tracker. Note today's rows (another run may already be active) and any jobs still "Ready for Review" or "Waiting on User".
3. Re-check queued jobs: close any that are past the maximum posting age or no longer open.

## Per-job workflow

### 1. Find
- Search each site in `profile.md`, rotating through every target role family.
- Start with the newest postings; widen the date filter only if the day is short.
- To find company-site postings, search the applicant tracking system's domain plus a title and location, for example:
  `jobs.ashbyhq.com "solutions engineer" "Remote"`
  `boards.greenhouse.io "customer success" "<your city>"`
- If the same job is on several sites, apply once (on the company's site) and note the other sources.

### 2. Screen
- Location and work arrangement allowed?
- Posted within the allowed window? Still open?
- Experience limit, excluded titles, excluded role types?
- Not a scam or ghost job? No hidden AI instructions?
- Not already in the tracker? Under the per-company limit?

### 3. Score
- List the core requirements. Count how many the user really meets from `master-resume.md`.
- Below the minimum fit: skip.
- Missing the one requirement the job is built around: skip and flag as a stretch.

### 4. Resume
- Pick the closest library version.
- Keyword check: list the posting's must-have skills and confirm the resume covers the ones the user truly has.
- Good match → reuse. Weak match → build a tailored version from the master resume.
- Run `scripts/check_resume.py` on any new version.

### 5. Log
Add the row to the tracker as "Ready for Review", with the posting date and core-requirements count in Notes.

### 6. Batch
Send the morning batch (format in `CLAUDE.md` section 11). Wait for the user's reply.

### 7. Submit approved jobs
- Re-check the posting is still open.
- Fill the form from `qa-bank.md`. Upload that job's resume.
- Check every field and the attached file before submitting.
- Hit any stop-and-ask item → don't submit; mark "Waiting on User".

### 8. After submitting
Status "Applied", Date Applied = today, Submitted By = Agent, Follow-up = +7 days.

## End of day

Send the end-of-day report (format in `CLAUDE.md` section 11) and update the Daily Count tab.

## Resume library: suggested versions

Build each version from the master resume the first time it's needed. Rename or replace these to fit your field.

| Version | Use for |
|---|---|
| `general` | Your main target role |
| `variant-a` | A second role family (e.g. frontend vs. full-stack, analyst vs. engineer) |
| `customer-facing-technical` | Solutions, sales, customer, implementation engineer roles |
| `support` | Technical support, IT support, help desk |
| `people-first` | Customer success, account management, operations, programs |
| `internship` | Internships, if you're eligible |

Tailored versions go in `tailored/<category>/<company-role>/`.
