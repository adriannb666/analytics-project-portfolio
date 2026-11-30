"""Figures for the overnight-vs-intraday study (Chinese, Zhihu). Set LANG=en for English."""
import json, os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

EN = os.environ.get("LANG_OUT") == "en"
plt.rcParams["font.family"] = "DejaVu Sans" if EN else "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
BG, GRID_C, TXT = "#131722", "#2a2e39", "#d1d4dc"
NIGHT, DAY, HOLD, GREY, RED = "#7e57c2", "#f5c542", "#26a69a", "#8f96a3", "#ef5350"
OUT = "figures_en" if EN else "figures"
os.makedirs(OUT, exist_ok=True)
WM = "Adrian Zhang · AD Market Research" if EN else "Discord 搜「交易俱乐部」 · discord.gg/ad-market-research"
SRC = ("Data: Yahoo Finance daily open/close + dividends. Overnight = prior close → open (incl. dividend); intraday = open → close"
       if EN else "数据：Yahoo Finance 日线开盘/收盘价及分红 · 夜里 = 前一日收盘 → 当日开盘（含分红）· 白天 = 开盘 → 收盘")
d = json.load(open("data/plot_data.json"))
M = d["meta"]


def L(zh, en):
    return en if EN else zh


def fig_base(title, subtitle):
    fig = plt.figure(figsize=(16, 9), dpi=110)
    fig.patch.set_facecolor(BG)
    fig.text(0.04, 0.945, title, color="white", fontsize=23, weight="bold")
    fig.text(0.04, 0.905, subtitle, color=GREY, fontsize=13)
    fig.text(0.04, 0.03, SRC, color=GREY, fontsize=10.5, va="bottom")
    fig.text(0.96, 0.065, WM, color="white", alpha=0.55, fontsize=13, ha="right", va="bottom")
    return fig


def style(ax, axis="y"):
    ax.set_facecolor(BG)
    for s in ax.spines.values():
        s.set_color(GRID_C)
    ax.tick_params(colors=TXT, labelsize=12)
    ax.grid(color=GRID_C, linewidth=0.6, axis=axis)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(f"{OUT}/{name}", facecolor=BG, dpi=110)
    plt.close(fig)


def growth_fig(sym, name, title, subtitle, ylim):
    s = np.array(d[sym]["ser"])
    fig = fig_base(title, subtitle)
    ax = fig.add_axes([0.07, 0.13, 0.78, 0.71])
    style(ax, axis="both")
    ax.set_yscale("log")
    ax.plot(s[:, 0], s[:, 3], color=HOLD, lw=2.2, alpha=0.85)
    ax.plot(s[:, 0], s[:, 1], color=NIGHT, lw=3)
    ax.plot(s[:, 0], s[:, 2], color=DAY, lw=3)
    ax.axhline(1, color=GREY, lw=1, ls=":")
    lab = [(M[sym]["growth_overnight"], NIGHT, L("只在夜里持有", "Overnight only")), (M[sym]["growth_hold"], HOLD, L("一直持有", "Buy and hold")),
           (M[sym]["growth_intraday"], DAY, L("只在白天持有", "Intraday only"))]
    ys = [v for v, _, _ in lab]
    # keep labels from overlapping
    pos = list(ys)
    if abs(np.log(pos[0]) - np.log(pos[1])) < 0.25:
        pos[0], pos[1] = max(pos[0], pos[1]) * 1.18, min(pos[0], pos[1]) / 1.18
    for (v, c, t), p in zip(lab, pos):
        fig_x = s[-1, 0] + 0.4
        ax.text(fig_x, p, f"{t}\n${v:.2f}", color=c, fontsize=14, weight="bold", va="center", clip_on=False)
    ax.set_ylim(*ylim)
    ax.set_xlim(s[0, 0] - 0.3, s[-1, 0] + 0.2)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"${v:g}"))
    ax.set_ylabel(L("1 美元变成…（对数坐标）", "Growth of $1 (log scale)"), color=TXT, fontsize=13)
    save(fig, name)


S, Q = M["SPY"], M["QQQ"]
growth_fig("SPY", "01_SPY三条线.png" if not EN else "01_spy_growth.png",
           L(f"1993 年至今：只在夜里拿 SPY，1 美元变 {S['growth_overnight']:.0f} 美元；只在白天拿，{S['growth_intraday']:.2f} 美元",
             f"SPY since 1993: overnight only turned $1 into ${S['growth_overnight']:.0f}; intraday only, ${S['growth_intraday']:.2f}"),
           L("每天收盘买入、第二天开盘卖出（只拿夜里） vs 每天开盘买入、收盘卖出（只拿白天） vs 一直持有 · 不计交易成本",
             "Buy at close, sell at next open (overnight) vs buy at open, sell at close (intraday) vs buy and hold · before trading costs"),
           (0.4, 60))
growth_fig("QQQ", "02_QQQ三条线.png" if not EN else "02_qqq_growth.png",
           L(f"纳指 100 更夸张：白天拿 QQQ 27 年，1 美元只剩 {Q['growth_intraday']:.2f} 美元",
             f"Nasdaq-100 is starker: holding QQQ only intraday for 27 years left $1 at ${Q['growth_intraday']:.2f}"),
           L("QQQ 1999 年 3 月上市至今 · 夜里 vs 白天 vs 一直持有 · 不计交易成本",
             "QQQ since its March 1999 launch · overnight vs intraday vs buy and hold · before trading costs"),
           (0.08, 80))

# 3 ---- per-year bars SPY
y = np.array(d["SPY"]["yr"])
fig = fig_base(L(f"SPY 每一年：34 年里有 {int((y[:,1] > y[:,2]).sum())} 年，夜里赚得比白天多",
                 f"SPY year by year: overnight beat intraday in {int((y[:,1] > y[:,2]).sum())} of 34 years"),
               L("紫色：当年只在夜里持有的收益 · 黄色：当年只在白天持有的收益 · 2026 年截至 11 月 27 日",
                 "Purple: overnight-only return that year · Yellow: intraday-only return · 2026 through Nov 27"))
ax = fig.add_axes([0.06, 0.13, 0.9, 0.71])
style(ax)
x = np.arange(len(y))
ax.bar(x - 0.2, y[:, 1], width=0.4, color=NIGHT, label=L("夜里", "Overnight"))
ax.bar(x + 0.2, y[:, 2], width=0.4, color=DAY, label=L("白天", "Intraday"))
ax.axhline(0, color=GREY, lw=1)
ax.set_xticks(x)
ax.set_xticklabels([f"{int(v)}" if int(v) % 2 == 1 or int(v) == 2026 else "" for v in y[:, 0]], fontsize=11, color=TXT)
ax.set_ylabel(L("当年收益 (%)", "Return that year (%)"), color=TXT, fontsize=13)
ax.legend(facecolor=BG, edgecolor=GRID_C, labelcolor=TXT, fontsize=13, loc="upper right")
for i, (yy, on, idd, _) in enumerate(y):
    if int(yy) in (1999, 2000, 2008, 2018, 2026):
        dx = -1.6 if int(yy) == 1999 else 0
        ax.annotate(f"{int(yy)}\n{L('夜','on')} {on:+.0f}% / {L('日','day')} {idd:+.0f}%", (i, min(on, idd)), xytext=(i + dx, min(on, idd) - 9),
                    color=TXT, fontsize=10.5, ha="center", va="top", arrowprops=dict(arrowstyle="-", color=GREY))
ax.set_ylim(-48, 52)
save(fig, "03_每一年.png" if not EN else "03_every_year.png")

# 4 ---- eras
fig = fig_base(L("差距在缩小，但从来没有反过来", "The gap has narrowed, but it has never flipped"),
               L("三个时期的年化收益：夜里 vs 白天 vs 一直持有", "Annualized return in three periods: overnight vs intraday vs buy and hold"))
for k, (sym, xpos) in enumerate([("SPY", 0.06), ("QQQ", 0.54)]):
    ax = fig.add_axes([xpos, 0.14, 0.41, 0.66])
    style(ax)
    eras = M[sym]["eras_cagr_on_id_hold"]
    names = list(eras.keys())
    vals = np.array([eras[n] for n in names])
    xx = np.arange(len(names))
    for j, (c, lab) in enumerate([(NIGHT, L("夜里", "Overnight")), (DAY, L("白天", "Intraday")), (HOLD, L("一直持有", "Buy & hold"))]):
        b = ax.bar(xx + (j - 1) * 0.27, vals[:, j], width=0.26, color=c, label=lab)
        for xi, v in zip(xx, vals[:, j]):
            ax.text(xi + (j - 1) * 0.27, v + (0.5 if v >= 0 else -0.5), f"{v:+.1f}", color="white", fontsize=11,
                    ha="center", va="bottom" if v >= 0 else "top")
    ax.axhline(0, color=GREY, lw=1)
    ax.set_xticks(xx)
    ax.set_xticklabels(names, fontsize=13, color=TXT)
    ax.set_title(sym, color="white", fontsize=17, weight="bold", loc="left")
    ax.set_ylim(-20, 24)
    if k == 0:
        ax.set_ylabel(L("年化收益 (%)", "Annualized return (%)"), color=TXT, fontsize=13)
        ax.legend(facecolor=BG, edgecolor=GRID_C, labelcolor=TXT, fontsize=12, loc="lower left")
save(fig, "04_三个时期.png" if not EN else "04_three_periods.png")

# 5 ---- 2026 YTD
t = d["SPY"]["ytd"]
xs = np.arange(len(t))
on = np.array([r[1] for r in t]); idd = np.array([r[2] for r in t]); ho = np.array([r[3] for r in t])
fig = fig_base(L(f"今年也一样：SPY 夜里 {on[-1]:+.1f}%，白天 {idd[-1]:+.1f}%", f"2026 so far: SPY {on[-1]:+.1f}% overnight, {idd[-1]:+.1f}% intraday"),
               L("2026 年 1 月 2 日至 11 月 27 日的累计收益", "Cumulative return, Jan 2 – Nov 27, 2026"))
ax = fig.add_axes([0.07, 0.13, 0.8, 0.71])
style(ax, axis="both")
ax.plot(xs, ho, color=HOLD, lw=2, alpha=0.85)
ax.plot(xs, on, color=NIGHT, lw=3)
ax.plot(xs, idd, color=DAY, lw=3)
ax.axhline(0, color=GREY, lw=1)
for v, c, lab in [(on[-1], NIGHT, L("夜里", "Overnight")), (ho[-1], HOLD, L("一直持有", "Hold")), (idd[-1], DAY, L("白天", "Intraday"))]:
    ax.text(xs[-1] + 2, v, f"{lab}\n{v:+.1f}%", color=c, fontsize=14, weight="bold", va="center", clip_on=False)
mi = {r[0][:2]: i for i, r in reversed(list(enumerate(t)))}
ax.set_xticks([mi[m] for m in sorted(mi)])
ax.set_xticklabels([L(f"{int(m)}月", ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"][int(m) - 1]) for m in sorted(mi)], color=TXT)
i0 = [i for i, r in enumerate(t) if r[0] == "1030"][0]
ax.axvspan(i0, xs[-1], color=RED, alpha=0.08)
ax.text(i0 - 3, -9.6, L("11 月 AI 股抛售（红色区域）：\n夜里 +5.6%，白天 -8.8%", "November AI selloff (shaded):\novernight +5.6%, intraday -8.8%"),
        color=TXT, fontsize=12.5, ha="right")
ax.set_ylim(-11.5, 18)
ax.set_xlim(-2, xs[-1] + 1)
ax.set_ylabel(L("累计收益 (%)", "Cumulative return (%)"), color=TXT, fontsize=13)
save(fig, "05_2026年.png" if not EN else "05_2026.png")

# 6 ---- trading costs
fig = fig_base(L("想靠这个赚钱？成本一算，基本不如一直拿着", "Want to trade it? After costs, buy and hold usually wins"),
               L("每天收盘买、开盘卖，一年约 500 次交易 · 横轴：每次买或卖的成本（基点，1 基点 = 0.01%）· 虚线：一直持有",
                 "Buy at close, sell at open: ~500 trades a year · x-axis: cost per buy or sell in basis points · dashed: buy and hold"))
for k, (sym, xpos) in enumerate([("SPY", 0.07), ("QQQ", 0.55)]):
    ax = fig.add_axes([xpos, 0.18, 0.4, 0.62])
    style(ax, axis="both")
    c = np.array(d[sym]["cost"])
    ax.plot(c[:, 0], c[:, 1], color=NIGHT, lw=3, marker="o")
    hold = M[sym]["growth_hold"]
    ax.axhline(hold, color=HOLD, ls="--", lw=2)
    ax.text(2, hold * 1.05, f"{L('一直持有', 'Buy & hold')} ${hold:.1f}", color=HOLD, fontsize=13, ha="right", weight="bold")
    for cc, g in c:
        if cc in (0, 0.5, 1, 2):
            ax.text(cc, g * 1.08, f"${g:.1f}", color="white", fontsize=12, ha="center")
    ax.set_title(sym, color="white", fontsize=17, weight="bold", loc="left")
    ax.set_xlabel(L("每次买或卖的成本（基点）", "Cost per buy or sell (bp)"), color=TXT, fontsize=12)
    ax.set_ylim(0, 42)
    if k == 0:
        ax.set_ylabel(L("只拿夜里：1 美元变成…", "Overnight only: growth of $1"), color=TXT, fontsize=13)
save(fig, "06_交易成本.png" if not EN else "06_trading_costs.png")
print("ok")
