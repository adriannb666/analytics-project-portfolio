// 公共取数和统计工具。浏览器和 Node.js 18+ 都能用（都有内置 fetch）。
// 用法：浏览器里直接执行这段代码；Node 里 `import "../common/browser.js"`。
// 执行后得到全局对象 H。
(function (G) {
  const H = {};
  const DAY = 86400e3;
  H.DAY = DAY;
  H.sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const STEP = { "1m": 60e3, "5m": 300e3, "15m": 900e3, "1h": 3600e3, "4h": 14400e3, "8h": 28800e3, "1d": DAY };

  // 币安现货 K 线（data-api.binance.vision，只读行情镜像）。返回 [{t,o,h,l,c}]，区间 [start, end)。
  H.binance = async function (symbol, interval, startMs, endMs, base = "https://data-api.binance.vision/api/v3/klines") {
    const rows = [];
    let t = startMs;
    while (t < endMs) {
      const url = `${base}?symbol=${symbol}&interval=${interval}&startTime=${t}&limit=1000`;
      let res;
      for (let k = 0; k < 4; k++) {
        res = await fetch(url);
        if (res.ok) break;
        await H.sleep(1000 * (k + 1));
      }
      if (!res.ok) throw new Error(`HTTP ${res.status} ${url}`);
      const b = await res.json();
      if (!b.length) break;
      for (const k of b) if (k[0] < endMs) rows.push({ t: k[0], o: +k[1], h: +k[2], l: +k[3], c: +k[4] });
      t = b[b.length - 1][0] + STEP[interval];
    }
    return rows;
  };

  // 币安 U 本位合约资金费率历史（fapi.binance.com）。返回 [{t, r}]。
  H.funding = async function (symbol, startMs, endMs) {
    const rows = [];
    let t = startMs;
    while (t < endMs) {
      const url = `https://fapi.binance.com/fapi/v1/fundingRate?symbol=${symbol}&startTime=${t}&limit=1000`;
      const res = await fetch(url);
      if (!res.ok) throw new Error(`HTTP ${res.status} ${url}`);
      const b = await res.json();
      if (!b.length) break;
      for (const x of b) if (x.fundingTime < endMs) rows.push({ t: x.fundingTime, r: +x.fundingRate });
      t = b[b.length - 1].fundingTime + 1;
      if (b.length < 1000) break;
    }
    return rows;
  };

  // Yahoo Finance 日线。返回 [{d:'YYYY-MM-DD', t, c, ac}]，ac 为复权收盘价（没有时等于 c）。
  H.yahoo = async function (sym, from = "1950-01-01", to = null) {
    const p1 = Math.floor(Date.parse(from) / 1000);
    const p2 = Math.floor((to ? Date.parse(to) : Date.now()) / 1000);
    const url = `https://query1.finance.yahoo.com/v8/finance/chart/${encodeURIComponent(sym)}?period1=${p1}&period2=${p2}&interval=1d&events=div%7Csplit&includeAdjustedClose=true`;
    const j = await (await fetch(url)).json();
    const r = j.chart.result[0];
    const ts = r.timestamp, q = r.indicators.quote[0];
    const ac = r.indicators.adjclose ? r.indicators.adjclose[0].adjclose : q.close;
    const off = (r.meta.gmtoffset || 0) * 1000;
    const out = [];
    for (let i = 0; i < ts.length; i++) {
      if (q.close[i] == null || ac[i] == null) continue;
      const d = new Date(ts[i] * 1000 + off).toISOString().slice(0, 10);
      if (out.length && out[out.length - 1].d === d) out.pop();
      out.push({ d, t: ts[i] * 1000, c: q.close[i], ac: ac[i] });
    }
    return out;
  };

  // ---- 统计 ----
  H.rng = function (seed) {
    let a = seed >>> 0;
    return function () {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  };
  H.mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
  H.std = (a) => { const m = H.mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
  H.q = (a, p) => { const s = [...a].sort((x, y) => x - y); const i = (s.length - 1) * p, lo = Math.floor(i); return s[lo] + (s[Math.min(lo + 1, s.length - 1)] - s[lo]) * (i - lo); };
  H.median = (a) => H.q(a, 0.5);
  H.share = (a, f) => a.filter(f).length / a.length;
  // 随机对照：从 pool 里随机抽 k 个，抽 n 次，返回「均值 <= obs」的比例（单侧 p）。
  H.bootLower = function (pool, k, obs, n = 20000, seed = 1) {
    const R = H.rng(seed);
    let cnt = 0;
    for (let i = 0; i < n; i++) {
      let s = 0;
      for (let j = 0; j < k; j++) s += pool[Math.floor(R() * pool.length)];
      if (s / k <= obs) cnt++;
    }
    return cnt / n;
  };
  H.r = (x, d = 4) => (x == null || !isFinite(x) ? null : Math.round(x * 10 ** d) / 10 ** d);
  H.ymd = (t) => new Date(t).toISOString().slice(0, 10);
  G.H = H;
})(typeof globalThis !== "undefined" ? globalThis : this);
