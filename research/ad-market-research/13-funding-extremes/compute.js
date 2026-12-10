// Study 13: 资金费率极端时反着做有没有用？需要先加载 ../common/browser.js（全局 H）。在 fapi.binance.com 页面运行。
// 数据：币安 U 本位永续 BTCUSDT / ETHUSDT 的资金费率（每 8 小时一次）和 8 小时 K 线。
// 「极端」用过去 365 天的滚动分位数定义（只用当时已知的数据，没有未来函数）。
(function (G) {
  const HZ = { "1d": 3, "3d": 9, "7d": 21, "30d": 90 };
  const WIN = 1095; // 365 天 × 3 次

  async function one(H, sym) {
    const start = Date.UTC(2019, 8, 10);
    const f = await H.funding(sym, start, Date.now());
    const k = await H.binance(sym, "8h", start, Date.now(), "https://fapi.binance.com/fapi/v1/klines");
    const px = new Map(k.map((x) => [x.t, x.o]));
    const ts = k.map((x) => x.t);
    const tIndex = new Map(ts.map((t, i) => [t, i]));
    const opens = k.map((x) => x.o);
    // 资金费率时间对齐到 8 小时整点
    const rows = [];
    for (const x of f) {
      const t = Math.round(x.t / 28800e3) * 28800e3;
      const i = tIndex.get(t);
      if (i == null) continue;
      rows.push({ t, i, r: x.r });
    }
    const out = { sym, n: rows.length, from: H.ymd(rows[0].t), to: H.ymd(rows[rows.length - 1].t) };
    // 每一期：滚动分位、未来收益、未来 21 期累计资金费率
    const obs = [];
    for (let j = WIN; j < rows.length; j++) {
      const cur = rows[j].r;
      let below = 0;
      for (let m = j - WIN; m < j; m++) if (rows[m].r < cur) below++;
      const o = { j, t: rows[j].t, r: cur, pct: below / WIN };
      const i = rows[j].i;
      for (const [name, h] of Object.entries(HZ)) o[name] = i + h < opens.length ? opens[i + h] / opens[i] - 1 : null;
      let carry = 0;
      for (let m = j + 1; m <= j + 21 && m < rows.length; m++) carry += rows[m].r;
      o.carry7d = carry;
      obs.push(o);
    }
    const pool = (h) => obs.filter((o) => o[h] != null).map((o) => o[h]);
    function bucket(name, filt) {
      // 去重：每次触发后 3 天（9 期）内不再计
      const ev = [];
      let last = -1e9;
      for (const o of obs) if (filt(o) && o.j - last > 9) { ev.push(o); last = o.j; }
      const res = { n: ev.length, dates: ev.map((o) => H.ymd(o.t)) };
      for (const h of Object.keys(HZ)) {
        const v = ev.filter((o) => o[h] != null).map((o) => o[h]);
        if (!v.length) continue;
        const m = H.mean(v), P = pool(h);
        const pl = H.bootLower(P, v.length, m, 20000, 13);
        res[h] = { n: v.length, mean: H.r(m), median: H.r(H.median(v)), win: H.r(H.share(v, (x) => x > 0), 3), p_lower: H.r(pl, 4), p_upper: H.r(1 - pl, 4) };
      }
      res.carry7d_mean = H.r(H.mean(ev.map((o) => o.carry7d)), 5);
      res.r_mean = H.r(H.mean(ev.map((o) => o.r)), 6);
      return res;
    }
    out.base = {};
    for (const h of Object.keys(HZ)) { const P = pool(h); out.base[h] = { mean: H.r(H.mean(P)), median: H.r(H.median(P)), win: H.r(H.share(P, (x) => x > 0), 3) }; }
    out.top5 = bucket("top5", (o) => o.pct >= 0.95);
    out.bot5 = bucket("bot5", (o) => o.pct <= 0.05);
    out.neg = bucket("neg", (o) => o.r < 0);
    out.hot = bucket("hot", (o) => o.r >= 0.0005); // 0.05% / 8h，年化约 55%
    // 十分位（不去重，用全部观测）：7 天收益均值
    out.deciles = [];
    for (let d = 0; d < 10; d++) {
      const v = obs.filter((o) => o.pct >= d / 10 && (d === 9 ? o.pct <= 1 : o.pct < (d + 1) / 10) && o["7d"] != null).map((o) => o["7d"]);
      out.deciles.push({ d, n: v.length, mean7d: H.r(H.mean(v)), win7d: H.r(H.share(v, (x) => x > 0), 3) });
    }
    // 画图用：按周汇总的资金费率（年化）和价格
    const weekly = [];
    let wk = null;
    for (const x of rows) {
      const w = Math.floor((x.t - Date.UTC(2019, 8, 9)) / (7 * 864e5));
      if (!wk || wk.w !== w) { if (wk) weekly.push(wk); wk = { w, d: H.ymd(x.t), s: 0, n: 0, p: px.get(x.t) }; }
      wk.s += x.r; wk.n++;
    }
    weekly.push(wk);
    out.weekly = weekly.map((x) => [x.d, H.r((x.s / x.n) * 3 * 365, 4), H.r(x.p, 2)]);
    out.stats = { mean_r: H.r(H.mean(rows.map((x) => x.r)), 6), share_neg: H.r(H.share(rows, (x) => x.r < 0), 3), share_default: H.r(H.share(rows, (x) => Math.abs(x.r - 0.0001) < 1e-7), 3) };
    return out;
  }

  async function run() {
    const H = G.H;
    return { BTC: await one(H, "BTCUSDT"), ETH: await one(H, "ETHUSDT") };
  }
  G.STUDY13 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
