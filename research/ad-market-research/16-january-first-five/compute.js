// Study 16: 「1 月前 5 个交易日决定全年」准不准？需要先加载 ../common/browser.js（全局 H）。在 query1.finance.yahoo.com 页面运行。
// 每一年：上一年最后收盘 → 第 5 个交易日收盘（前 5 天），第 5 个交易日收盘 → 年末收盘（剩下的一年），
// 以及 1 月整月、全年。比特币用自然日（全年无休），前 5 天 = 1 月 1–5 日。
(function (G) {
  async function years(H, sym, from) {
    const px = await H.yahoo(sym, from);
    const byY = {};
    for (const x of px) (byY[x.d.slice(0, 4)] ||= []).push(x);
    const ys = Object.keys(byY).sort();
    const rows = [];
    for (let k = 1; k < ys.length; k++) {
      const prev = byY[ys[k - 1]], cur = byY[ys[k]];
      if (cur.length < 5) continue;
      const p0 = prev[prev.length - 1].c, p5 = cur[4].c, pe = cur[cur.length - 1].c;
      const jan = cur.filter((x) => x.d.slice(5, 7) === "01");
      const complete = cur[cur.length - 1].d.slice(5) >= "12-28";
      rows.push({ y: +ys[k], f5: H.r(p5 / p0 - 1), rest: complete ? H.r(pe / p5 - 1) : null, jan: jan.length ? H.r(jan[jan.length - 1].c / p0 - 1) : null, restAfterJan: complete && jan.length ? H.r(pe / jan[jan.length - 1].c - 1) : null, full: complete ? H.r(pe / p0 - 1) : null, partialTo: complete ? null : cur[cur.length - 1].d });
    }
    return rows;
  }
  async function run() {
    const H = G.H;
    return { SPX: await years(H, "^GSPC", "1949-12-01"), IXIC: await years(H, "^IXIC", "1971-01-01"), BTC: await years(H, "BTC-USD", "2014-09-17") };
  }
  G.STUDY16 = run;
})(typeof globalThis !== "undefined" ? globalThis : this);
