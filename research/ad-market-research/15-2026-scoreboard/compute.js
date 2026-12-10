// Study 15: 2026 年大类资产成绩单。需要先加载 ../common/browser.js（全局 H）。在 query1.finance.yahoo.com 页面运行。
// Yahoo 没有沪深 300、创业板指、恒生科技指数的历史日线，用对应 ETF 代替（510300、159915、3033.HK）。
// 收益 = 2025 年最后一个交易日收盘 → 最新收盘（指数按本币计价，不含分红）。年底前重跑一次即可更新到 12 月 31 日。
(function (G) {
  const LIST = [
    ["BTC-USD", "比特币", "加密"], ["ETH-USD", "以太坊", "加密"],
    ["GC=F", "黄金", "商品"], ["SI=F", "白银", "商品"], ["HG=F", "铜", "商品"], ["CL=F", "原油 WTI", "商品"],
    ["^GSPC", "标普 500", "美股"], ["^NDX", "纳斯达克 100", "美股"], ["^DJI", "道琼斯", "美股"], ["^RUT", "罗素 2000", "美股"],
    ["510300.SS", "沪深 300（ETF）", "A 股"], ["000001.SS", "上证指数", "A 股"], ["159915.SZ", "创业板（ETF）", "A 股"],
    ["^HSI", "恒生指数", "港股"], ["3033.HK", "恒生科技（ETF）", "港股"],
    ["^N225", "日经 225", "其他"], ["^KS11", "韩国综指", "其他"], ["^GDAXI", "德国 DAX", "其他"], ["^BSESN", "印度 Sensex", "其他"],
    ["TLT", "20 年以上美债 ETF", "债券"], ["DX-Y.NYB", "美元指数", "汇率"], ["CNY=X", "美元/人民币", "汇率"],
  ];

  async function run() {
    const H = G.H;
    const out = { assets: [] };
    for (const [sym, name, group] of LIST) {
      let px;
      try { px = await H.yahoo(sym, "2024-12-20"); } catch (e) { out.assets.push({ sym, name, group, error: String(e) }); continue; }
      if (!px.length || !px.some((x) => x.d <= "2025-12-31")) { out.assets.push({ sym, name, group, error: "no data" }); continue; }
      const y24 = px.filter((x) => x.d <= "2024-12-31").pop();
      const y25 = px.filter((x) => x.d <= "2025-12-31").pop();
      const ytd = px.filter((x) => x.d > y25.d);
      const last = px[px.length - 1];
      let peak = y25.c, mdd = 0, hi = y25.c, lo = y25.c, hiD = y25.d, loD = y25.d;
      for (const x of ytd) {
        peak = Math.max(peak, x.c); mdd = Math.min(mdd, x.c / peak - 1);
        if (x.c > hi) { hi = x.c; hiD = x.d; }
        if (x.c < lo) { lo = x.c; loD = x.d; }
      }
      // 月度收益
      const months = {};
      let prev = y25.c;
      for (const x of ytd) months[x.d.slice(0, 7)] = x.c;
      const mret = [];
      for (const [m, c] of Object.entries(months)) { mret.push([m, H.r(c / prev - 1)]); prev = c; }
      out.assets.push({
        sym, name, group, base: y25.d, baseClose: H.r(y25.c, 4), last: last.d, lastClose: H.r(last.c, 4),
        ytd: H.r(last.c / y25.c - 1), y2025: y24 ? H.r(y25.c / y24.c - 1) : null, mdd: H.r(mdd), hi: H.r(hi / y25.c - 1), hiD, lo: H.r(lo / y25.c - 1), loD,
        months: mret, path: ytd.filter((_, k) => k % 2 === 0 || k === ytd.length - 1).map((x) => [x.d, H.r(x.c / y25.c, 4)]),
      });
    }
    return out;
  }
  G.STUDY15 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
