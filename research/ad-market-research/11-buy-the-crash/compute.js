// Study 11: 暴跌后抄底。需要先加载 ../common/browser.js（全局 H）。
// STUDY11_BTC 在 data-api.binance.vision 页面运行；STUDY11_SPX 在 query1.finance.yahoo.com 页面运行。
(function (G) {
  // 通用：给定收盘价序列 c[]，算事件后 k 天收益，以及全部日子的基准
  function fwdStats(H, c, events, horizons, seed) {
    const res = {};
    for (const k of horizons) {
      const pool = [];
      for (let i = 0; i + k < c.length; i++) pool.push(c[i + k] / c[i] - 1);
      const ev = events.filter((i) => i + k < c.length).map((i) => c[i + k] / c[i] - 1);
      if (!ev.length) continue;
      const m = H.mean(ev);
      res[k] = {
        n: ev.length, mean: H.r(m), median: H.r(H.median(ev)), win: H.r(H.share(ev, (x) => x > 0), 3),
        base_mean: H.r(H.mean(pool)), base_median: H.r(H.median(pool)), base_win: H.r(H.share(pool, (x) => x > 0), 3),
        p_upper: H.r(1 - H.bootLower(pool, ev.length, m, 20000, seed + k), 4),
      };
    }
    return res;
  }

  // 单日暴跌事件（去重：同一事件后 gap 天内的不再计）
  function dropEvents(c, thr, gap) {
    const ev = [];
    let lastI = -1e9;
    for (let i = 1; i < c.length; i++) {
      if (c[i] / c[i - 1] - 1 <= thr && i - lastI > gap) { ev.push(i); lastI = i; }
    }
    return ev;
  }

  // 从历史最高点回撤首次跌破某个比例（每段回撤只算一次，创新高后重置）
  function ddCrossings(c, thr) {
    const ev = [];
    let ath = c[0], armed = true;
    for (let i = 1; i < c.length; i++) {
      if (c[i] > ath) { ath = c[i]; armed = true; }
      if (armed && c[i] / ath - 1 <= thr) { ev.push({ i, ath }); armed = false; }
    }
    return ev;
  }

  function eventRows(H, dates, c, ev, horizons, extra) {
    return ev.map((i) => {
      const o = { d: dates[i], c: H.r(c[i], 2), r1: H.r(c[i] / c[i - 1] - 1) };
      for (const k of horizons) o["f" + k] = i + k < c.length ? H.r(c[i + k] / c[i] - 1) : null;
      // 之后 extra 天内的最低点（相对事件当天收盘）
      let mn = c[i];
      for (let j = i + 1; j <= Math.min(c.length - 1, i + extra); j++) mn = Math.min(mn, c[j]);
      o.further = H.r(mn / c[i] - 1);
      return o;
    });
  }

  async function runBTC() {
    const H = G.H;
    const k = await H.binance("BTCUSDT", "1d", Date.UTC(2017, 7, 17), Date.now());
    const c = k.map((x) => x.c), dates = k.map((x) => H.ymd(x.t));
    const hz = [7, 30, 90, 180, 365];
    const ev10 = dropEvents(c, -0.10, 5);
    const ev7 = dropEvents(c, -0.07, 5);
    const out = {
      last: dates[dates.length - 1], lastClose: c[c.length - 1],
      drop10: { stats: fwdStats(H, c, ev10, hz, 11), events: eventRows(H, dates, c, ev10, hz, 90) },
      drop7: { stats: fwdStats(H, c, ev7, hz, 12), n: ev7.length },
      dd: {},
    };
    let ath = 0, athD = "";
    for (let i = 0; i < c.length; i++) if (c[i] > ath) { ath = c[i]; athD = dates[i]; }
    out.ath = { d: athD, c: ath, ddNow: H.r(c[c.length - 1] / ath - 1) };
    for (const thr of [-0.3, -0.5, -0.6, -0.67, -0.75]) {
      const ev = ddCrossings(c, thr);
      out.dd[thr] = ev.map(({ i, ath }) => {
        const o = { d: dates[i], c: H.r(c[i], 2), ath: H.r(ath, 2) };
        for (const k of [90, 180, 365]) o["f" + k] = i + k < c.length ? H.r(c[i + k] / c[i] - 1) : null;
        let mn = c[i];
        for (let j = i + 1; j < c.length && j <= i + 730 && c[j] < ath; j++) mn = Math.min(mn, c[j]);
        o.further = H.r(mn / c[i] - 1);
        return o;
      });
    }
    return out;
  }

  async function runSPX() {
    const H = G.H;
    const px = await H.yahoo("^GSPC", "1950-01-01");
    const c = px.map((x) => x.c), dates = px.map((x) => x.d);
    const hz = [5, 21, 63, 126, 252];
    const ev4 = dropEvents(c, -0.04, 5);
    const out = { last: dates[dates.length - 1], drop4: { stats: fwdStats(H, c, ev4, hz, 21), events: eventRows(H, dates, c, ev4, hz, 63) }, dd: {} };
    for (const thr of [-0.1, -0.2, -0.3, -0.4]) {
      const ev = ddCrossings(c, thr);
      const idx = ev.map((e) => e.i);
      out.dd[thr] = {
        stats: fwdStats(H, c, idx, hz, 30 + Math.round(-thr * 100)),
        events: ev.map(({ i, ath }) => {
          const o = { d: dates[i] };
          for (const k of [63, 252]) o["f" + k] = i + k < c.length ? H.r(c[i + k] / c[i] - 1) : null;
          let mn = c[i], j = i + 1;
          for (; j < c.length && c[j] < ath; j++) mn = Math.min(mn, c[j]);
          o.further = H.r(mn / c[i] - 1);
          o.recoverDays = j < c.length ? j - i : null; // 交易日数，回到前高
          return o;
        }),
      };
    }
    let ath = 0;
    for (const x of c) ath = Math.max(ath, x);
    out.ddNow = H.r(c[c.length - 1] / ath - 1);
    return out;
  }
  G.STUDY11_BTC = runBTC;
  G.STUDY11_SPX = runSPX;
})(typeof globalThis !== "undefined" ? globalThis : this);
