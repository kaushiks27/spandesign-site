# Template — Plan a Change-Request / New-Work Batch (reusable across projects)

> **Canonical planning procedure for this repo — invoked automatically by CLAUDE.md Kickoff Gate 1.**
> You no longer point Claude at this file by hand; Gate 1 runs it whenever new multi-slice work starts.
> The artifact it produces follows [`slicing_plan_example.md`](slicing_plan_example.md).
> Where a word-cap here differs from CLAUDE.md (interview ≤40w/question, per-turn ≤150w), **CLAUDE.md wins.**

Use this when rough notes / a feature idea need a locked, sliced plan **before any code ships**.

**Inputs (Gate 1 gathers these automatically):** (a) the rough-notes/idea, (b) this template, (c) [`slicing_plan_example.md`](slicing_plan_example.md) as the output format, (d) `CLAUDE.md` + any bound-rule docs the notes cite.

**Claude's flow — in order, no skipping:**

- Read the rough-notes file, project `CLAUDE.md`, and any reference docs the notes cite.
- Map every request to real app files with line numbers. Use the Explore agent for multi-area sweeps.
- Create a `decisions_log_<batch>.md` file in the same folder as the notes **before** the first question.
- Interview the user **one question at a time**. Each chat reply ≤50 words, 10th-grade English, plain language.
- Append every Q + decision verbatim to the log as you go — never from memory at session close.
- Flag any conflict with bound rules (`research_learnings.md`, CLAUDE.md invariants) **before** encoding the user's answer.
- After all requests covered, re-read notes + log to catch missed items. Surface gaps.
- Propose slice order on **three axes**: customer-impact priority · structural-surprise risk · hard dependencies. Show the logic.
- Wait for explicit "lock" sign-off — no slicing plan until then.
- Write the slicing plan in the example format: Roadmap Tracker + per-slice ≤80 words + Locked Defaults + CR→Slice coverage table.
- End with a fenced continuation prompt.
