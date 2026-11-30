// Overnight vs intraday returns for SPY and QQQ (Node 18+, uses Yahoo Finance's public chart endpoint).
// overnight_t = (open_t + dividend_t) / close_{t-1} - 1     intraday_t = close_t / open_t - 1
// Usage: node overnight.mjs [END=YYYY-MM-DD] > data/stats.json
const END = process.argv[2] || "2026-11-27";
const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
const sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
const tstat = (a) => mean(a) / (sd(a) / Math.sqrt(a.length));

async function load(sym) {
  const url = `https://query1.finance.yahoo.com/v8/finance/chart/${sym}?period1=725846400&period2=1800000000&interval=1d&events=div`;
  const j = await (await fetch(url, { headers: { "User-Agent": "Mozilla/5.0" } })).json();
  const r = j.chart.result[0], q = r.indicators.quote[0];
  const day = (t) => new Date((t + r.meta.gmtoffset) * 1000).toISOString().slice(0, 10);
  const D = r.timestamp.map(day);
  const div = {};
  Object.values(r.events?.dividends || {}).forEach((d) => { div[day(d.date)] = d.amount; });
  const rows = [];
  for (let i = 1; i < D.length && D[i] <= END; i++) {
    const dv = div[D[i]] || 0;
    rows.push({ d: D[i], on: (q.open[i] + dv) / q.close[i - 1] - 1, id: q.close[i] / q.open[i] - 1, tot: (q.close[i] + dv) / q.close[i - 1] - 1 });
  }
  return rows;
}

function summarize(rows) {
  const g = (k, v = rows) => v.reduce((p, r) => p * (1 + r[k]), 1);
  const yrs = rows.length / 252;
  const era = (a, b) => { const v = rows.filter((r) => r.d >= a && r.d <= b); const n = v.length / 252; return { on: g("on", v) ** (1 / n) - 1, id: g("id", v) ** (1 / n) - 1, hold: g("tot", v) ** (1 / n) - 1 }; };
  const by = {};
  rows.forEach((r) => { const y = r.d.slice(0, 4); by[y] ??= { on: 1, id: 1, tot: 1 }; for (const k of ["on", "id", "tot"]) by[y][k] *= 1 + r[k]; });
  const on = rows.map((r) => r.on), id = rows.map((r) => r.id);
  const cost = [0, 0.25, 0.5, 0.75, 1, 1.5, 2].map((c) => [c, rows.reduce((p, r) => p * (1 + r.on - (2 * c) / 1e4), 1)]);
  return {
    range: [rows[0].d, rows.at(-1).d], days: rows.length,
    growth: { overnight: g("on"), intraday: g("id"), hold: g("tot") },
    daily: { overnight: { mean: mean(on), sd: sd(on), t: tstat(on) }, intraday: { mean: mean(id), sd: sd(id), t: tstat(id) } },
    overnightBeatsIntradayYears: Object.values(by).filter((v) => v.on > v.id).length + "/" + Object.keys(by).length,
    eras: { to2007: era("1990", "2007-12-31"), "2008_2019": era("2008", "2019-12-31"), from2020: era("2020", "2099") },
    byYear: by, costGrowth: cost,
  };
}

const out = {};
for (const s of ["SPY", "QQQ"]) out[s] = summarize(await load(s));
console.log(JSON.stringify(out, null, 1));
