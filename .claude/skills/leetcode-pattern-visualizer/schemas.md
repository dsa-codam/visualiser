# Schemas — every file build.py reads

schemaVersion: 1. All files are plain JSON (no comments, no trailing commas). The `//` comments in the examples below only explain the fields; never write them into a .json file. (Comments in solution and brute-force code are fine.) Python 3.8+ and no packages, so no YAML/TOML.

## problems/<lc-N-slug>/problem.json
```json
{
  "schemaVersion": 1,
  "title": "Move Zeroes",
  "source": { "site": "LeetCode", "id": "283", "url": "https://leetcode.com/problems/move-zeroes/" },
      // site: shown as "Open on <site>"; id: optional (shown as "LC 283"); short: optional prefix,
      // defaults LeetCode → LC, NeetCode → NC
  "difficulty": "Easy",                  // Easy | Medium | Hard
  "summary": "...",                      // optional (ADR 035): what the task asks, in our own words, 2–4 short
                                         // sentences. Only what we need to find; no hints to the solution, no
                                         // obvious consequences of the rules. Never copy or closely paraphrase
                                         // the statement. Missing → the page shows "In progress" + a GitHub link
  "nMax": 10000,                         // largest n from the constraints; highlights the rule-of-thumb row
  "signature": {
    "python": "moveZeroes", "cpp": "moveZeroes", "c": "moveZeroes",
    "params": [{ "name": "nums", "type": "int[]" }],   // int | long | int[] | long[] | int[][] | string | char[]
    "returns": "void",                                  // void | int | long | bool | int[] | bool[] | double (within 10⁻⁵, ADR 027)
    "inPlace": "nums",                                  // required when returns = void
    "judge": "sortedPrefix"                             // optional (ADR 025): returns int k; the answer is
                                                        // sorted(inPlace[:k]), like LeetCode's custom judge
  },
  "constraints": [{ "text": "1 ≤ nums.length ≤ 10⁴", "meaning": "...", "impact": "..." }],
  "bruteForce": { "summary": "..." },                 // opsUnit optional, default "iterations": T.op() is called
                                                      // once per loop-body run, outer and inner loops, in brute.py and solution.py;
                                                      // loops of fixed size (e.g. 26 letters) are not counted (ADR 032)
  "examples": [
    { "id": "lc1", "label": "LC 1: [0,1,0,3,12]", "kind": "main",
      "args": { "nums": [0, 1, 0, 3, 12] }, "expected": [1, 3, 12, 0, 0] }
  ]
}
```
- `examples` are tested AND animated. `expected` only when it comes from the statement.
- `kind`: `main` or `edge`. Size limits: SKILL.md, workflow A step 4.
- int[][] is passed to C the LeetCode way: `int** name, int nameSize, int* nameColSize` (C++: `vector<vector<int>>&`). bool[] is returned in C as `bool*` with `int* returnSize` (C++: `vector<bool>`).
- More param or return types: extend `make_driver()` in build.py first.

## Design problems (classes, ADR 033)
For LeetCode problems where you implement a class (NumArray, MinStack, LRUCache …), the signature has no params/returns:
```json
"signature": {
  "design": true,
  "class": "NumArray",                       // class name in Python, C++ and the C struct
  "cPrefix": "numArray",                     // C functions: numArrayCreate, numArraySumRange, numArrayFree
  "constructor": [{ "name": "nums", "type": "int[]" }],
  "methods": [{ "name": "sumRange", "params": [{ "name": "left", "type": "int" }, { "name": "right", "type": "int" }], "returns": "int" }]
}
```
- Method returns: void | int | long | bool. Param types: the same as for normal problems.
- Example and test args use LeetCode's form: `{ "calls": ["NumArray", "sumRange", …], "args": [[nums], [0, 2], …] }`; `expected` is LeetCode's output with `null` for the constructor and for void methods.
- brute.py defines a class with the same name; gen.py returns `{ "calls": …, "args": … }`.
- solution.py has the class (no `class Solution`). T.step can be called in the constructor and in methods; keep trace-only fields (e.g. `self._answers`) inside @trace blocks.
- solution.c follows LeetCode's C form: `typedef struct {…} NumArray;`, `NumArray* numArrayCreate(…)`, `int numArraySumRange(NumArray* obj, …)`, `void numArrayFree(NumArray* obj)`.

## problems/<…>/brute.py
`def brute(<params in signature order>)` → answer (in-place problems: the final array; judge "sortedPrefix": the sorted first k elements). One `T.op()  # @trace` per run of every loop body, outer and inner (unit "iterations", ADR 032). Loops of fixed size that do not grow with n are not counted. Shown on the page (minus @trace lines).

## problems/<…>/gen.py
`def gen(rng)` → dict of args inside the constraints. `rng` is `random.Random` with a fixed seed, so runs repeat.

## problems/<…>/tests.json (optional)
`[{ "name": "...", "args": {...}, "expected": ... }]` — tested, not animated. `expected` optional (brute force is the answer when missing).

## problems/<…>/<approach-id>/approach.json
```json
{
  "order": 1,                                  // tab order
  "name": "Sliding window + hash map",         // tab label
  "pattern": "Sliding window",      // groups the home page; keep names consistent
  "ds": ["Hash map"],
  "time": "O(n)", "space": "O(n)",
  "whenToUse": "...",                          // compare table
  "noC": "...",                                // required when there is no solution.c
  "card": { "signals": "...", "pattern": "...", "coreIdea": "...", "variant": "..." },   // variant optional (ADR 031): the sub-type of the pattern this
                                                // solution uses ("inclusive prefix sum", "fixed-size window",
                                                // "opposite-direction pointers") and in 1–2 sentences why it fits.
                                                // Fill it when the pattern has more than one form. Free text, no
                                                // fixed list. Old pages get it the next time they are edited.
  "invariant": "...",
  "phases": { "expand": "expand", "update": "best ↑" },   // phase → tag text
  "legend": [{ "swatch": "ptr-back", "text": "left: left edge of the window" }],
  "accepted": ["python", "cpp"]                // languages accepted on LeetCode
}
```

## Source markers
| Marker | Python | C / C++ | Effect |
|---|---|---|---|
| anchor | `# @a:name` | `// @a:name` | a line a step with anchor "name" highlights. Put the same name on several lines to highlight a group (ADR 029); build.py stores a list of line numbers |
| hide | `# @hide` | `// @hide` | runs, never shown (imports, includes) |
| trace line | `# @trace` | — | runs only when tracing, never shown |
| trace block | `# @trace-begin` … `# @trace-end` | — | same, for several lines |
Markers must be the last thing on the line. A display comment goes before the marker: `slow = 0  # next free slot  # @a:init`.

## Step (what T.step records)
```json
{
  "anchor": "expand",                 // must exist in every language
  "phase": "expand",                  // free text; approach.phases maps it to a tag
  "caption": "right = 3: add 1. ...",
  "invariant": "...",                 // optional; overrides approach.invariant
  "state": { ... },                   // semantic state; canvas.js reads it
  "roles": { "3": "current" },        // position → role
  "vars": [{ "label": "left", "value": 0, "role": "back", "flash": false }]
}
```
State is a full snapshot (not a diff), so any step can be shown on its own (Prev, jump, future custom input).

## canvas.js
```js
({
  build(ctx) { /* create helpers once per example: ctx.canvas, ctx.extraPanel(), ctx.example.args */ },
  render(step, ctx, flash) { /* pure: draw this step only from step + ctx */ },
})
```
`ctx` = { canvas, aux, approach, example, problem, extraPanel() }. build.py wraps it as `VIZ.canvas.register("<problem>/<approach>", …)`.

## site.json
```json
{
  "title": "...", "intro": "...",
  "notionPatterns": "https://...",          // general pattern guides page
  "patternGuides": { "Sliding window": "https://..." },  // optional per-pattern links
  "bigO": "https://www.bigocalc.com/",
  "leetcodeProfile": "",                    // empty = hidden
  "repoUrl": "",                            // empty = "Source on GitHub" link hidden
  "goatcounter": "",                        // GoatCounter site code (ADR 024); empty = no analytics script
  "articles": [{ "title": "...", "url": "https://dev.to/...", "tags": ["Sliding window"] }]
}
```
