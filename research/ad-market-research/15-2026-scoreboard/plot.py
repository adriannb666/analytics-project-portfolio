"""Figures for study 15 (2026 年资产成绩单). Reads data/results.json."""
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
A = [a for a in d["assets"] if "ytd" in a]
GC = {"加密": PURPLE, "商品": GOLD, "美股": BLUE, "A 股": RED, "港股": ORANGE, "其他": GREEN, "债券": GREY, "汇率": "#7f8c9a"}
SRC = "数据：Yahoo Finance 日线收盘价，2025 年最后一个交易日 → 2026 年 12 月 8–10 日 · 指数按本币计价、不含分红 · 沪深 300、创业板、恒生科技用对应 ETF"

# 1 ranking
A1 = sorted(A, key=lambda a: a["ytd"])
fig = fig_base("2026 年大类资产成绩单（截至 12 月上旬）", "今年以来涨跌幅 · 颜色 = 资产类别", SRC)
ax = fig.add_axes([0.17, 0.12, 0.76, 0.74])
style(ax, axis="x")
y = np.arange(len(A1))
ax.barh(y, [a["ytd"] * 100 for a in A1], color=[GC[a["group"]] for a in A1], height=0.7)
for i, a in enumerate(A1):
    v = a["ytd"] * 100
    ax.text(v + (0.8 if v >= 0 else -0.8), i, f"{v:+.1f}%", color="white", fontsize=12, va="center", ha="left" if v >= 0 else "right")
ax.set_yticks(y)
ax.set_yticklabels([a["name"] for a in A1], fontsize=12.5, color=TXT)
ax.axvline(0, color=GREY, lw=1)
ax.set_xlim(-60, 55)
for k, (g, c) in enumerate(GC.items()):
    fig.text(0.62 + (k % 4) * 0.085, 0.26 - (k // 4) * 0.04, "■ " + g, color=c, fontsize=13)
save(fig, "01_排行榜.png")

# 2 range
A2 = sorted(A, key=lambda a: a["ytd"])
fig = fig_base("年内最高、最低和现在：过山车最大的是谁", "横条 = 今年以来最高到最低的区间（相对 2025 年底）· 白点 = 现在 · 红字 = 年内最大回撤", SRC)
ax = fig.add_axes([0.17, 0.12, 0.76, 0.74])
style(ax, axis="x")
for i, a in enumerate(A2):
    ax.plot([a["lo"] * 100, a["hi"] * 100], [i, i], color=GC[a["group"]], lw=8, solid_capstyle="round", alpha=0.85)
    ax.plot(a["ytd"] * 100, i, "o", color="white", ms=9, zorder=3)
    ax.text(max(a["hi"] * 100, 0) + 2, i, f"回撤 {a['mdd']*100:.0f}%", color=RED, fontsize=11, va="center")
ax.set_yticks(range(len(A2)))
ax.set_yticklabels([a["name"] for a in A2], fontsize=12.5, color=TXT)
ax.axvline(0, color=GREY, lw=1)
ax.set_xlim(-65, 135)
ax.set_xlabel("相对 2025 年底 (%)", color=TXT, fontsize=12)
save(fig, "02_年内区间.png")

# 3 heatmap
A3 = sorted(A, key=lambda a: -a["ytd"])
months = [m for m, _ in A3[0]["months"]]
M = np.array([[dict(a["months"]).get(m, np.nan) for m in months] for a in A3]) * 100
fig = fig_base("逐月涨跌：3 月、6 月、11 月是全球风险资产的三个坑", "每格 = 当月涨跌幅（12 月截至上旬）· 按全年涨幅从高到低排序", SRC)
ax = fig.add_axes([0.17, 0.14, 0.78, 0.72])
ax.set_facecolor(BG)
im = ax.imshow(np.clip(M, -20, 20), cmap="RdYlGn", vmin=-20, vmax=20, aspect="auto")
for i in range(M.shape[0]):
    for j in range(M.shape[1]):
        v = M[i, j]
        if not np.isnan(v):
            ax.text(j, i, f"{v:+.0f}", color="black" if abs(v) < 12 else "white", fontsize=9.5, ha="center", va="center")
ax.set_yticks(range(len(A3)))
ax.set_yticklabels([a["name"] for a in A3], fontsize=11.5, color=TXT)
ax.set_xticks(range(len(months)))
ax.set_xticklabels([f"{int(m[5:])} 月" for m in months], fontsize=12, color=TXT)
for s in ax.spines.values():
    s.set_visible(False)
ax.tick_params(length=0)
save(fig, "03_逐月热力图.png")

# 4 2025 vs 2026
fig = fig_base("白银、黄金、创业板：2025 年的明星，2026 年都在跌", "横轴：2025 年全年涨跌 · 纵轴：2026 年至今涨跌 · 整体相关性很弱，不是「去年涨得多今年就一定跌」", SRC)
ax = fig.add_axes([0.08, 0.13, 0.86, 0.72])
style(ax, axis="both")
B = [a for a in A if a["y2025"] is not None]
for a in B:
    ax.scatter(a["y2025"] * 100, a["ytd"] * 100, s=140, color=GC[a["group"]], zorder=3)
    dx, dy = 2, 1.5
    if a["sym"] in ("^GSPC", "^DJI", "^GDAXI"):
        dy = -3.5
    ax.text(a["y2025"] * 100 + dx, a["ytd"] * 100 + dy, a["name"], color=TXT, fontsize=11)
x = np.array([a["y2025"] for a in B]); yv = np.array([a["ytd"] for a in B])
r = np.corrcoef(x, yv)[0, 1]
ax.axhline(0, color=GREY, lw=1); ax.axvline(0, color=GREY, lw=1)
ax.text(0.98, 0.95, f"相关系数 r = {r:.2f}", transform=ax.transAxes, color=GOLD, fontsize=15, ha="right")
ax.set_xlabel("2025 年涨跌 (%)", color=TXT, fontsize=13)
ax.set_ylabel("2026 年至今 (%)", color=TXT, fontsize=13)
save(fig, "04_两年对比.png")
print("ok", round(r, 3))
