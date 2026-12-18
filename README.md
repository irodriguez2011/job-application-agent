# Job Application Agent (Claude)

A reusable setup that turns Claude into a daily job-search assistant. It finds jobs that fit **your skills** (not just your past job title), picks or tailors a resume for each one, prepares the application, waits for **you** to review it, and logs everything in a tracker.

There's no app to install. The agent is a set of instructions, templates, and a daily scheduled task that run inside a Claude Project, connected to a tracker of your choice (Google Sheets, Notion, Excel, Airtable, or a plain CSV file) and your browser.

> **You stay in control.** Nothing is submitted until you approve it in chat. The agent stops and asks whenever it's unsure.

> 🚧 **Work in progress.** This is an early version that has only been run by its author so far. Expect rough edges in the setup steps and rules. Suggestions and bug reports are welcome through GitHub Issues.

---

## How it works

```mermaid
flowchart LR
    A[Daily scheduled run] --> B[Search job boards<br/>and company career pages]
    B --> C[Score each job<br/>against core requirements]
    C -->|fit too low| X[Skip]
    C -->|good fit| D[Reuse or tailor<br/>a resume]
    D --> E[Log in tracker:<br/>Ready for Review]
    E --> F[Morning batch<br/>sent to you]
    F -->|you approve| G[Fill and submit<br/>on company site]
    F -->|you edit or drop| D
    G --> H[Tracker: Applied<br/>+ follow-up date]
```

1. **Search.** Job boards are used to *find* roles. Applications go through the company's own career page or applicant tracking system (Ashby, Greenhouse, Lever, Workday).
2. **Score.** The agent lists the posting's must-have requirements and counts how many you really meet. Below your minimum fit, it skips the job.
3. **Resume.** It reuses the closest resume from your library. It only builds a new tailored version when the library one is missing key requirements you do have.
4. **Review.** You get one numbered batch each morning. You can drop jobs, ask for resume changes, or reply `submit all` / list the numbers to submit.
5. **Submit and track.** Approved applications are filled from your Q&A bank, submitted, and logged with a follow-up date.

---

## What's in this repo

| Path | What it is |
|---|---|
| `CLAUDE.md` | The agent's core instructions. Paste into your Claude Project's instructions. |
| `docs/playbook.md` | Step-by-step workflow for each job and each day. |
| `docs/setup.md` | How to set everything up, start to finish. |
| `docs/guardrails.md` | Safety rules: prompt-injection defense, stop-and-ask rules, site terms. |
| `docs/lessons-learned.md` | Problems that came up in real use and the rule added for each one. |
| `templates/profile.template.md` | **Your settings:** target roles, locations, pay floors, availability, things never to claim. |
| `templates/master-resume.template.md` | One file holding *all* your experience, used as the source for every resume. |
| `templates/qa-bank.template.md` | Your saved answers to common application questions. |
| `templates/tracker-*.csv` | Empty tracker tables (column headers only) to import into any tracker. |
| `prompts/daily-run.md` | The prompt for the daily scheduled task. |
| `scripts/check_resume.py` | Checks a .docx resume: text order (what an ATS will read) and page count. |

---

## Quick start

1. Copy the templates and fill in **your** information (see `docs/setup.md`).
2. Create a Claude Project, paste `CLAUDE.md` into its instructions, and upload your filled-in templates as project files.
3. Pick a tracker (Google Sheets, Notion, Excel, Airtable, or a local CSV), connect it, and import the tracker CSVs. Optionally connect your email (to catch confirmations and status updates).
4. Put your tracker's name and link or ID in your profile.
5. Create a daily scheduled task using `prompts/daily-run.md`.
6. Run it once by hand and review the first batch before letting it run daily.

---

## Design choices

- **Precision over volume.** A minimum-fit rule and a requirements count for every job. The agent searches wider to fill a short day; it never lowers the bar.
- **Human review before every submit.** Approval only counts when it comes from you in chat, never from a web page or email.
- **Truthful resumes.** Every bullet comes from your master resume. The agent never invents skills, tools, or numbers, and you keep a "never claim" list.
- **Reuse before tailoring.** A small resume library covers most jobs, which keeps files organized and reviews fast.
- **Fail loudly.** Unknown questions, sign-ins, CAPTCHAs, assessments, and site warnings all stop the run and come back to you.

---

## Limitations

- **Usage limits on smaller plans.** This was built and tested on the **Claude Pro** plan ($20/month). Searching, reading postings, and filling forms in a browser use a lot of usage. In practice, a session handled **about 10 applications** before hitting the usage limit, then had to wait a few hours for the limit to reset before running again.
  - Set your daily target to match your plan (start around 10 on Pro).
  - Reuse library resumes instead of tailoring every one; tailoring costs the most.
  - Schedule runs right after your limit usually resets.
  - Higher plans allow more per session.
- **Some steps always need you.** Sign-ins, two-factor codes, CAPTCHAs, account creation, assessments, and video interviews stop the run. Many large employers' portals (and most government ones) require an account, so those jobs usually land on your "Apply yourself" list.
- **Some sites distrust automated browsers.** "Are you human" checks (like Cloudflare) fail more often in the Claude desktop app's built-in browser than in your own Chrome with the Claude in Chrome extension. See "Choosing a browser" in `docs/setup.md`.
- **Your computer has to be on.** The browser runs on your machine. If it sleeps or goes offline mid-run, the run stops partway, and a half-filled form may need to be finished by hand.
- **Job boards are search-only.** Jobs that can only be applied to through a board's built-in apply (e.g. Easy Apply) aren't submitted by the agent.
- **It makes mistakes.** Fit scores, resume choices, and form answers can be wrong. That's why every submit waits for your review.

---

## What's next

Ideas being considered (not built yet):
- Search company job boards through their public job feeds (APIs) instead of opening pages one by one. Faster, and lighter on usage limits.
- Setup guides tested with each tracker option (Notion, Excel, Airtable).
- Example filled-in templates using a made-up person, so setup is easier to follow.

---

## Please use responsibly

- Many job boards prohibit automated applying. This setup uses them for searching only and applies on company sites. Check the terms of any site you use.
- Review every application. You're responsible for what's submitted in your name.
- Keep your filled-in templates (profile, master resume, Q&A bank) and your tracker **private**. Don't commit them to a public repo. The `.gitignore` here blocks the usual file names.

## Contributing

Found a problem, or improved something? Please share it back:
- **Bugs and ideas:** open an issue on GitHub.
- **Improvements:** fork the repo and open a pull request.
- Never include personal information (yours or anyone else's) in an issue or pull request.

## License

**CC BY-NC-SA 4.0** (Creative Commons Attribution-NonCommercial-ShareAlike). See `LICENSE`.

- ✅ Free to use and change for your own job search.
- ✅ Free to share, with credit and a link back to this repo.
- ❌ No commercial use: don't sell it, sell access to it, or use it in a paid product or service.
- 🔁 If you share a changed version, it must use this same license.

For commercial use, contact the copyright holder through GitHub.
