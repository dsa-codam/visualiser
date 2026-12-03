/* Generated from problems/lc-2055-plates-between-candles/prefix-count-nearest-candle/canvas.js */
VIZ.canvas.register("lc-2055-plates-between-candles/prefix-count-nearest-candle", /* LC 2055 · prefix count + nearest candle.
   Reads step.state = { s (chars), pre, left_candle, right_candle, fwd (cells 0..fwd−1 written by the left-to-right walk),
   back (cells back..n−1 written by the right-to-left walk), queries (strings "[a,b]"), answer, i, left, right, phase,
   bands (for s), s_roles, pre_roles, lc_roles, rc_roles }. Draws only with VIZ.ArrayRow — no colours or sizes here. */
({
  build(ctx) {
    const a = ctx.example.args;
    const n = a.s.length;
    ctx.canvas.innerHTML = "";
    const host = (title) => {
      ctx.canvas.insertAdjacentHTML("beforeend", `<h3>${title}</h3>`);
      const d = VIZ.el("div");
      ctx.canvas.append(d);
      return d;
    };
    const zeros = Array(n).fill(0);
    ctx.rowS = new VIZ.ArrayRow(host("s <small>(* plate, | candle)</small>"), a.s.split(""), { roles: ["back", "front"] });
    ctx.rowPre = new VIZ.ArrayRow(host("pre <small>(plates inside s[0..i])</small>"), zeros, { roles: [], bands: false });
    ctx.rowL = new VIZ.ArrayRow(host("left_candle <small>(i if s[i] is a candle, else the nearest candle to the left)</small>"), zeros, { roles: [], bands: false });
    ctx.rowR = new VIZ.ArrayRow(host("right_candle <small>(i if s[i] is a candle, else the nearest candle to the right)</small>"), zeros, { roles: [], bands: false });
    ctx.qhost = host("queries → answer");
  },

  render(step, ctx) {
    const s = step.state;
    const n = s.s.length;
    const merge = (base, extra) => { for (const [p, r] of Object.entries(extra || {})) base[p] = base[p] ? base[p] + " " + r : r; return base; };

    const pointers = s.i !== null && s.i !== undefined
      ? [{ role: "front", label: "i", at: s.i }]
      : [{ role: "back", label: "left", at: s.left }, { role: "front", label: "right", at: s.right }];
    ctx.rowS.update({ arr: s.s, cls: merge({}, s.s_roles), bands: s.bands, pointers });

    const fwdCls = () => { const c = {}; for (let p = s.fwd; p < n; p++) c[p] = "zero"; return c; };
    const backCls = () => { const c = {}; for (let p = 0; p < s.back; p++) c[p] = "zero"; return c; };
    ctx.rowPre.update({ arr: s.pre, cls: merge(fwdCls(), s.pre_roles), pointers: [] });
    ctx.rowL.update({ arr: s.left_candle, cls: merge(fwdCls(), s.lc_roles), pointers: [] });
    ctx.rowR.update({ arr: s.right_candle, cls: merge(backCls(), s.rc_roles), pointers: [] });

    // queries and their answers as one row of "[a,b] → 2" cells
    const cells = s.queries.map((q, k) => (k < s.answer.length ? `${q} → ${s.answer[k]}` : q));
    if (!ctx.rowQ) ctx.rowQ = new VIZ.ArrayRow(ctx.qhost, cells, { roles: [], bands: false });
    const clsQ = {};
    cells.forEach((c, k) => { clsQ[k] = k < s.answer.length ? "best" : "zero"; });
    if (s.phase === "query" && s.answer.length) clsQ[s.answer.length - 1] += " current";
    ctx.rowQ.update({ arr: cells, cls: clsQ, pointers: [] });
  },
}));
