---
name: leetcode-pattern-visualizer
description: Add or change step-by-step visualisations of LeetCode solutions in this repo. Use when the user asks to add a page for a LeetCode problem (often pasting the statement with its number), to visualise, animate or "show how" a LeetCode problem or pattern works, to add an approach to a problem, to add a design element, or to record an architecture decision for the visualiser.
---

# LeetCode Pattern Visualiser

## Purpose
Each page shows how one LeetCode problem is solved, step by step, so that a beginner (0–1 year of experience) can answer:
1. Which pattern is used here, and which clues in the problem point to it?
2. What does each moving part (pointer, window, stack, map, table cell) do at each step?
3. Why is the answer correct, and why is it faster than brute force?

Audience: Codam DSA Club members preparing for entry-level interviews in the Netherlands.

## Language
- Everything written into the repo (code, comments, captions, JSON text, ADRs, README, ai-panic) is about B1 level: conversational but professional, short sentences.
- Never use: delve, imagine, superpower, game-changer, it's worth noting, certainly, fascinatingly, in conclusion, or similar filler.

## Reference files — read when needed
| File | What it is | Read when |
|---|---|---|
| schemas.md | Exact format of problem.json, approach.json, tests.json, steps, site.json | Before writing any JSON file or `T.step` call |
| design-system.md | Colour roles, shapes, pointer names, motion rules | Before writing canvas.js or naming pointers |
| components.md | The blocks a page is made of and which blocks each pattern uses | Before writing canvas.js; in workflow C |
| notion-guides.md | Public Notion guide link for each pattern, and patterns with no guide yet | Workflow A, steps 2 and 7 |
| index-spec.md | How the home page groups and links pages | Only when changing the home page |
| ../../../adr/ | Why things are built this way | Before changing how the project works. Do not contradict an accepted ADR without a new ADR |

## Repo map
```
core/            shared engine and design book (tokens.css, viz.css, viz.js, index.*, gallery.html)
problems/<lc-N-slug>/              one folder per problem
    problem.json brute.py gen.py tests.json
    <approach-id>/                 one folder per approach
        approach.json solution.py solution.cpp [solution.c] canvas.js
build.py         tests everything, then writes docs/
docs/            GENERATED — never edit by hand; published by GitHub Pages
adr/             architecture decision records
ai-panic/        unlikely worries, for fun (see below)
site.json        site-wide links
tools/issues.py  prints open issues and sub-issues as a tree (needs gh)
```

## Hard rules
1. Never guess a problem statement, constraint, example or expected output. If you are not sure, ask the user to paste the statement.
2. Never write animation steps by hand. Steps come only from running solution.py through build.py.
3. Never edit docs/. Change sources, run `python3 build.py`.
4. A page is finished only when `python3 build.py` ends with "✓ build ok".
5. Never add a colour, shape or block that is not in core/ and gallery.html. Propose it first (workflow C).
6. No external libraries, CDNs or build tools. Plain static files, relative links only. Only exception: the analytics script from ADR 024.
7. One page per problem. Each approach is a tab on that page (ADR 006).
8. canvas.js draws only with VIZ helpers and CSS classes from core. No colour values, no sizes.
9. Git: never commit, push, open or merge a pull request, or change repository settings unless the user asks for that action in this conversation. Stage files by name only, never git add -A or git add . Before every commit, show the list of staged files. When asked to publish: run `python3 build.py`, show `git status`, commit sources and docs/ together, then push. CI (.github/workflows/check.yml) must stay green (ADR 019).
10. Issues: commits that only add or change a problem or an approach (workflows A and B) are not tracked as issues: skip this rule for them and do not ask. For every other commit, link it to an issue. Run `python3 tools/issues.py` to see the open issues and their sub-issues as a tree. Pick the issue(s) the commit most likely belongs to and ask the user: "This commit looks like #N (title). Closes #N, Refs #N, or another issue?" If nothing fits, say so and ask whether to commit without an issue. A commit without an issue is fine; this rule never blocks a commit or a push. Never decide on Closes yourself. Put "Closes #N" or "Refs #N" on its own line in the commit body, not in the title. Read only: never create, edit, comment on or close issues. If the script fails (no gh), ask the user for the issue number.

## Workflow A — add a problem
0. **Check it is not here yet.** Run `python3 build.py --check <id>` (e.g. `--check 283`). If it prints "not found", go on. If the problem is there, stop: show the user its approaches and ask what to do — add a new approach (workflow B), change an existing one, or nothing (ADR 026).
1. **Use the statement the user gave.** If constraints or examples are missing from it, ask for them; do not fill them in from memory. Folder name: `<short>-<id>-<slug>` with the slug from the problem URL, e.g. `lc-283-move-zeroes`; for a source without numbers, `<short>-<slug>` (e.g. `nc-...`). Fill "source" in problem.json (ADR 016).
2. **Pattern ID (in chat).** If the user named the pattern or data structure, use it. Otherwise, if more than one reasonable approach exists, list them and ask which to build first; do not pick one yourself. Then share: pattern, data structure(s), 2–3 signals in the statement, brute force and its complexity, pattern complexity. Check notion-guides.md now: if the pattern has no guide, stop and ask (see "No guide yet" there).
3. **C or not.** C only if the solution needs nothing beyond plain arrays, fixed-size counters (e.g. int count[128]) and loops. Otherwise no solution.c and a one-sentence "noC" reason in approach.json. Say the decision in chat.
4. **Write problem.json** (schemas.md): summary (ADR 035: the task in our own words, written from scratch, never a paraphrase of the statement; show it to the user in chat first), constraints table (each row: constraint → what it means → what it changes; taken only from the statement), nMax, signature, brute-force summary and ops unit, examples.
   - Examples: the LeetCode examples with their "expected" from the statement, plus your own that trigger the interesting behaviour (the window shrinks, the stack pops, binary search goes both ways).
   - "main" examples: ≤ 10 elements. There is no step-count range (ADR 030). "edge" examples: shorter is fine. Hard limit: 20 elements.
   - Edge cases come from the constraints: smallest n, all equal, none matching, extreme values.
5. **Write brute.py** — the oracle: simplest correct solution, a function `brute(<params>)` that returns the answer (for in-place problems, the final array). Mark the operation counter line `T.op()  # @trace`. It is also shown to readers, so comment it.
6. **Write gen.py** — `gen(rng)` returns random args inside the constraints, small (n ≤ 12) and with many repeats so edge cases appear.
7. **Pattern guide.** If site.json `patternGuides` has no entry for the approach's pattern label, take the link from notion-guides.md and add it.
8. **Write tests.json** — extra cases worth keeping that are not shown on the page (extreme values, n = 1).
9. **Write the approach folder** (workflow B, steps 2–5).
10. **Run `python3 build.py`.** Fix whatever it reports. "Input is long" warning: check if a shorter input shows the same idea. LeetCode examples are never shortened and never get this warning (ADR 030).
11. **Show the user:** the Pattern ID block, the page path (docs/<folder>.html), and 1–2 sentences on what to watch in the animation. Ask them to review the captions — tests cannot check if a caption is clear.
12. **Remind the user** to submit each language on the LeetCode account and then say which ones were accepted (workflow E).

## Workflow B — add an approach
0. Run `python3 build.py --check <id>` to see the approaches the problem has. If one already uses the same pattern, tell the user before you start: the new one must show a different idea, and its "name" must be different (build.py stops on two equal names).
1. Folder name = approach id = URL anchor: short, lowercase, pattern + data structure, e.g. `sliding-window-hash-map`.
2. **solution.py** — the exact LeetCode signature, with:
   - `# @a:<name>` at the end of every line a step points at (same names in every language)
   - `# @trace` on single lines that only record steps; `# @trace-begin` / `# @trace-end` around blocks
   - `# @hide` on imports
   - `T.step(anchor, phase, caption, state=..., roles=..., vars=...)` at each meaningful moment; `T.op()` once per run of every loop body, outer and inner, including loops in helper functions; not in loops of fixed size that do not grow with n (for the "On this input" counter, unit "iterations", ADR 032)
   - Removing every @trace line must leave a clean, submittable solution. build.py tests both versions.
   - Write it so it could be ported to JavaScript line by line later (ADR 005): no clever Python-only tricks in the logic.
3. **solution.cpp** (always) and **solution.c** (only if allowed): same logic, same anchor names (`// @a:<name>`), `// @hide` on includes and `using namespace std;`. Use long long where overflow is possible, `mid = lo + (hi - lo) / 2`.
4. **approach.json** — name, pattern, ds, complexity, pattern card (signals, pattern, core idea), invariant, phase labels, legend (only roles used on this page; not shown for now but always written, ADR 023), whenToUse, accepted: [].
5. **canvas.js** — an object `({ build(ctx) {...}, render(step, ctx, flash) {...} })`. Pick the canvas from components.md. Map the semantic state from solution.py to VIZ helpers. If two approaches need the same new canvas, move it into core as a helper (with approval).
6. If the approach brings a new pattern label, add its guide link (workflow A, step 7).
7. Run build.py and review as in workflow A.

## Workflow C — a new design element
When a problem needs something core does not have (a tree, a graph, a new role colour):
1. Stop before writing the page.
2. Describe 1–3 options in words (and a quick sketch if useful), using existing tokens where possible.
3. Wait for the user's choice.
4. Add it to core/ (tokens.css for values, viz.css/viz.js for the component), to gallery.html, and to design-system.md / components.md.
5. If it changes a rule, write an ADR (workflow D).
6. Only then build the page.

## Workflow D — architecture decisions (ADR)
Whenever the user and you decide something about how the project works (not a single page's content), draft `adr/NNN-short-title.md` from adr/000-template.md and show it for approval. Rules:
- Only options that were really discussed. Only risks that can really happen in this project.
- Every ADR has "Depends on", "Affects" and a concrete "Revisit when" trigger.
- To change a decision, write a new ADR that supersedes the old one; set the old one's status to "superseded by NNN".

## Workflow E — LeetCode acceptance
When the user says a language was accepted on LeetCode, add it to "accepted" in approach.json (`python`, `cpp`, `c`) and rebuild. The ✓ appears on that language's tab.

## ai-panic/
When you notice yourself worrying about something unlikely ("what if LeetCode renames every slug"), write it as a short, light-hearted file in ai-panic/ instead of adding complexity. One file per worry: what could go wrong, how likely, what we would do. ADRs never cite ai-panic as a reason. The user will check one day which ones came true.

## Same steps in every language
All implementations (solution.py, solution.cpp, solution.c) follow the same sequence of steps as the animation. Every step maps to the same anchored lines in each language, so the highlighted lines always match what the reader sees.

- Strings are treated as arrays of characters, as in C.
- One approach = one data structure, the same in every language and the same as the animation. A count array is an array in Python, C++ and C. A hash map is dict / defaultdict in Python and std::unordered_map in C++ (not std::map, which is a tree), and no C version. If a problem can be solved with both, they are two approaches (two tabs).
- The rule applies to the clean solution. Lines marked @trace may use anything (copies of the state, slices in captions).
- Allowed: index access and simple variables (counters, indices, running min/max); idiomatic syntax that does not hide a step (for/range, len(), min(), max(), tuple swap).
- Not allowed: anything that hides a step of the pattern or changes complexity: slicing, .count(), sum() over a window, sorted() inside a loop, substr / strncmp / std::count inside a loop.

## Pointer names
Pointer names and their role colours are defined in design-system.md (ADR 011, ADR 021). Code variable names must match the labels on the canvas.

## Labels
Applies to everything that names a value: labels on or under the array, and the variables panel.
- Every value shown in the visual is a named variable in the code, with the exact same name. Do not use a synonym (sum vs total, max vs best, etc.).
- If the code computes it inline, introduce a variable for it (e.g. `length = right - left + 1` before `longest = max(longest, length)`).
- Names explain themselves. Short names are fine, but clarity wins over length (`longest`, `largest`, not `best` for both).
- Multi-word names use snake_case in all three languages (Python, C++, C), so the name is identical everywhere.
- The shown value equals the code's value at that step. A variable declared inside the loop (C/C++ scope) shows "—" on steps where it does not exist yet or any more; reset it in the Python trace to match.
- Pointer labels follow the same rule (names in design-system.md).

## Captions
- Each caption says what happened and why, in 1–2 sentences, using the code's variable names.
- Name the decision, not only the action: "nums[mid] = 7 > target, so the target can only be in the left half", not "move hi".
- Group code lines into steps by meaning (ADR 029). One step may highlight several lines: put the same `@a:<name>` on each of them, in every language. Example for a variable-size window: "add s[right]" = the `for` line + the update of the counter + the lines that recompute the check; "drop s[left]" = the `while` line + its body; "update best" = the best line.
- A `for` / `while` line gets a step of its own only when the line itself decides something (`while lo <= hi` in binary search). Otherwise it belongs to the group that starts the round. Never show a step where a pointer is outside the range it marks.
- The caption of the step after which a `while` stops says so ("Now ≤ k, so the while loop stops"). The caption of the step before a `while` runs says that it will run and why.
- Pages built before ADR 029 keep their one-line steps. Apply the grouping to new pages and to pages we change.
- The last step states the result and one sentence on why it is correct.
- The invariant is the rule the pattern keeps true; put it in approach.json (or per step if it changes).

## Before you say it is done
- [ ] `python3 build.py` ends with "✓ build ok"
- [ ] User asked to review captions and to submit to LeetCode
- [ ] ADR drafted if a project-level decision was made
