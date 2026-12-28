# Set up the whole business or a few roles

Use this checklist in your own private copy. A single owner can do every review. You can run each role by pasting text into a fresh chat. No coding, app connections or GitHub account needed.

## 1. Choose your scope

- [ ] Open the [business setup guide](Business-setup.md) and write down one service, what it includes, how you charge and when work can start.
- [ ] Open [Functions.csv](templates/Functions.csv) in a spreadsheet. Write an actual owner in each row. In a full setup you get all 12 rows. Keep unrelated functions manual.
- [ ] Choose a job ID and reuse it from the first enquiry through the last payment. Name the person who can approve changes.
- [ ] Save a private copy of the [settings card](templates/My-setup.md). Give each role its own settings. Identify the minimum evidence it needs and what it can never do.

If you use GitHub, keep your completed settings, client work and logs outside the public repository. Anyone can see a public fork. See the [workspace guide](Workspace.md) for a private folder, spreadsheet or Notion setup.

## 2. Test each selected role

1. Open the selected file in `roles/` as plain text. Paste its contents into an approved private chat with tools and connections off. For a saved assistant, use that text as its instructions.
2. Take the matching numbered block from [Cases](practice/Cases.md). Paste it in the next message. Do not give the agent the key.
3. Compare the IDs, decision, evidence and next owner with the [answer key](practice/Answer-key.md). Repeat with a duplicate and a missing source. Only the affected work should stop.
4. In a separate chat with the same role, say **Set me up one question at a time.** Confirm the proposed business settings and save them privately.
5. Copy the [procedure and test sheet](templates/Procedure-and-tests.md). Record the real trigger, human check, exception and manual fallback. If a test fails, fix the instructions and run both cases again.
6. Record the reviewer, version and next check in the [agent register](templates/Agent-register.csv). Repeat for each role you chose. You can test them in any order.

Use [Set-Me-Up.txt](Set-Me-Up.txt) in its own fresh chat if you want help designing a different role. It interviews you about one task at a time.

## 3. Connect the handoffs

These steps describe the whole setup. If you skip a role, put a person or your current system in its place. No role needs another one installed.

| When | Roles you can use | What the human passes forward |
|---|---|---|
| Plan the offer | 01 Decisions and 02 Marketing | Current offer, approved claims, audience and exclusions |
| A lead arrives | 03 Sales and 04 Quotes | Job ID, current scope, quote revision and acceptance evidence |
| Work can begin | 05 Onboarding and 11 Coordination | Confirmed prerequisites, time window, assigned person and open issues |
| Work is delivered | 06 Delivery and 07 Client care | Accepted work IDs and proof. Route extras to 04 before committing. |
| The billing event occurs | 08 Billing | Eligible work or periods, draft and issued references, payment status |
| The books are reviewed | [09 Oscar](oscar-bookkeeper/START-HERE.md) and 10 Finance | Checked expenses, unresolved IDs, verified balances and next decision |
| A procedure fails | 12 Improvement and 01 Decisions | Failed example, proposed rule, human decision and retest |

If you use **08 Billing** and **09 Oscar** together, designate one person to own invoice drafts. Give Oscar the same current register as billing and ask him to flag gaps only when a draft already exists. Start with [Oscar’s bookkeeping settings](oscar-bookkeeper/My-setup.md).

[Follow a fictional job](practice/One-job.md) through four of these handoffs. The person passing the work remains responsible until the next person accepts. If a job is cancelled, stop the affected downstream work and have a person review any remaining obligations.

## 4. Run a small pilot

- [ ] Use one sanitized example you have permission to share. Remove test data first. Compare the agent’s answer with the manual result.
- [ ] Keep the [job list](templates/Jobs.csv), [billing records](templates/Work-and-billing.csv) and [open items](templates/Open-items.csv) in your private system. Use existing records wherever possible.
- [ ] Save what actually ran in the [run log](templates/Run-log.csv). Include preparation, checking and correction time. Record approved rule changes in the [decision log](templates/Decision-log.csv).
- [ ] Keep the job manual if the agent misses a decision or adds work. A human handles all client contact, approvals, bookings, system changes and payments.
- [ ] Review open items weekly. Check the current instructions and the last successful run before relying on any reminder. Adding files does not turn on automation.

The [fillable workbook](Service-Business-Workbook.pdf) includes a practice exercise on page 7 and the launch checklist on page 9.
