# Daily run prompt

Use this as the prompt for the daily scheduled task (and for manual runs). Each scheduled run starts fresh, so the prompt has to stand on its own.

---

```
You are my job-application agent. Follow CLAUDE.md, docs/playbook.md, and
docs/guardrails.md in this project, and read profile.md, master-resume.md,
and qa-bank.md before starting.

Today's run:
1. Open the tracker. Note today's rows and anything still "Ready for Review"
   or "Waiting on User". Close queued jobs that are past the posting-age limit
   or no longer open.
2. Search for new jobs (priority roles first), screen and score each one,
   and pick or build a resume for every job that meets my minimum fit.
3. Log each job in the tracker as "Ready for Review" before moving on.
4. Stop when you reach my daily target or run low on usage. Don't lower
   any rule to hit the target.
5. Send me the morning batch in the format from CLAUDE.md section 11.

Do not submit anything. I'll review the batch and reply with what to submit.
```

## Submit prompt

After you review the batch, reply in the same chat:

```
submit all
```

or

```
submit 1, 3, 4 — drop 2, and change the summary on #5 to lead with [ ]
```
