# Components — page blocks

`VIZ.mount(PAGE)` in core/viz.js builds every block below from data. A page never re-implements them. Only the canvas (block 7) is written per approach, in canvas.js, using the helpers listed here.

## Page order
| # | Block | Shown | Data |
|---|---|---|---|
| 0 | Navigation buttons above the title: Open on <site> ↗, Main page (index.html) | always | problem.source |
| 1 | Header: "LC N · Title", difficulty | always | problem.source |
| 2 | Meta: pattern as a button to its guide (site.json patternGuides[pattern], else notionPatterns); data structures as buttons to site.json dsGuides[name], or outlined chips when there is no guide. Every link here is a .vz-btn. The complexity is not in this row (see Show code) | always (changes with the tab) | approach, site.json |
| 3 | Approach tabs | only with 2+ approaches | approaches |
| 4 | Compare approaches (collapsed table) | only with 2+ approaches | approach.time/space/whenToUse |
| 5 | Constraints — what they tell you (collapsed): table + one rule-of-thumb line for this problem's n only ("Here n ≤ …, so up to O(…) is fast enough"), with a link to complexity.html (the full table) | always | problem.constraints, problem.nMax |
| 6 | Why this pattern? (collapsed): signals, brute force, pattern, core idea, variant (optional), ops counter "on this input", brute-force code (collapsed) | always | approach.card, problem.bruteForce, example.ops |
| 7 | Examples / Edge cases buttons | always | problem.examples (kind main / edge) |
| 8 | Canvas | always | canvas.js |
| 9 | Side panels: Variables (always) + extra panels from canvas.js | always | step.vars |
| 10 | Caption: phase tag, caption, invariant | always | step |
| 11 | Controls, row 1: Start, ‹ (Previous step), ▶ / ⏸ (Play / Pause, the main button: filled with --ink, icon in --panel, so it needs no new colour), › (Next step), End. The three icon buttons have aria-label (Play / Pause switches with the state) and one fixed width, so nothing moves when Play changes to Pause; ▶ and ⏸ carry U+FE0E so they render as text, not colour emoji. Row 2: speed, "Step n / N". Same layout at every width. Keys ← → Space Home End (plain keys only: combinations with Cmd, Ctrl or Alt are ignored); each button carries its key in aria-keyshortcuts. Not shown on the page on purpose. Do not add a keyboard hint back. No title attributes on the control buttons. Start and ‹ are disabled on the first step, › and End on the last | always | — |
| 12 | Code drawer (collapsed "Show code"; the summary line also shows "time · space" in monospace, and that text links to the Big-O calculator, so it is visible while the code is closed): tabs Python3 · C++17 · C, ✓ if accepted, current line(s) highlighted via anchors (one step can highlight a group of lines, ADR 029; the box scrolls to the first one), "Copy" button (copies the open tab's code without line numbers), "No C version: …" note. Line numbers are drawn by CSS (`.ln::before { content: attr(data-n) }`), so selecting and copying never includes them | always | approach.code |

Not on problem pages: no footer (the LeetCode profile link is on the main page only), and no legend for now (ADR 023). approach.json still carries "legend" for every approach, so it can come back without rework.

## Layout (ADR 017)
- From 900px: left column = canvas, code drawer under it; right column = side panels, controls, caption. Controls sit above the caption so the Next button stays in place. The code box scrolls inside itself (max 60% of the screen height) and keeps the highlighted line in view.
- Below 900px: one column — canvas, side panels, controls, caption, code. Every panel takes the full width (ADR 009), so array cells are sized from the full screen width.
- Inside the array row, top to bottom: band labels, swap arc, indices, cells, pointers, best bar.
- Band labels and the best-bar label stay inside the card (ADR 009). A label sits centred over its band (bar label: at the bar's left edge); if it does not fit, ArrayRow moves it left or right just enough. Only a label wider than the card wraps, to the card's width: a band label grows upwards and the row moves down to make room, a bar label grows downwards and the row gets taller. Pages do nothing for this.

## Links to a tab
`lc-2958-....html#sliding-window-hash-map` opens that approach. Switching tabs updates the address, so a copied URL points at the open approach. An unknown anchor opens the first approach.

## Canvas helpers (core/viz.js)
| Helper | Draws | Typical patterns |
|---|---|---|
| `new VIZ.ArrayRow(host, values, {roles, bar, measure, bands})` + `.update({arr, ids, cls, tags, bands, arc, pointers, bar, measure})` | one array with indices, pointers (back/front/mid rows), measure annotation (`measure: true` reserves the lane; `measure: {from, to, origin: "center"\|"start"\|"end", at, role, labels, text}` draws arrows over the range; `text` is a string, or for origin "center" `{left, center, right}` with center exactly under cell `at`; invalid input → console.error, nothing drawn), bands (window/best/gap; a window with `bad: true` is drawn red for a window that breaks the rule; a row built with `bands: false` reserves no lane for band labels or the swap arc, use it for every row that never shows them, ADR 034) with labels that stay inside the card (`wrap: true` with from > to draws a circular band in two pieces, [from, n−1] and [0, to], with dashed open sides), swap arc, best bar; cells keyed by identity so swaps slide | two pointers, sliding window, binary search, prefix sum, Kadane, 1D DP |
| `VIZ.vars(host, vars, flash)` | variables list; flashes values marked flash | every page (automatic) |
| `VIZ.countMap(host, rows, limit, title)` | value → count with slots, over-limit row in red | frequency limits, anagram windows |
| `VIZ.kvMap(host, rows, title)` | key → value table, rows marked hit / new | Two Sum style lookups |
| `VIZ.stack(host, items, title)` | vertical stack, top marked | monotonic stack, parentheses, iterative DFS |
| `VIZ.queue(host, items, title)` | horizontal queue, front → back | BFS |
| `<h3>` inside the canvas | a title above each row when the canvas has several ArrayRows (same style as side-panel titles); every title after the first gets extra space above it, so it sits closer to its own row (ADR 034) | merge, prefix sum |
| `ctx.extraPanel()` | adds one more side panel for the canvas to draw into | anything with a map/stack/queue |

## Not built yet (workflow C before first use)
| Canvas | For |
|---|---|
| Grid | BFS/DFS on a grid, 2D DP |
| LinkedList | fast & slow pointers, reversal |
| Tree | traversals, BST |
| Graph | BFS/DFS on graphs, topological sort |
| NumberLine | intervals |
| RecursionTree | backtracking |
Rule: first agree the look with the user (workflow C). The first time, it may be built inside canvas.js, but only with CSS classes and tokens from core (no colour values, no sizes). The second time a canvas type is needed, move it into core as a helper.

## Pattern → blocks
| Pattern | Canvas | Extra panels | Steps to capture |
|---|---|---|---|
| Two pointers (towards each other) | ArrayRow | — | compare, move left, move right, meet |
| Two pointers (same direction) | ArrayRow + arc | — | check, skip, swap/write, advance |
| Two pointers (two arrays, merge) | two ArrayRows, each under an `<h3>` title | — | compare, copy the larger/smaller, move reader and write, stop |
| Fast & slow (linked list) | LinkedList | — | each move, meeting point, cycle entry |
| Sliding window — variable size (pattern label: "Sliding window") | ArrayRow + window band + bar | countMap or kvMap | expand, conflict, shrink, best updated |
| Sliding window — fixed size (pattern label: "Sliding window") | ArrayRow + window band | — | add right, remove left, compare |
| Sliding window — fixed size, circular array | ArrayRow + window band with `wrap: true` + result ArrayRow | — | add right, remove left, write result |
| Binary search | ArrayRow (out cells) + lo/mid/hi | — | compute mid, compare, discard half, stop |
| Prefix sum | two ArrayRows | — | build prefix, answer query |
| Hash map lookup | ArrayRow | kvMap | check complement, hit/miss, insert |
| Monotonic stack | ArrayRow | stack | push, pop with reason, answer on pop |
| Intervals | NumberLine | — | sort, compare with last, merge or append |
| BFS | Grid or Graph | queue | dequeue, enqueue neighbours, level done |
| DFS / backtracking | RecursionTree | stack | choose, recurse, base case, undo |
| 1D DP | ArrayRow | — | fill cell with the recurrence |
| 2D DP | Grid | — | fill cell, dependency arrows |
