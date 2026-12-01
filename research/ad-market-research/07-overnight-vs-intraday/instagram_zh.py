"""Instagram carousel, Chinese (1080x1350, 4:5) for the overnight-vs-intraday study."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
BG, TXT, GREY = "#0f1117", "#e8eaed", "#8f96a3"
NIGHT, DAY, HOLD = "#9b7bff", "#ffc83d", "#26a69a"
OUT = "instagram_zh"
os.makedirs(OUT, exist_ok=True)
d = json.load(open("data/plot_data.json"))
M = d["meta"]
N = 6


def slide(i):
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100)
    fig.patch.set_facecolor(BG)
    fig.text(0.07, 0.035, "Discord 搜「交易俱乐部」 ·  discord.gg/ad-market-research", color=GREY, fontsize=17)
    fig.text(0.93, 0.035, f"{i}/{N}", color=GREY, fontsize=17, ha="right")
    return fig


def save(fig, i):
    fig.savefig(f"{OUT}/{i:02d}.png", facecolor=BG, dpi=100)
    plt.close(fig)


def mini_line(fig, rect, sym, ylim):
    s = np.array(d[sym]["ser"])
    ax = fig.add_axes(rect)
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_yscale("log")
    ax.plot(s[:, 0], s[:, 1], color=NIGHT, lw=6, solid_capstyle="round")
    ax.plot(s[:, 0], s[:, 2], color=DAY, lw=6, solid_capstyle="round")
    ax.axhline(1, color=GREY, lw=1.5, ls=":")
    ax.set_ylim(*ylim)
    ax.set_yticks([])
    ax.tick_params(colors=GREY, labelsize=18, length=0)
    ax.set_xticks([s[0, 0], (s[0, 0] + s[-1, 0]) / 2, s[-1, 0]])
    ax.set_xticklabels([str(int(s[0, 0])), str(int((s[0, 0] + s[-1, 0]) / 2)), "2026"])
    return ax


# 1 hook
fig = slide(1)
fig.text(0.07, 0.80, "美股的钱，\n几乎都是在\n你睡觉的时候\n赚的。", color=TXT, fontsize=64, weight="bold", va="top", linespacing=1.15)
fig.text(0.07, 0.36, "我把 SPY（1993 年起）和 QQQ（1999 年起）\n的每一个交易日都拆成两段：", color=GREY, fontsize=26, va="top", linespacing=1.4)
fig.text(0.07, 0.24, "●  夜里", color=NIGHT, fontsize=34, weight="bold")
fig.text(0.46, 0.24, "前一天收盘 → 当天开盘", color=GREY, fontsize=26)
fig.text(0.07, 0.17, "●  白天", color=DAY, fontsize=34, weight="bold")
fig.text(0.46, 0.17, "当天开盘 → 当天收盘", color=GREY, fontsize=26)
fig.text(0.93, 0.09, "往左滑 →", color=TXT, fontsize=26, ha="right", weight="bold")
save(fig, 1)

# 2 SPY
S = M["SPY"]
fig = slide(2)
fig.text(0.07, 0.92, "1993 年投 1 美元到 SPY", color=TXT, fontsize=44, weight="bold", va="top")
fig.text(0.07, 0.80, f"${S['growth_overnight']:.2f}", color=NIGHT, fontsize=80, weight="bold", va="top")
fig.text(0.07, 0.705, "只在夜里持有", color=NIGHT, fontsize=28, va="top")
fig.text(0.56, 0.80, f"${S['growth_intraday']:.2f}", color=DAY, fontsize=80, weight="bold", va="top")
fig.text(0.56, 0.705, "只在白天持有", color=DAY, fontsize=28, va="top")
mini_line(fig, [0.07, 0.17, 0.86, 0.47], "SPY", (0.4, 40))
fig.text(0.07, 0.11, "SPY 33 年的涨幅，九成以上来自夜里。", color=TXT, fontsize=26)
save(fig, 2)

# 3 QQQ
Q = M["QQQ"]
fig = slide(3)
fig.text(0.07, 0.92, "纳指 100（QQQ）更夸张", color=TXT, fontsize=44, weight="bold", va="top")
fig.text(0.07, 0.80, f"${Q['growth_overnight']:.2f}", color=NIGHT, fontsize=80, weight="bold", va="top")
fig.text(0.07, 0.705, "只在夜里持有", color=NIGHT, fontsize=28, va="top")
fig.text(0.56, 0.80, f"${Q['growth_intraday']:.2f}", color=DAY, fontsize=80, weight="bold", va="top")
fig.text(0.56, 0.705, "只在白天持有", color=DAY, fontsize=28, va="top")
mini_line(fig, [0.07, 0.17, 0.86, 0.47], "QQQ", (0.08, 60))
fig.text(0.07, 0.11, "只在白天持有 27 年，亏掉 59%。", color=TXT, fontsize=26)
save(fig, 3)

# 4 2026
fig = slide(4)
fig.text(0.07, 0.92, "2026 年也一样", color=TXT, fontsize=44, weight="bold", va="top")
fig.text(0.07, 0.86, "SPY，1 月 2 日至 11 月 27 日", color=GREY, fontsize=26, va="top")
ax = fig.add_axes([0.12, 0.30, 0.76, 0.46])
ax.set_facecolor(BG)
for sp in ax.spines.values():
    sp.set_visible(False)
vals = [14.5, -6.0]
ax.bar([0, 1], vals, color=[NIGHT, DAY], width=0.6)
ax.axhline(0, color=GREY, lw=2)
for x, v in zip([0, 1], vals):
    ax.text(x, v + (1 if v > 0 else -1), f"{v:+.1f}%", color=TXT, fontsize=54, weight="bold", ha="center", va="bottom" if v > 0 else "top")
ax.set_xticks([0, 1])
ax.set_xticklabels(["夜里", "白天"], fontsize=30, color=TXT)
ax.tick_params(length=0)
ax.set_yticks([])
ax.set_ylim(-12, 20)
fig.text(0.07, 0.19, "11 月 AI 股抛售：", color=TXT, fontsize=30, weight="bold")
fig.text(0.07, 0.13, "夜里 +5.6%，白天 −8.8%", color=GREY, fontsize=30)
save(fig, 4)

# 5 costs
fig = slide(5)
fig.text(0.07, 0.92, "那能靠这个赚钱吗？", color=TXT, fontsize=44, weight="bold", va="top")
fig.text(0.07, 0.84, "基本不能。", color=GREY, fontsize=36, va="top")
fig.text(0.07, 0.74, "每天收盘买、第二天开盘卖\n= 一年约 500 次交易。", color=TXT, fontsize=32, va="top", linespacing=1.35)
rows = [("一直持有", f"${S['growth_hold']:.2f}", HOLD),
        ("只拿夜里，零成本", f"${S['growth_overnight']:.2f}", NIGHT),
        ("…每次交易成本 0.01%", "$4.78", "#ef5350")]
y = 0.55
fig.text(0.07, y + 0.04, "1993 年投 1 美元到 SPY →", color=GREY, fontsize=24)
for lab, v, c in rows:
    y -= 0.095
    fig.text(0.07, y, lab, color=TXT, fontsize=30)
    fig.text(0.93, y, v, color=c, fontsize=44, weight="bold", ha="right")
fig.text(0.07, 0.13, "就算零成本，也跑不赢一直拿着。", color=TXT, fontsize=26)
save(fig, 5)

# 6 takeaway
fig = slide(6)
fig.text(0.07, 0.80, "结论", color=GREY, fontsize=32, va="top")
fig.text(0.07, 0.73, "白天频繁做短线，\n是在一个几乎\n不赚钱的时段里交易。\n\n长期持有的人，\n夜里那段涨幅\n自然就拿到了。", color=TXT, fontsize=50, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.17, "完整研究、代码和数据：github.com/adriannb666\n欢迎来 Discord 讨论：discord.gg/ad-market-research", color=GREY, fontsize=24, linespacing=1.5)
fig.text(0.07, 0.10, "数据：Yahoo Finance · 不构成投资建议", color=GREY, fontsize=18)
save(fig, 6)
print("ok")
