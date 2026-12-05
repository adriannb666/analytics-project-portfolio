"""Figures for study 09 (BTC bear-market bottom). Run analysis.py first.

    python3 plot_bottom.py        # writes figures/ (Chinese) and figures_en/ (English)
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager

fonts = {f.name for f in font_manager.fontManager.ttflist}
plt.rcParams["font.family"] = next((f for f in ("Noto Sans CJK SC", "Noto Sans CJK HK", "Microsoft YaHei") if f in fonts), "sans-serif")
plt.rcParams["axes.unicode_minus"] = False
BG, GRID_C, TXT, GREY = "#131722", "#2a2e39", "#d1d4dc", "#8f96a3"
RED, BLUE, GOLD, GREEN = "#ef5350", "#42a5f5", "#f5c542", "#26a69a"

R = json.load(open("results.json"))
ATH, NOW = R["inputs"]["ath"], R["inputs"]["low_now"]
DD = np.array(R["inputs"]["drawdown"])
T = np.array([2.44, 4.91, 8.96, 12.85]); T_NOW = 16.76

L = {
    "zh": dict(
        out="figures", wm="Discord 搜「交易俱乐部」 · discord.gg/ad-market-research",
        t1="跌幅一轮比一轮小，但这轮已经跌穿了“加速收窄”的曲线",
        s1="四轮完整熊市的高点到低点跌幅，及三种拟合曲线外推到 2025 年 10 月的高点",
        src1="来源：Motley Fool 周期统计；Glassnode 周期日期；本文测算",
        fit_lin="直线（按年份）", fit_log="对数曲线（收窄放缓）", fit_exp="剩余价值指数增长（收窄加速）",
        past="历次熊市", now=f"本轮目前（−{R['current_drawdown']*100:.1f}%）",
        x1="周期见顶年份", y1="高点到低点跌幅（%）",
        t2="多数推算集中在 3–4 万美元，今日低点已跌到区间上沿",
        s2="蓝点：落在 3–4 万美元区间的测算 · 横条：给出区间的预测 · 虚线：今日盘中最低价",
        src2="来源：摩根大通、Strategy、CryptoBriefing、Newhedge、Axel Adler Jr.、CoinShares、Galaxy、Ecoinometrics、BitMEX、Tony Severino、Cointelegraph；本文测算",
        today="今日盘中最低", x2="比特币价格（美元）",
        groups=["已被跌穿的“地板”", "链上估值（MVRV）", "历史周期外推（本文测算）", "最低挖矿成本", "机构与分析师预测"],
        rows=["挖矿全成本（摩根大通）", "Strategy 持仓均价", "200 周均线", "幂律模型下轨（推算）", "链上实现价格", "跌破 200 周均线至 2022 年深度",
              "MVRV 0.75（2022 年底部）", "MVRV 0.70（2018 年底部）", "MVRV 0.40（早期底部）",
              "底部间倍数递减", "牛市涨幅回吐比例递减", "跌幅曲线拟合（四种）", "重演 2022 年跌幅（−77%）", "重演 2018 年跌幅（−84%）",
              "最低成本矿工电费（IREN）",
              "BitMEX", "Ecoinometrics", "Galaxy 基准情形", "Tony Severino", "多位分析师（2026 年 2 月）"],
        t3="回测：只用前三轮数据预测 2022 年底部，两种方法误差在 4% 以内",
        s3="横条：各方法用 2011–2018 年数据预测的 2022 年底部 · 虚线：实际底部",
        src3="来源：本文测算；2022 年实际底部 15,516 美元（Barchart）",
        actual="实际底部", x3="预测的 2022 年底部（美元）",
        bt=["跌幅直线递减", "牛市涨幅回吐比例", "跌幅对数曲线", "按峰值规模", "剩余价值倍数", "底部间倍数"],
    ),
    "en": dict(
        out="figures_en", wm="Discord: discord.gg/ad-market-research",
        t1="Drawdowns shrink every cycle, but this one already broke the 'accelerating' curves",
        s1="Peak-to-bottom drawdowns of four completed bear markets, with three fitted curves extended to the Oct 2025 peak",
        src1="Sources: Motley Fool cycle table; Glassnode cycle dates; own calculations",
        fit_lin="Straight line (per year)", fit_log="Log curve (narrowing slows)", fit_exp="Remaining value grows exponentially",
        past="Past bear markets", now=f"This cycle so far (−{R['current_drawdown']*100:.1f}%)",
        x1="Year of cycle peak", y1="Peak-to-bottom drawdown (%)",
        t2="Most estimates cluster at $30k–$40k; today's low sits at the top of that zone",
        s2="Blue: estimates inside $30k–$40k · Bars: published ranges · Dashed: today's intraday low",
        src2="Sources: JPMorgan, Strategy, CryptoBriefing, Newhedge, Axel Adler Jr., CoinShares, Galaxy, Ecoinometrics, BitMEX, Tony Severino, Cointelegraph; own calculations",
        today="Today's intraday low", x2="BTC price (USD)",
        groups=['Broken "floors"', "On-chain valuation (MVRV)", "Cycle extrapolation (own estimates)", "Lowest mining cost", "Institutions & analysts"],
        rows=["Mining all-in cost (JPMorgan)", "Strategy cost basis", "200-week moving average", "Power-law floor (projected)", "On-chain realized price", "200WMA at 2022 depth (×0.68)",
              "MVRV 0.75 (2022 bottom)", "MVRV 0.70 (2018 bottom)", "MVRV 0.40 (early bottoms)",
              "Bottom-to-bottom multiple", "Share of bull-run gain kept", "Drawdown curve fits (4)", "Repeat 2022 drawdown (−77%)", "Repeat 2018 drawdown (−84%)",
              "Cheapest miner power cost (IREN)",
              "BitMEX", "Ecoinometrics", "Galaxy base case", "Tony Severino", "Analysts (Feb 2026)"],
        t3="Backtest: fitted on the first three cycles, two methods called the 2022 bottom within 4%",
        s3="Bars: each method's 2022 bottom predicted from 2011–2018 data only · Dashed: actual bottom",
        src3="Source: own calculations; actual 2022 bottom $15,516 (Barchart)",
        actual="Actual bottom", x3="Predicted 2022 bottom (USD)",
        bt=["Linear drawdown decline", "Share of bull gain kept", "Log curve", "vs peak size", "Remaining-value multiple", "Bottom-to-bottom multiple"],
    ),
}


def fig_base(lang, title, subtitle, src):
    fig = plt.figure(figsize=(16, 9), dpi=110)
    fig.patch.set_facecolor(BG)
    fig.text(0.04, 0.945, title, color="white", fontsize=22, weight="bold")
    fig.text(0.04, 0.905, subtitle, color=GREY, fontsize=13)
    fig.text(0.04, 0.03, src, color=GREY, fontsize=10, va="bottom")
    fig.text(0.96, 0.065, L[lang]["wm"], color="white", alpha=0.55, fontsize=13, ha="right", va="bottom")
    return fig


def style(ax, axis="y"):
    ax.set_facecolor(BG)
    for s in ax.spines.values():
        s.set_color(GRID_C)
    ax.tick_params(colors=TXT, labelsize=12)
    ax.grid(color=GRID_C, linewidth=0.6, axis=axis)
    ax.set_axisbelow(True)


def fig_curves(lang):
    t = L[lang]
    fig = fig_base(lang, t["t1"], t["s1"], t["src1"])
    ax = fig.add_axes([0.07, 0.17, 0.88, 0.67]); style(ax, "both")
    tt = np.linspace(2.0, 17.5, 200)
    b, a = np.polyfit(T, DD, 1); ax.plot(2009 + tt, 100 * (a + b * tt), "--", color=GREY, lw=2, label=t["fit_lin"])
    b, a = np.polyfit(np.log(T), DD, 1); ax.plot(2009 + tt, 100 * (a + b * np.log(tt)), color=RED, lw=3, label=t["fit_log"])
    b, a = np.polyfit(T, np.log(1 - DD), 1); ax.plot(2009 + tt, 100 * (1 - np.exp(a + b * tt)), color=BLUE, lw=3, label=t["fit_exp"])
    ax.scatter(2009 + T, DD * 100, color="white", s=90, zorder=5, label=t["past"])
    for ti, di in zip(T, DD):
        ax.annotate(f"−{di*100:.0f}%", (2009 + ti, di * 100), textcoords="offset points", xytext=(10, 8), color=TXT, fontsize=13)
    cur = R["current_drawdown"] * 100
    ax.scatter([2009 + T_NOW], [cur], marker="X", s=200, color=GOLD, zorder=6, label=t["now"])
    ax.set_xlabel(t["x1"], color=TXT, fontsize=13); ax.set_ylabel(t["y1"], color=TXT, fontsize=13)
    ax.invert_yaxis()
    ax.legend(frameon=False, fontsize=12, labelcolor=TXT, loc="upper left")
    fig.savefig(f"{t['out']}/01_drawdown_curves.png" if lang == "en" else f"{t['out']}/01_跌幅收窄曲线.png", facecolor=BG)
    plt.close(fig)


def fig_methods(lang):
    t = L[lang]
    ref = R["reference_levels"]; ar = R["analyst_ranges"]
    vals = [
        (0, ref["mining_all_in_cost_jpm"], None), (0, ref["strategy_cost_basis"], None), (0, 68000, None),
        (0, R["power_law_floor_today"], None), (0, 53418, None), (0, R["wma_2022_depth_level"], None),
        (1, R["mvrv_levels"]["2022"], None), (1, R["mvrv_levels"]["2018"], None), (1, R["mvrv_levels"]["2011"], None),
        (2, R["bottom_multiples"]["bottom"], None), (2, R["kept_share"]["bottom"], None),
        (2, R["fits"]["vs_peak_size"]["pred_bottom"], R["fits"]["linear_per_year"]["pred_bottom"]),
        (2, R["replay"]["-77%"], None), (2, R["replay"]["-84%"], None),
        (3, ref["iren_power_cost_per_btc"], None),
        (4, *ar["BitMEX"]), (4, *ar["Ecoinometrics"]), (4, *ar["Galaxy base case"]), (4, *ar["Tony Severino"]), (4, *ar["Analysts (Feb 2026)"]),
    ]
    fig = fig_base(lang, t["t2"], t["s2"], t["src2"])
    ax = fig.add_axes([0.33, 0.17, 0.63, 0.69]); style(ax, "x")
    y, prev, ys = 0, None, []
    for g, lo, hi in vals:
        if g != prev:
            y += 1.0
            ax.text(-0.47, y - 0.15, t["groups"][g], transform=ax.get_yaxis_transform(), color="white", fontsize=12.5, weight="bold", va="center")
            y += 0.9; prev = g
        ys.append(y); y += 1.0
    ax.axvspan(30, 40, color=BLUE, alpha=0.10, zorder=0)
    ax.axvline(NOW / 1000, color=GOLD, ls="--", lw=1.8)
    ax.text(NOW / 1000 + 0.6, -0.2, f"{t['today']} ${NOW/1000:.1f}k", color=GOLD, fontsize=12, va="bottom")
    for (g, lo, hi), yy, lab in zip(vals, ys, t["rows"]):
        if hi is None:
            ax.scatter(lo / 1000, yy, s=80, color=BLUE if 30000 <= lo <= 40000 else GREY, zorder=3)
            txt, x_end = f"${lo/1000:.1f}k", lo / 1000
        else:
            ax.plot([lo / 1000, hi / 1000], [yy, yy], color=GREY, lw=8, solid_capstyle="round", zorder=3)
            txt, x_end = f"${lo/1000:.0f}–{hi/1000:.0f}k", hi / 1000
        left = (hi or lo) < NOW and x_end + 6 > NOW / 1000 and lo > 25000
        if left:
            ax.text(lo / 1000 - 1.2, yy, txt, color=TXT, fontsize=11, va="center", ha="right")
        else:
            ax.text(x_end + 1.2, yy, txt, color=TXT, fontsize=11, va="center")
    ax.set_yticks(ys); ax.set_yticklabels(t["rows"], fontsize=11.5, color=TXT)
    ax.set_ylim(y + 0.2, -0.6); ax.set_xlim(15, 95)
    ax.set_xlabel(t["x2"], color=TXT, fontsize=13)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:.0f}k"))
    fig.savefig(f"{t['out']}/02_bottom_estimates.png" if lang == "en" else f"{t['out']}/02_底部测算一览.png", facecolor=BG)
    plt.close(fig)


def fig_backtest(lang):
    t = L[lang]
    m = R["backtest_2022"]["methods"]; actual = R["backtest_2022"]["actual"]
    keys = ["linear_per_cycle", "kept_share", "log_curve", "vs_peak_size", "remaining_x_per_cycle", "bottom_multiples"]
    fig = fig_base(lang, t["t3"], t["s3"], t["src3"])
    ax = fig.add_axes([0.24, 0.17, 0.70, 0.68]); style(ax, "x")
    for i, k in enumerate(keys):
        p, e = m[k]["pred_2022"], m[k]["error"]
        ax.barh(i, p, color=GREEN if abs(e) <= 0.05 else GREY, height=0.6)
        ax.text(max(p, actual) + 300, i, f"${p:,.0f}  ({e:+.0%})", color=TXT, fontsize=13, va="center")
    ax.axvline(actual, color=GOLD, ls="--", lw=2)
    ax.text(actual + 150, -0.65, f"{t['actual']} ${actual:,}", color=GOLD, fontsize=12.5)
    ax.set_yticks(range(len(keys))); ax.set_yticklabels(t["bt"], fontsize=13, color=TXT)
    ax.set_ylim(len(keys) - 0.4, -0.9); ax.set_xlim(0, 26000)
    ax.set_xlabel(t["x3"], color=TXT, fontsize=13)
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v/1000:.0f}k"))
    fig.savefig(f"{t['out']}/03_backtest.png" if lang == "en" else f"{t['out']}/03_回测.png", facecolor=BG)
    plt.close(fig)


for lang in ("zh", "en"):
    os.makedirs(L[lang]["out"], exist_ok=True)
    fig_curves(lang); fig_methods(lang); fig_backtest(lang)
print("figures written")
