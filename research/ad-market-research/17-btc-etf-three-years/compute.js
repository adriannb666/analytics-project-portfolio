// Study 17: 比特币现货 ETF 上市三年，比特币变了什么？需要先加载 ../common/browser.js（全局 H）。
// STUDY17_BTC 在 data-api.binance.vision 页面运行（币安 BTCUSDT 1 小时和日线）；
// STUDY17_CORR 在 query1.finance.yahoo.com 页面运行（BTC、QQQ、GLD 日线相关性）。
// 上市前：2021-01-11 至 2024-01-10；上市后：2024-01-11 至今（ETF 2024-01-11 开始交易）。
(function (G) {
  const LAUNCH = "2024-01-11", PRE0 = "2021-01-11";

  async function runBTC() {
    const H = G.H;
    const d = await H.binance("BTCUSDT", "1d", Date.UTC(2020, 11, 1), Date.now());
    const h = await H.binance("BTCUSDT", "1h", Date.UTC(2021, 0, 11), Date.now());
    const per = (ds) => (ds < PRE0 ? null : ds < LAUNCH ? "pre" : "post");
    const out = { last: H.ymd(d[d.length - 1].t) };
    // 日线：波动率、周末
    const acc = { pre: { lr: [], wk: [], we: [] }, post: { lr: [], wk: [], we: [] } };
    for (let i = 1; i < d.length; i++) {
      const ds = H.ymd(d[i].t), p = per(ds);
      if (!p) continue;
      const lr = Math.log(d[i].c / d[i - 1].c);
      acc[p].lr.push(lr);
      const wd = new Date(d[i].t).getUTCDay();
      (wd === 0 || wd === 6 ? acc[p].we : acc[p].wk).push(lr);
    }
    for (const p of ["pre", "post"]) {
      const a = acc[p];
      const absWe = a.we.reduce((s, x) => s + Math.abs(x), 0), absAll = a.lr.reduce((s, x) => s + Math.abs(x), 0);
      out[p] = {
        days: a.lr.length, vol: H.r(H.std(a.lr) * Math.sqrt(365)), volWeekday: H.r(H.std(a.wk) * Math.sqrt(365)), volWeekend: H.r(H.std(a.we) * Math.sqrt(365)),
        weekendShareAbs: H.r(absWe / absAll), big5: H.r(H.share(a.lr, (x) => Math.abs(x) > 0.05), 4), big10: H.r(H.share(a.lr, (x) => Math.abs(x) > 0.10), 4),
      };
    }
    // 滚动 30 天年化波动率（画图用，每周取一个点）
    const vol30 = [];
    for (let i = 31; i < d.length; i++) {
      if ((d.length - 1 - i) % 7) continue;
      const lr = [];
      for (let j = i - 29; j <= i; j++) lr.push(Math.log(d[j].c / d[j - 1].c));
      vol30.push([H.ymd(d[i].t), H.r(H.std(lr) * Math.sqrt(365), 4), H.r(d[i].c, 0)]);
    }
    out.vol30 = vol30;
    // 小时线：按 UTC 时段拆分收益和波动来源
    const SESS = (hr) => (hr < 8 ? "asia" : hr < 13 ? "europe" : hr < 21 ? "us" : "late");
    const ses = { pre: {}, post: {} };
    const byHour = { pre: Array.from({ length: 24 }, () => []), post: Array.from({ length: 24 }, () => []) };
    for (let i = 1; i < h.length; i++) {
      const ds = H.ymd(h[i].t), p = per(ds);
      if (!p) continue;
      const hr = new Date(h[i].t).getUTCHours();
      const lr = Math.log(h[i].c / h[i].o);
      const s = (ses[p][SESS(hr)] ||= { sum: 0, sq: 0, n: 0 });
      s.sum += lr; s.sq += lr * lr; s.n++;
      byHour[p][hr].push(lr);
    }
    for (const p of ["pre", "post"]) {
      const tot = Object.values(ses[p]).reduce((s, x) => s + x.sq, 0);
      out[p].sessions = Object.fromEntries(Object.entries(ses[p]).map(([k, v]) => [k, { cumLog: H.r(v.sum), varShare: H.r(v.sq / tot), hours: v.n }]));
      out[p].hourVol = byHour[p].map((a) => H.r(H.std(a) * 100, 4)); // 每小时收益标准差（%）
    }
    return out;
  }

  async function runCorr() {
    const H = G.H;
    const S = {};
    for (const s of ["BTC-USD", "QQQ", "GLD", "IBIT"]) S[s] = await H.yahoo(s, "2020-10-01");
    // 以 QQQ 交易日为准，BTC 用同一天收盘（UTC 日线收盘，与美股收盘不完全同步）
    const m = (arr) => new Map(arr.map((x) => [x.d, x.ac]));
    const B = m(S["BTC-USD"]), Q = m(S.QQQ), Gd = m(S.GLD);
    const days = S.QQQ.map((x) => x.d).filter((d) => B.has(d) && Gd.has(d));
    const r = { btc: [], qqq: [], gld: [], d: [] };
    for (let i = 1; i < days.length; i++) {
      const a = days[i - 1], b = days[i];
      r.btc.push(Math.log(B.get(b) / B.get(a))); r.qqq.push(Math.log(Q.get(b) / Q.get(a))); r.gld.push(Math.log(Gd.get(b) / Gd.get(a))); r.d.push(b);
    }
    const corr = (x, y) => { const mx = H.mean(x), my = H.mean(y); let s = 0, sx = 0, sy = 0; for (let i = 0; i < x.length; i++) { s += (x[i] - mx) * (y[i] - my); sx += (x[i] - mx) ** 2; sy += (y[i] - my) ** 2; } return s / Math.sqrt(sx * sy); };
    const sel = (p) => r.d.map((d, i) => [d, i]).filter(([d]) => (p === "pre" ? d >= PRE0 && d < LAUNCH : d >= LAUNCH)).map(([, i]) => i);
    const out = {};
    for (const p of ["pre", "post"]) {
      const I = sel(p);
      const g = (k) => I.map((i) => r[k][i]);
      out[p] = { n: I.length, btcQqq: H.r(corr(g("btc"), g("qqq")), 3), btcGld: H.r(corr(g("btc"), g("gld")), 3), volRatio: H.r(H.std(g("btc")) / H.std(g("qqq")), 2) };
    }
    const roll = [];
    for (let i = 90; i < r.d.length; i += 5) roll.push([r.d[i], H.r(corr(r.btc.slice(i - 90, i), r.qqq.slice(i - 90, i)), 3), H.r(corr(r.btc.slice(i - 90, i), r.gld.slice(i - 90, i)), 3)]);
    out.roll90 = roll;
    const ib = S.IBIT;
    out.ibit = { first: ib[0].d, firstClose: H.r(ib[0].c, 2), last: ib[ib.length - 1].d, lastClose: H.r(ib[ib.length - 1].c, 2) };
    const btc = S["BTC-USD"];
    const l = btc.find((x) => x.d >= LAUNCH);
    out.btcLaunch = { d: l.d, c: H.r(l.c, 0) };
    out.btcLast = { d: btc[btc.length - 1].d, c: H.r(btc[btc.length - 1].c, 0) };
    let ath = 0, athD = "";
    for (const x of btc) if (x.c > ath) { ath = x.c; athD = x.d; }
    out.btcAth = { d: athD, c: H.r(ath, 0) };
    return out;
  }
  G.STUDY17_BTC = runBTC;
  G.STUDY17_CORR = runCorr;
})(typeof globalThis !== "undefined" ? globalThis : this);
