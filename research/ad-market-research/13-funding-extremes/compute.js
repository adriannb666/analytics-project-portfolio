// Study 13: 资金费率极端时反着做有没有用？需要先加载 ../common/browser.js（全局 H）。
// 数据：Deribit 永续合约 BTC-PERPETUAL / ETH-PERPETUAL 的资金费率历史（公开接口，每小时一条，含 8 小时折算费率 interest_8h 和指数价格）。
// 币安合约接口在美国无法访问（HTTP 451），所以换用 Deribit。每天取 00/08/16 UTC 三个点，和币安的结算时间对齐。
// 「极端」用过去 365 天的滚动分位数定义（只用当时已知的数据，没有未来函数）。
(function (G) {
  const HZ = { "1d": 3, "3d": 9, "7d": 21, "30d": 90 };
  const WIN = 1095; // 365 天 × 3 次

  async function deribit(H, inst, startMs, endMs) {
    const all = [];
    for (let t = startMs; t < endMs; t += 30 * 864e5) {
      const e = Math.min(t + 30 * 864e5, endMs);
      const url = `https://www.deribit.com/api/v2/public/get_funding_rate_history?instrument_name=${inst}&start_timestamp=${t}&end_timestamp=${e}`;
      let j;
      for (let k = 0; k < 4; k++) { try { j = await (await fetch(url)).json(); if (j.result) break; } catch (err) {} await H.sleep(800 * (k + 1)); }
      for (const x of j.result) if (x.timestamp >= t && x.timestamp < e) all.push({ t: x.timestamp, r: x.interest_8h, p: x.index_price });
    }
    const seen = new Set();
    return all.filter((x) => (seen.has(x.t) ? false : seen.add(x.t))).sort((a, b) => a.t - b.t);
  }

  async function one(H, sym) {
    const start = Date.UTC(2019, 8, 10);
    const hourly = await deribit(H, sym, start, Date.now());
    const priceAt = new Map(hourly.map((x) => [x.t, x.p]));
    // 每 8 小时一个观测点（00/08/16 UTC）
    const rows = hourly.filter((x) => new Date(x.t).getUTCHours() % 8 === 0).map((x, i) => ({ t: x.t, i, r: x.r }));
    const opens = rows.map((x) => priceAt.get(x.t));
    const px = new Map(rows.map((x) => [x.t, priceAt.get(x.t)]));
    const out = { sym, n: rows.length, from: H.ymd(rows[0].t), to: H.ymd(rows[rows.length - 1].t) };
    // 每一期：滚动分位、未来收益、未来 21 期累计资金费率
    const obs = [];
    for (let j = WIN; j < rows.length; j++) {
      const cur = rows[j].r;
      let below = 0;
      for (let m = j - WIN; m < j; m++) if (rows[m].r < cur) below++;
      const o = { j, t: rows[j].t, r: cur, pct: below / WIN };
      const i = rows[j].i;
      for (const [name, h] of Object.entries(HZ)) o[name] = i + h < opens.length && rows[i + h].t - rows[i].t === h * 28800e3 ? opens[i + h] / opens[i] - 1 : null;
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
    out.stats = { mean_r: H.r(H.mean(rows.map((x) => x.r)), 6), share_neg: H.r(H.share(rows, (x) => x.r < 0), 3) };
    return out;
  }

  async function run() {
    const H = G.H;
    return { BTC: await one(H, "BTC-PERPETUAL"), ETH: await one(H, "ETH-PERPETUAL") };
  }
  G.STUDY13 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
