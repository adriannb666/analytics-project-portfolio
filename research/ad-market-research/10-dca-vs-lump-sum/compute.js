// Study 10: 定投 vs 一次性买入。需要先加载 ../common/browser.js（全局 H）。
// 数据：Yahoo Finance 日线（复权收盘价），现金收益用 13 周美债利率 ^IRX。
(function (G) {
  async function run() {
    const H = G.H;
    const assets = { SPY: "1993-01-29", QQQ: "1999-03-10", "BTC-USD": "2014-09-17" };
    const irx = await H.yahoo("^IRX", "1990-01-01");
    const irxM = {}; // 每月第一个交易日的年化利率 / 12
    for (const x of irx) { const m = x.d.slice(0, 7); if (!(m in irxM)) irxM[m] = x.c / 100 / 12; }
    const out = { assets: {} };
    for (const [sym, from] of Object.entries(assets)) {
      const px = await H.yahoo(sym, from);
      const months = [];
      let last = "";
      for (const p of px) { const m = p.d.slice(0, 7); if (m !== last) { months.push({ m, d: p.d, p: p.ac }); last = m; } }
      const rows = [];
      for (let i = 0; i < months.length; i++) {
        const r = { m: months[i].m };
        for (const hz of [12, 36]) {
          if (i + hz >= months.length) continue;
          const pEnd = months[i + hz].p;
          // 一次性：第 0 个月全部买入
          const ls = pEnd / months[i].p;
          // 定投：12 个月每月投剩余现金的 1/(12-k)，没投的现金按 ^IRX 计息
          let units = 0, cash = 1, minVal = 1, lsMin = 1;
          for (let k = 0; k < 12; k++) {
            if (k > 0) cash *= 1 + (irxM[months[i + k - 1].m] || 0);
            const amt = cash / (12 - k);
            units += amt / months[i + k].p;
            cash -= amt;
          }
          // 持有期内（按月末价）一次性和定投的最低账面价值
          let u2 = 0, c2 = 1;
          for (let k = 0; k <= hz; k++) {
            const p = months[i + k].p;
            if (k > 0 && k <= 12) c2 *= 1 + (irxM[months[i + k - 1].m] || 0);
            if (k < 12) { const a = c2 / (12 - k); u2 += a / p; c2 -= a; }
            minVal = Math.min(minVal, u2 * p + c2);
            lsMin = Math.min(lsMin, p / months[i].p);
          }
          r["ls" + hz] = H.r(ls, 4);
          r["dca" + hz] = H.r(units * pEnd, 4);
          if (hz === 36) { r.lsMin = H.r(lsMin, 4); r.dcaMin = H.r(minVal, 4); }
        }
        rows.push(r);
      }
      out.assets[sym] = { rows, first: px[0].d, last: px[px.length - 1].d };
      if (sym === "BTC-USD") {
        // 在本轮最高点 2025-10-06 买入 vs 从那天起每月定投
        const i0 = px.findIndex((p) => p.d >= "2025-10-06");
        const p0 = px[i0].ac, pl = px[px.length - 1].ac;
        let units = 0, cash = 1, n = 0;
        for (let k = 0; k < 12; k++) {
          const dt = new Date(Date.UTC(2025, 9 + k, 6)).toISOString().slice(0, 10);
          const j = px.findIndex((p) => p.d >= dt);
          if (j < 0) break;
          const amt = 1 / 12;
          units += amt / px[j].ac; cash -= amt; n++;
        }
        out.athCase = { start: px[i0].d, p0: H.r(p0, 2), last: px[px.length - 1].d, pl: H.r(pl, 2), ls: H.r(pl / p0, 4), dca: H.r(units * pl + cash, 4), installments: n, cashLeft: H.r(cash, 4), dcaAvgCost: H.r((1 - cash) / units, 2) };
      }
    }
    return out;
  }
  G.STUDY10 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
