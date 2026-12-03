"""Instagram carousel, Chinese (1080x1350, 4:5) for the quantum-vs-Bitcoin study."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
BG, TXT, GREY = "#0f1117", "#e8eaed", "#8f96a3"
RED, BLUE, GOLD, GREEN, PURPLE = "#ef5350", "#42a5f5", "#f5c542", "#26a69a", "#9b7bff"
OUT = "instagram_zh"
os.makedirs(OUT, exist_ok=True)
d = json.load(open("data/event_study.json"))
N = 6


def slide(i):
    fig = plt.figure(figsize=(10.8, 13.5), dpi=100)
    fig.patch.set_facecolor(BG)
    fig.text(0.07, 0.035, "Discord 搜「交易俱乐部」 ·  discord.gg/ad-market-research", color=GREY, fontsize=17)
    fig.text(0.93, 0.035, f"{i}/{N}", color=GREY, fontsize=17, ha="right")
    return fig


def clean(ax):
    ax.set_facecolor(BG)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.tick_params(length=0)
    ax.set_yticks([])


def save(fig, i):
    fig.savefig(f"{OUT}/{i:02d}.png", facecolor=BG, dpi=100)
    plt.close(fig)


# 1 hook
fig = slide(1)
fig.text(0.07, 0.86, "Cloudflare：别忽视。\n马斯克：没事。", color=GREY, fontsize=38, va="top", linespacing=1.4)
fig.text(0.07, 0.66, "量子计算机\n真能偷走\n你的比特币吗？", color=TXT, fontsize=70, weight="bold", va="top", linespacing=1.15)
fig.text(0.07, 0.26, "我翻了 10 篇论文，\n又回测了过去 7 次「量子恐慌」。", color=GREY, fontsize=30, va="top", linespacing=1.45)
fig.text(0.93, 0.09, "往左滑 →", color=TXT, fontsize=26, ha="right", weight="bold")
save(fig, 1)

# 2 threshold falling
fig = slide(2)
fig.text(0.07, 0.92, "破解比特币的门槛\n4 年降了 26 倍", color=TXT, fontsize=48, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.76, "破解比特币签名需要的物理量子比特（论文估计）\n2022 年：1 天破解 · 2026 年：几分钟", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.1, 0.24, 0.8, 0.44])
clean(ax)
lab = ["2022\nWebber", "2026.3\nGoogle", "2026.3\nCaltech"]
val = [1.3e7, 5e5, 2.6e4]
txt = ["1300 万", "50 万", "2.6 万"]
ax.set_yscale("log")
ax.bar([0, 1, 2], val, color=[GREY, RED, RED], width=0.62)
for x, v, t in zip([0, 1, 2], val, txt):
    ax.text(x, v * 1.4, t, color=TXT, fontsize=40, weight="bold", ha="center")
ax.set_ylim(5e3, 1e8)
ax.yaxis.set_minor_locator(matplotlib.ticker.NullLocator())
ax.set_yticks([])
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(lab, fontsize=24, color=TXT)
fig.text(0.07, 0.11, "目前已建成的最大阵列：约 6100 个原子。", color=GOLD, fontsize=28)
save(fig, 2)

# 3 logical gap
fig = slide(3)
fig.text(0.07, 0.92, "但真正能用的\n「逻辑比特」还差 12 倍", color=TXT, fontsize=48, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.76, "逻辑比特 = 纠错后能可靠计算的比特", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.12, 0.25, 0.76, 0.45])
clean(ax)
ax.bar([0, 1], [1200, 96], color=[RED, BLUE], width=0.55)
ax.text(0, 1240, "1200", color=TXT, fontsize=54, weight="bold", ha="center")
ax.text(1, 136, "96", color=TXT, fontsize=54, weight="bold", ha="center")
ax.set_ylim(0, 1500)
ax.set_xticks([0, 1])
ax.set_xticklabels(["破解需要\n（Google 2026）", "目前最多\n（QuEra 2026）"], fontsize=26, color=TXT)
fig.text(0.07, 0.11, "所以马斯克说「目前没事」，是对的。", color=GOLD, fontsize=28)
save(fig, 3)

# 4 exposed
fig = slide(4)
fig.text(0.07, 0.92, "约 690 万枚比特币\n公钥已经暴露", color=TXT, fontsize=48, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.76, "约占总量 1/3 · 量子计算机攻击的就是这些", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.2, 0.3, 0.6, 0.42])
ax.set_facecolor(BG)
ax.pie([1.7, 5.2, 13.1], colors=[RED, "#ff9e80", "#3a4150"], startangle=90, counterclock=False,
       wedgeprops=dict(width=0.38, edgecolor=BG, linewidth=4))
ax.text(0, 0, "690 万", color=TXT, fontsize=46, weight="bold", ha="center", va="center")
fig.text(0.07, 0.225, "■ 170 万：中本聪时代的老地址", color=RED, fontsize=26)
fig.text(0.07, 0.175, "■ 520 万：重复使用的地址、Taproot 等", color="#ff9e80", fontsize=26)
fig.text(0.07, 0.125, "■ 其余：从没花过的新地址，基本安全", color=GREY, fontsize=26)
save(fig, 4)

# 5 event study
ev = d["events"]
fig = slide(5)
fig.text(0.07, 0.92, "过去 7 次量子新闻，\n比特币跌了吗？", color=TXT, fontsize=48, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.76, "新闻当天的涨跌（%）", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.1, 0.3, 0.8, 0.42])
clean(ax)
v = np.array([e["r1"] for e in ev])
ax.bar(range(7), v, color=[GREEN if x > 0 else RED for x in v], width=0.65)
ax.axhline(0, color=GREY, lw=2)
for i, x in enumerate(v):
    ax.text(i, x + (0.4 if x > 0 else -0.4), f"{x:+.1f}", color=TXT, fontsize=22, weight="bold", ha="center", va="bottom" if x > 0 else "top")
ax.set_xticks(range(7))
ax.set_xticklabels([e["d"][2:7].replace("-", ".") for e in ev], fontsize=19, color=GREY)
ax.set_ylim(-9, 7)
fig.text(0.07, 0.20, "4 涨 3 跌，平均 −0.87%", color=TXT, fontsize=34, weight="bold")
fig.text(0.07, 0.13, "之后 30 天平均 +0.54%。统计上都不显著。", color=GREY, fontsize=27)
save(fig, 5)

# 6 takeaway
fig = slide(6)
fig.text(0.07, 0.92, "我的结论", color=TXT, fontsize=52, weight="bold", va="top")
pts = [("威胁是真的", "门槛降得比几年前想的快得多", RED),
       ("但还偷不了币", "逻辑比特还差约 12 倍", BLUE),
       ("量子新闻 ≠ 暴跌", "7 次回测没有统一的下跌规律", GREEN),
       ("真正的风险是升级慢", "中本聪 2010 年就说过：提前约好\n在哪个区块高度换算法。现在要换的是签名", GOLD)]
y = 0.78
for h, s, c in pts:
    fig.text(0.07, y, h, color=c, fontsize=36, weight="bold", va="top")
    fig.text(0.07, y - 0.055, s, color=GREY, fontsize=25, va="top", linespacing=1.4)
    y -= 0.16
fig.text(0.07, 0.11, "不要重复使用地址。不构成投资建议。", color=TXT, fontsize=26)
save(fig, 6)
print("ok")
