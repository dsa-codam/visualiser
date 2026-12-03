# 034 — A row reserves only the lanes it uses

Status: accepted · 2026-12-03

## Context
On pages with several arrays (LC 2055 with five rows, also 1480, 2389, 3152 and others), the title of an array looked closer to the array above it than to its own array. Every ArrayRow kept an empty lane above its indices for band labels and the swap arc, even when the row never shows them. The title of the next array came right after the pointer lane of the previous one, with no space.

## Options we discussed
- **A** — CSS only: more space above every array title except the first
- **B** — the same CSS, and a new ArrayRow option `bands: false`: a row that never shows bands or a swap arc reserves no lane for them

## Decision
B. Rows reserve space only for what they use, as they already do for the measure lane (`measure: true`) and for pointer rows (`roles`). `bands` stays true by default, so single-row pages do not change. Every row that never shows bands gets `bands: false`. Passing bands or an arc to such a row prints a console.error and draws nothing, like an invalid measure.

## Why
- The title sits close to its own array, and there is a clear gap between arrays.
- One rule for every lane: new row types (matrix, tree, map) follow it without fixing spacing on other pages.
- A mistake (bands on a row without the lane) shows in the console instead of a label drawn over the indices.

## Trade-offs
- Each multi-row canvas.js must say which rows have no bands; a new page that forgets it only gets the old, looser spacing.
- The extra space above titles changes every multi-row page at once.

Depends on: 009, 012 · Affects: —
Revisit when: a row needs a band only on some examples, so `bands: false` would be wrong for the other examples.
