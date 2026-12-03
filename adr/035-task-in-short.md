# 035 — "The task in short" on every page

Status: accepted · 2026-12-03

## Context
People at the club often do not understand what a LeetCode problem asks, before they even think about the pattern. Issue #10 proposed a small window with the core idea at the top of each page. The pattern is already explained in "Why this pattern?", so what is missing is the task itself.

## Options we discussed
- **A** — show the pattern idea at the top (what #10 first said)
- **B** — show a short description of the task, in our own words

## Decision
B. problem.json gets an optional "summary": 2–4 short sentences about what we need to find. It is shown as a collapsible panel "The task in short", in the same format as "Constraints" and "Why this pattern?", above them. A page without a summary shows a friendly placeholder that invites readers to write the description and send it as a pull request on GitHub.

## Why
- The task is the first thing a reader needs; the pattern comes after.
- Written from scratch, it does not copy the LeetCode statement (copyright).
- The placeholder lets us ship the panel now and fill in old pages one by one, also with help from others.

## Trade-offs
- Every page needs a hand-written text, and each one has to be reviewed.
- Rules for the text: only what we need to find; no hints to the solution; no obvious consequences of the rules (they make readers look for a trick).

Depends on: 016 · Affects: —
Revisit when: readers say the panel should be open by default, or that it repeats the statement too closely.
