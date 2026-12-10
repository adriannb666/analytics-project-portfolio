"""Figures for study 12 (止损设多宽). Reads data/results.json."""
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
R, Sh = d["real"]["stops"], d["shuffled"]["stops"]
K = ["0.005", "0.01", "0.02", "0.03", "0.05"]
LAB = ["0.5%", "1%", "2%", "3%", "5%"]
SRC = "数据：币安 BTCUSDT 5 分钟 K 线，2024-12-01 至 2026-11-30 · 每个整点各开一笔多单、一笔空单，共 34,992 笔 · 目标 = 止损同样距离（1:1）· 最多持有 24 小时"

# 1 outcome mix
fig = fig_base("止损越紧，越像抛硬币", "同一笔单子 24 小时内的结局：先到止损 / 先到目标 / 都没到（止损和目标距离相同）", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
x = np.arange(5)
a = np.array([R[k]["pStopFirst"] for k in K]); b = np.array([R[k]["pTgtFirst"] for k in K]); c = np.array([R[k]["pNeither"] for k in K])
ax.bar(x, a * 100, color=RED, width=0.6, label="先打到止损")
ax.bar(x, b * 100, bottom=a * 100, color=GREEN, width=0.6, label="先到目标")
ax.bar(x, c * 100, bottom=(a + b) * 100, color="#3a4150", width=0.6, label="24 小时都没到")
for i in range(5):
    ax.text(i, a[i] * 50, f"{a[i]*100:.0f}%", color="white", fontsize=17, weight="bold", ha="center", va="center")
    ax.text(i, a[i] * 100 + b[i] * 50, f"{b[i]*100:.0f}%", color="white", fontsize=17, weight="bold", ha="center", va="center")
    if c[i] > 0.05:
        ax.text(i, (a[i] + b[i]) * 100 + c[i] * 50, f"{c[i]*100:.0f}%", color=TXT, fontsize=15, ha="center", va="center")
    ax.text(i, 101.5, f"中位 {R[K[i]]['medMinToStop']/60:.1f} 小时被打掉" if R[K[i]]['medMinToStop'] < 60 * 24 else "", color=GREY, fontsize=11.5, ha="center", va="bottom")
ax.set_xticks(x)
ax.set_xticklabels([f"止损 {l}" for l in LAB], fontsize=14, color=TXT)
ax.set_ylim(0, 108)
ax.set_ylabel("占全部单子 (%)", color=TXT, fontsize=13)
legend(ax, loc="upper right", bbox_to_anchor=(1.0, 1.14), ncol=3)
save(fig, "01_结局分布.png")

# 2 swept then target
fig = fig_base("「刚打掉我的止损，价格就往我的方向走了」到底多常见？", "只看被止损的单子：之后 24 小时内又走到了原来的目标价的比例 · 和「把 K 线随机打乱」的对照组比较",
               SRC + " · 对照组：5 分钟 K 线整根打乱顺序")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
r1 = [R[k]["sweptThenTgt"] * 100 for k in K]; s1 = [Sh[k]["sweptThenTgt"] * 100 for k in K]
ax.bar(x - 0.2, r1, width=0.38, color=RED, label="真实行情")
ax.bar(x + 0.2, s1, width=0.38, color=GREY, label="随机打乱的行情")
for i in range(5):
    ax.text(i - 0.2, r1[i] + 1, f"{r1[i]:.0f}%", color="white", fontsize=15, weight="bold", ha="center")
    ax.text(i + 0.2, s1[i] + 1, f"{s1[i]:.0f}%", color=TXT, fontsize=13, ha="center")
ax.set_xticks(x)
ax.set_xticklabels([f"止损 {l}" for l in LAB], fontsize=14, color=TXT)
ax.set_ylabel("被止损后又到了目标价 (%)", color=TXT, fontsize=13)
ax.set_ylim(0, 75)
legend(ax, loc="upper right")
ax.text(1.5, 55, "0.5% 的止损：被打掉之后\n一半以上又走到了你的目标\n但随机行情里这个比例更高（66%）\n→ 不是「庄家扫你」，是止损太近", color=GOLD, fontsize=14, linespacing=1.6)
save(fig, "02_扫完再走.png")

# 3 time to stop cdf
mins = [5, 15, 30, 60, 120, 240, 480, 960, 1440]
fig = fig_base("0.5% 的止损，一半单子 1 小时 40 分钟内就没了", "开仓后多久被止损（占全部单子的累计比例）", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax, axis="both")
cols = [RED, ORANGE, GOLD, GREEN, BLUE]
for k, l, col in zip(K, LAB, cols):
    cdf = np.array(R[k]["cdf"]) * 100
    ax.plot(range(len(mins)), cdf, color=col, lw=3, marker="o", ms=7, label=f"止损 {l}")
    ax.text(len(mins) - 0.85, cdf[-1], f"{l}：{cdf[-1]:.0f}%", color=col, fontsize=13, va="center", weight="bold")
ax.set_xticks(range(len(mins)))
ax.set_xticklabels(["5 分", "15 分", "30 分", "1 时", "2 时", "4 时", "8 时", "16 时", "24 时"], fontsize=12.5, color=TXT)
ax.set_ylabel("已被止损 (%)", color=TXT, fontsize=13)
ax.set_xlim(-0.3, len(mins) + 0.3)
legend(ax, loc="upper left")
save(fig, "03_多久被打掉.png")

# 4 24h range
q = d["real"]["range24_q"]; med = d["real"]["range24_median"]
fig = fig_base("比特币 24 小时内正常会上下走 3%", "每个整点往后 24 小时的最高价和最低价之差（相对开仓价）· 灰色 = 中间 80% 的日子，蓝色 = 中间 50% · 黄线 = 止损距离", SRC)
ax = fig.add_axes([0.07, 0.2, 0.86, 0.6])
style(ax, axis="x")
vals = [q[0], q[1], med, q[2], q[3]]
names = ["最窄 10%", "最窄 25%", "中位数", "最宽 25%", "最宽 10%"]
ax.barh(0, q[3] * 100 - q[0] * 100, left=q[0] * 100, height=0.35, color="#3a4150")
ax.barh(0, q[2] * 100 - q[1] * 100, left=q[1] * 100, height=0.35, color=BLUE, alpha=0.8)
for k_, (v, nme) in enumerate(zip(vals, names)):
    ax.plot([v * 100, v * 100], [-0.2, 0.2], color="white", lw=2)
    ax.text(v * 100, 0.27 + 0.17 * (k_ % 2), f"{nme} {v*100:.1f}%", color="white", fontsize=13, ha="center")
for s, l in zip([0.5, 1, 2, 3, 5], LAB):
    ax.axvline(s, color=GOLD, lw=1.2, ls=":")
    ax.text(s, -0.32, f"止损\n{l}", color=GOLD, fontsize=12, ha="center", va="top")
ax.set_yticks([])
ax.set_xlim(0, 6.6)
ax.set_ylim(-0.7, 0.7)
ax.set_xlabel("24 小时最高 − 最低（%）", color=TXT, fontsize=13)
save(fig, "04_24小时波幅.png")
print("ok")
