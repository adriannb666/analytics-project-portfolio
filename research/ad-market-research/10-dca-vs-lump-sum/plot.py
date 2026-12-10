"""Figures for study 10 (定投 vs 一次性买入). Reads data/results.json."""
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
S = d["S"]
NAMES = {"SPY": "标普 500（SPY）", "QQQ": "纳斯达克 100（QQQ）", "BTC-USD": "比特币"}
SRC = "数据：Yahoo Finance 复权收盘价（含分红）；没投出去的现金按 13 周美债利率计息"

# 1 win rate
fig = fig_base("一次性买入，大约 3 次里赢 2 次", "同一笔钱：第一天全部买入 vs 分 12 个月等额定投 · 比较 12 个月后的账户价值 · 每个月作为一次起点",
               SRC)
ax = fig.add_axes([0.07, 0.22, 0.86, 0.61])
style(ax)
keys = ["SPY", "QQQ", "BTC-USD"]
win = [S[k]["12"]["lsWin"] for k in keys]
ax.bar(range(3), win, color=BLUE, width=0.5, label="一次性买入赢")
ax.bar(range(3), [1 - w for w in win], bottom=win, color=GOLD, width=0.5, label="定投赢")
for i, k in enumerate(keys):
    s = S[k]["12"]
    ax.text(i, win[i] / 2, f"{win[i]*100:.0f}%", color="white", fontsize=26, weight="bold", ha="center", va="center")
    ax.text(i, win[i] + (1 - win[i]) / 2, f"{(1-win[i])*100:.0f}%", color=BG, fontsize=20, weight="bold", ha="center", va="center")
    ax.text(i, -0.1, f"{NAMES[k]}\n{s['from'][:4]}–{s['to'][:4]} · {s['n']} 个起点", color=TXT, fontsize=13, ha="center", va="top")
    ax.text(i + 0.28, win[i] / 2, f"赢的时候\n中位多赚 {(s['lsWinMarginMed']-1)*100:.0f}%", color=BLUE, fontsize=12, va="center")
    ax.text(i + 0.28, win[i] + (1 - win[i]) / 2, f"输的时候\n中位少赚 {(1-s['dcaWinMarginMed'])*100:.0f}%", color=GOLD, fontsize=12, va="center")
ax.set_xticks([])
ax.set_xlim(-0.5, 2.9)
ax.set_ylim(0, 1)
ax.yaxis.set_major_formatter(matplotlib.ticker.PercentFormatter(1))
legend(ax, loc="upper right", bbox_to_anchor=(1.0, 1.12), ncol=2)
save(fig, "01_胜率.png")

# 2 timeline
fig = fig_base("赢家取决于你在哪一年开始", "一次性 ÷ 定投（12 个月后的账户价值）· 高于 1 = 一次性买入更好 · 低于 1 = 定投更好",
               SRC + " · 美股每两个月一个起点，比特币每月一个")
for k, (key, y0, h) in enumerate([("SPY", 0.62, 0.22), ("QQQ", 0.37, 0.22), ("BTC-USD", 0.12, 0.22)]):
    ser = d["series"][key]
    y, m = map(int, ser["start"].split("-"))
    xs = np.array([y + (m - 1 + i * ser["step"]) / 12 for i in range(len(ser["r"]))])
    r = np.array(ser["r"])
    ax = fig.add_axes([0.07, y0, 0.86, h])
    style(ax)
    ax.axhline(1, color=GREY, lw=1)
    ax.fill_between(xs, 1, r, where=r >= 1, color=BLUE, alpha=0.55, step="mid")
    ax.fill_between(xs, 1, r, where=r < 1, color=GOLD, alpha=0.75, step="mid")
    ax.set_xlim(1993, 2026.2)
    if key == "BTC-USD":
        ax.set_yscale("log")
        ax.set_yticks([0.5, 1, 2])
        ax.set_yticklabels(["0.5", "1", "2"])
        ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
    ax.text(1993.3, ax.get_ylim()[1] * (0.93 if key != "BTC-USD" else 0.8), NAMES[key], color="white", fontsize=14, weight="bold", va="top")
    if key != "BTC-USD":
        ax.set_xticklabels([])
for x, t in [(2000.2, "2000 互联网泡沫"), (2008.0, "2008 金融危机"), (2022.0, "2022 加息")]:
    fig.text(0.07 + 0.86 * (x - 1993) / 33.2, 0.855, t, color=GOLD, fontsize=11.5, ha="center")
save(fig, "02_时间线.png")

# 3 worst case
fig = fig_base("定投买的是「少输」，不是「多赚」", "12 个月后的账户价值（投入 1 元）· 最差的 10% 起点 和 历史最差的一次",
               SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
w = 0.18
for i, k in enumerate(keys):
    s = S[k]["12"]
    vals = [(s["lsP10"], BLUE, "一次性 · 最差 10%"), (s["dcaP10"], GOLD, "定投 · 最差 10%"), (s["lsWorst"], "#1e5f99", "一次性 · 历史最差"), (s["dcaWorst"], "#a3822a", "定投 · 历史最差")]
    for j, (v, c, lab) in enumerate(vals):
        x = i + (j - 1.5) * w
        ax.bar(x, v, width=w * 0.92, color=c, label=lab if i == 0 else None)
        ax.text(x, v + 0.02, f"{v:.2f}", color="white", fontsize=12, ha="center")
ax.axhline(1, color=GREY, lw=1, ls="--")
ax.text(2.55, 1.01, "本金", color=GREY, fontsize=12)
ax.set_xticks(range(3))
ax.set_xticklabels([NAMES[k] for k in keys], fontsize=14, color=TXT)
ax.set_ylim(0, 1.15)
ax.set_ylabel("12 个月后的账户价值", color=TXT, fontsize=13)
legend(ax, loc="upper left", ncol=4)
save(fig, "03_最坏情况.png")

# 4 ATH case
a = d["ath"]
fig = fig_base("如果你在 2025 年 10 月的最高点上车", f"2025-10-06 收盘 {a['p0']:,.0f} 美元 · 一次性全部买入 vs 之后 12 个月每月 6 日定投 · 算到 {a['last']}（{a['pl']:,.0f} 美元）",
               "数据：Yahoo Finance BTC-USD 日线 · 不含手续费")
ax = fig.add_axes([0.08, 0.15, 0.4, 0.68])
style(ax)
ax.bar([0, 1], [a["ls"], a["dca"]], color=[BLUE, GOLD], width=0.55)
for x, v in zip([0, 1], [a["ls"], a["dca"]]):
    ax.text(x, v + 0.02, f"{v:.2f}", color="white", fontsize=30, weight="bold", ha="center")
    ax.text(x, v / 2, f"{(v-1)*100:+.0f}%", color=BG, fontsize=22, weight="bold", ha="center")
ax.axhline(1, color=GREY, lw=1, ls="--")
ax.set_xticks([0, 1])
ax.set_xticklabels(["一次性买入", "每月定投"], fontsize=15, color=TXT)
ax.set_ylim(0, 1.1)
ax.set_title("投入 1 元，现在还剩", color="white", fontsize=15, loc="left")
fig.text(0.56, 0.72, "平均成本", color=GREY, fontsize=16)
fig.text(0.56, 0.62, f"一次性：{a['p0']:,.0f} 美元", color=BLUE, fontsize=24, weight="bold")
fig.text(0.56, 0.53, f"定投：{a['dcaAvgCost']:,.0f} 美元", color=GOLD, fontsize=24, weight="bold")
fig.text(0.56, 0.40, f"定投的成本低了 {(1 - a['dcaAvgCost']/a['p0'])*100:.0f}%，\n但现价 {a['pl']:,.0f} 美元，两种都还在亏。", color=TXT, fontsize=16, linespacing=1.6)
fig.text(0.56, 0.25, "这正是定投的用处：\n它不能让你赚钱，只是让「买在最高点」\n这种最坏情况没那么坏。", color=GREY, fontsize=14, linespacing=1.6)
save(fig, "04_最高点买入.png")
print("ok")
