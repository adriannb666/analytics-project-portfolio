// Study 12: 止损设多宽最容易被扫？需要先加载 ../common/browser.js（全局 H）。在 data-api.binance.vision 页面运行。
// 方法：2024-12-01 至 2026-12-01 的 BTCUSDT 5 分钟 K 线。每个整点按开盘价开一笔多单、一笔空单，
// 止损距离 0.5%–5%，目标 = 同样距离（1:1），最多持有 24 小时。同一根 K 线里止损和目标都碰到，按先止损算（保守）。
(function (G) {
  const STOPS = [0.005, 0.01, 0.02, 0.03, 0.05];
  const N = 288; // 24h / 5m

  function simulate(T, O, Hh, L, C, label) {
    const n = O.length;
    const out = {};
    for (const s of STOPS) out[s] = { n: 0, stop: 0, tgtFirst: 0, stopFirst: 0, neither: 0, sweptThenTgt: 0, stoppedButRight: 0, sameBar: 0, tStop: [] };
    const ranges = [];
    for (let i = 0; i + N < n; i++) {
      if (T[i] % 3600000 !== 0) continue;
      const E = O[i];
      let hi = -Infinity, lo = Infinity;
      for (let j = i; j < i + N; j++) { if (Hh[j] > hi) hi = Hh[j]; if (L[j] < lo) lo = L[j]; }
      ranges.push((hi - lo) / E);
      const endC = C[i + N - 1];
      for (const dir of [1, -1]) {
        for (const s of STOPS) {
          const st = out[s];
          const stopPx = E * (1 - dir * s), tgtPx = E * (1 + dir * s);
          let js = -1, jt = -1, jtAfter = -1;
          for (let j = i; j < i + N; j++) {
            const hitS = dir > 0 ? L[j] <= stopPx : Hh[j] >= stopPx;
            const hitT = dir > 0 ? Hh[j] >= tgtPx : L[j] <= tgtPx;
            if (js < 0 && hitS) js = j;
            if (jt < 0 && hitT) jt = j;
            if (js >= 0 && j > js && hitT) { jtAfter = j; break; }
            if (js < 0 && jt >= 0) break; // 先到目标，后面不用看
          }
          st.n++;
          if (js >= 0 && jt === js) st.sameBar++;
          if (jt >= 0 && (js < 0 || jt < js)) st.tgtFirst++;
          else if (js >= 0) {
            st.stopFirst++;
            st.tStop.push((js - i + 1) * 5);
            if (jtAfter >= 0) st.sweptThenTgt++;
            if (dir * (endC - E) > 0) st.stoppedButRight++;
          } else st.neither++;
          if (js >= 0) st.stop++;
        }
      }
    }
    const res = { label, entries: ranges.length, range24_median: G.H.r(G.H.median(ranges)), range24_q: [0.1, 0.25, 0.75, 0.9].map((p) => G.H.r(G.H.q(ranges, p))), stops: {} };
    for (const s of STOPS) {
      const st = out[s];
      res.stops[s] = {
        n: st.n, pStop24: G.H.r(st.stop / st.n), pTgtFirst: G.H.r(st.tgtFirst / st.n), pStopFirst: G.H.r(st.stopFirst / st.n), pNeither: G.H.r(st.neither / st.n),
        sweptThenTgt: G.H.r(st.sweptThenTgt / st.stopFirst), stoppedButRight: G.H.r(st.stoppedButRight / st.stopFirst),
        sameBar: st.sameBar, medMinToStop: st.tStop.length ? G.H.median(st.tStop) : null,
        cdf: [5, 15, 30, 60, 120, 240, 480, 960, 1440].map((m) => G.H.r(st.tStop.filter((x) => x <= m).length / st.n)),
      };
    }
    return res;
  }

  async function run() {
    const H = G.H;
    const k = await H.binance("BTCUSDT", "5m", Date.UTC(2024, 11, 1), Date.UTC(2026, 11, 1));
    const n = k.length;
    const T = new Float64Array(n), O = new Float64Array(n), Hh = new Float64Array(n), L = new Float64Array(n), C = new Float64Array(n);
    k.forEach((x, i) => { T[i] = x.t; O[i] = x.o; Hh[i] = x.h; L[i] = x.l; C[i] = x.c; });
    const real = simulate(T, O, Hh, L, C, "real");
    // 随机对照：把 5 分钟 K 线整根打乱顺序（保留每根的 高/低/收 相对开盘的比例），重新拼成价格路径
    const R = H.rng(12);
    const idx = Array.from({ length: n }, (_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(R() * (i + 1)); [idx[i], idx[j]] = [idx[j], idx[i]]; }
    const O2 = new Float64Array(n), H2 = new Float64Array(n), L2 = new Float64Array(n), C2 = new Float64Array(n);
    let p = O[0];
    for (let i = 0; i < n; i++) {
      const s = idx[i], o = O[s];
      O2[i] = p; H2[i] = p * Hh[s] / o; L2[i] = p * L[s] / o; C2[i] = p * C[s] / o; p = C2[i];
    }
    const shuffled = simulate(T, O2, H2, L2, C2, "shuffled");
    return { bars: n, from: H.ymd(T[0]), to: H.ymd(T[n - 1]), real, shuffled };
  }
  G.STUDY12 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
