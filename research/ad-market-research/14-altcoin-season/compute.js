// Study 14: 「山寨季」存在吗？需要先加载 ../common/browser.js（全局 H）。在 data-api.binance.vision 页面运行。
// 山寨季指数（沿用 Blockchaincenter 的定义）：当天所有可用的山寨币里，过去 90 天涨幅跑赢 BTC 的比例。
// ≥75% 算山寨季，≤25% 算比特币季。币池只包含今天还在币安交易的币，存在幸存者偏差（会高估山寨币）。
(function (G) {
  const ALTS = ["ETH", "BNB", "XRP", "ADA", "DOGE", "SOL", "TRX", "LTC", "LINK", "DOT", "AVAX", "XLM", "BCH", "ETC", "ATOM", "UNI", "FIL", "NEAR", "AAVE", "ALGO",
    "VET", "XTZ", "THETA", "HBAR", "ICP", "NEO", "IOTA", "DASH", "ZEC", "QTUM", "ONT", "ZIL", "BAT", "ENJ", "MANA", "SAND", "CHZ", "COMP", "SNX", "CRV",
    "GRT", "RUNE", "EGLD", "KSM", "AXS", "IOST", "ICX", "ZRX", "IOTX", "SUI", "APT", "ARB", "OP", "INJ", "PEPE", "SHIB", "TON", "STX", "IMX", "LDO"];
  const HALVINGS = ["2020-05-11", "2024-04-20"];

  async function run() {
    const H = G.H;
    const start = Date.UTC(2017, 7, 17), end = Date.now();
    const series = {};
    const failed = [];
    const btc = await H.binance("BTCUSDT", "1d", start, end);
    const days = btc.map((x) => H.ymd(x.t));
    const dIdx = new Map(days.map((d, i) => [d, i]));
    series.BTC = btc.map((x) => x.c);
    for (const a of ALTS) {
      try {
        const k = await H.binance(a + "USDT", "1d", start, end);
        if (!k.length) { failed.push(a); continue; }
        const arr = new Array(days.length).fill(null);
        for (const x of k) { const i = dIdx.get(H.ymd(x.t)); if (i != null) arr[i] = x.c; }
        series[a] = arr;
      } catch (e) { failed.push(a); }
    }
    const alts = Object.keys(series).filter((a) => a !== "BTC");
    const B = series.BTC;
    const idx = [];
    for (let i = 90; i < days.length; i++) {
      const rb = B[i] / B[i - 90] - 1;
      let beat = 0, tot = 0, lrSum = 0, lrN = 0;
      for (const a of alts) {
        const s = series[a];
        if (s[i] == null || s[i - 90] == null) continue;
        tot++;
        if (s[i] / s[i - 90] - 1 > rb) beat++;
        if (s[i - 1] != null) { lrSum += Math.log(s[i] / s[i - 1]); lrN++; }
      }
      const rel = lrN ? lrSum / lrN - Math.log(B[i] / B[i - 1]) : 0;
      idx.push({ d: days[i], i, n: tot, v: tot >= 10 ? beat / tot : null, rel, btc: B[i] });
    }
    // 等权山寨篮子相对 BTC 的累计对数收益
    let cum = 0;
    for (const x of idx) { cum += x.n >= 10 ? x.rel : 0; x.cum = cum; }
    // 连续区间（间隔 ≤14 天合并，至少 14 天）
    function episodes(cond) {
      const eps = [];
      let cur = null;
      for (const x of idx) {
        if (x.v == null) continue;
        if (cond(x.v)) {
          if (cur && x.i - cur.endI <= 14) { cur.endI = x.i; cur.end = x.d; cur.max = Math.max(cur.max, x.v); cur.min = Math.min(cur.min, x.v); }
          else { if (cur) eps.push(cur); cur = { start: x.d, startI: x.i, end: x.d, endI: x.i, max: x.v, min: x.v }; }
        }
      }
      if (cur) eps.push(cur);
      return eps.filter((e) => e.endI - e.startI + 1 >= 14).map((e) => {
        let ath = 0;
        for (let i = 0; i <= e.startI; i++) ath = Math.max(ath, B[i]);
        const lastHalving = HALVINGS.filter((h) => h <= e.start).pop();
        const a = idx.find((x) => x.i === e.startI), b = idx.find((x) => x.i === e.endI);
        return {
          start: e.start, end: e.end, days: e.endI - e.startI + 1, peak: H.r(e.max, 3), trough: H.r(e.min, 3),
          btcChange: H.r(B[e.endI] / B[e.startI] - 1, 3), basketVsBtc: H.r(Math.exp(b.cum - a.cum) - 1, 3),
          btcDdAtStart: H.r(B[e.startI] / ath - 1, 3),
          daysAfterHalving: lastHalving ? Math.round((Date.parse(e.start) - Date.parse(lastHalving)) / 864e5) : null,
        };
      });
    }
    const valid = idx.filter((x) => x.v != null);
    // ETH/BTC
    const eth = series.ETH;
    return {
      from: days[0], to: days[days.length - 1], alts: alts.length, failed,
      shareAlt: H.r(H.share(valid, (x) => x.v >= 0.75), 3), shareBtc: H.r(H.share(valid, (x) => x.v <= 0.25), 3),
      alt: episodes((v) => v >= 0.75), btcSeason: episodes((v) => v <= 0.25),
      now: { d: valid[valid.length - 1].d, v: H.r(valid[valid.length - 1].v, 3), n: valid[valid.length - 1].n },
      weekly: valid.filter((_, k) => k % 7 === 0 || k === valid.length - 1).map((x) => [x.d, H.r(x.v, 3), x.n, H.r(Math.exp(x.cum), 4), H.r(x.btc, 0), eth[x.i] ? H.r(eth[x.i] / B[x.i], 5) : null]),
      // 按年统计：山寨季天数占比
      byYear: Object.entries(valid.reduce((m, x) => { const y = x.d.slice(0, 4); (m[y] ||= [0, 0, 0]); m[y][0]++; if (x.v >= 0.75) m[y][1]++; if (x.v <= 0.25) m[y][2]++; return m; }, {})).map(([y, [n, a, b]]) => ({ y, n, alt: H.r(a / n, 3), btc: H.r(b / n, 3) })),
    };
  }
  G.STUDY14 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
