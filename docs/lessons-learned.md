# Lessons learned

Things that went wrong in real use, and the rule added to stop them from happening again. When something new goes wrong, add it here and turn it into a rule in `CLAUDE.md` or `docs/guardrails.md`.

| What happened | Rule added |
|---|---|
| In one batch, about a quarter of the approved jobs (10 of 41) had closed by the time they were submitted. | Re-check that a posting is still open right before preparing it **and** again right before submitting. |
| Two runs on the same day added the same job twice. | Re-check the tracker for today's rows right before adding any job. |
| An older copy of the instructions overwrote newer rules. | Re-read a file right before editing it, and never write back an older copy. |
| Resume files named after the company and role looked like obvious ATS tailoring. | Always use the same plain file name (`First_Last_Resume.docx`). Keep company and role in the folder name only. |
| A resume left the bottom third of the page empty. | Fill the page with more real experience; check every new version visually. |
| A site's "autofill from profile" swapped in an old resume and changed demographic answers. | Check the attached file and every answer right before submitting. |
| A browser extension started auto-filling a form on its own. | Cancel third-party autofill and verify every field. |
| A job met the overall fit threshold but required hands-on admin of a specific platform the user had never used, which was the core of the job. | Must-have check: skip when the missing requirement *is* the job, and flag it as a stretch. |
| Low-value jobs filled the daily batch and burned through usage limits. | Precision over volume: a minimum-fit rule with a requirements count, and a smaller daily target. |
| Applying many times to one company in a day looked like spam to recruiters. | Per-company limit: at most 2 a day unless the roles are clearly different; never 5+. |
| Job boards can flag accounts that auto-apply. | Boards are search-only; apply on company sites; stop at any site warning. |
| A form asked a question with no saved answer and the agent guessed. | Unknown question → don't submit; ask the user, save the answer, then finish. |
| A demographic question's format (single choice vs. multiple choice) didn't match how the saved answer was written. | Save answers for each form variation (multi-select, single-select, separate Hispanic/Latino question). |
