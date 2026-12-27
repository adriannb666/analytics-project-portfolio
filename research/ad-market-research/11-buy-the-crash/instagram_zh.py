"""Instagram carousel, Chinese (1080x1350, 4:5) for study 11 (暴跌后抄底)."""
import json
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
BG, TXT, GREY = "#0f1117", "#e8eaed", "#8f96a3"
RED, BLUE, GOLD, GREEN = "#ef5350", "#42a5f5", "#f5c542", "#26a69a"
OUT = "instagram_zh"
os.makedirs(OUT, exist_ok=True)
B = json.load(open("data/btc.json"))
S = json.load(open("data/spx.json"))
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


def pair_bars(ax, labels, a, b, ca, cb, ylim):
    x = np.arange(len(labels))
    ax.bar(x - 0.2, a, width=0.38, color=ca)
    ax.bar(x + 0.2, b, width=0.38, color=cb)
    off = (ylim[1] - ylim[0]) * 0.015
    for i in range(len(labels)):
        for dx, v in [(-0.2, a[i]), (0.2, b[i])]:
            ax.text(x[i] + dx, v + (off if v >= 0 else -off), (f"{v:+.1f}%" if abs(v) < 10 else f"{v:+.0f}%"), color=TXT, fontsize=19, weight="bold",
                    ha="center", va="bottom" if v >= 0 else "top")
    ax.axhline(0, color=GREY, lw=2)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=23, color=TXT)
    ax.set_ylim(*ylim)


# 1 hook
fig = slide(1)
fig.text(0.07, 0.86, "比特币一天跌 10%，\n标普跌进熊市……", color=GREY, fontsize=38, va="top", linespacing=1.4)
fig.text(0.07, 0.64, "这时候抄底\n到底赚不赚？", color=TXT, fontsize=76, weight="bold", va="top", linespacing=1.15)
fig.text(0.07, 0.30, "我把比特币 2017 年以来、\n标普 1950 年以来的每一次暴跌都算了。", color=GREY, fontsize=30, va="top", linespacing=1.45)
fig.text(0.93, 0.09, "往左滑 →", color=TXT, fontsize=26, ha="right", weight="bold")
save(fig, 1)

# 2 BTC -10% days
st = B["drop10"]["stats"]
H = ["7", "90", "180", "365"]
fig = slide(2)
fig.text(0.07, 0.92, "比特币单日跌 10% 后买入：\n短期略好，长期更差", color=TXT, fontsize=46, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.765, f"2017–2026 共 {st['7']['n']} 次 · 中位收益", color=GREY, fontsize=24, va="top")
fig.text(0.07, 0.725, "■ 暴跌后买入", color=RED, fontsize=24, va="top")
fig.text(0.36, 0.725, "■ 任意一天买入", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.08, 0.22, 0.84, 0.46])
clean(ax)
pair_bars(ax, ["7 天", "90 天", "180 天", "1 年"], [st[h]["median"] * 100 for h in H], [st[h]["base_median"] * 100 for h in H], RED, "#5b6170", (-25, 45))
fig.text(0.07, 0.12, "持有 1 年：10 次赚，14 次亏。", color=GOLD, fontsize=30, weight="bold")
save(fig, 2)

# 3 further drop
fig = slide(3)
fig.text(0.07, 0.92, "最大的问题：\n买完还要再跌", color=TXT, fontsize=52, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.74, "比特币单日暴跌后，90 天内中位还要再跌", color=GREY, fontsize=27, va="top")
fig.text(0.07, 0.68, "−19%", color=RED, fontsize=150, weight="bold", va="top")
fig.text(0.07, 0.40, "但赚的时候赚很多：", color=TXT, fontsize=32, weight="bold", va="top")
fig.text(0.07, 0.34, "2020-03-12 买入，1 年 +1092%\n2022-11-09（FTX 暴雷）买入，1 年 +130%", color=GREEN, fontsize=29, va="top", linespacing=1.5)
fig.text(0.07, 0.16, "赚钱靠少数几次，大多数时候是先套住。", color=GREY, fontsize=27)
save(fig, 3)

# 4 SPX -4% days
st = S["drop4"]["stats"]
H = ["5", "21", "63", "252"]
fig = slide(4)
fig.text(0.07, 0.92, "标普 500 单日跌 4%：\n拿 3 个月以上才占优", color=TXT, fontsize=46, weight="bold", va="top", linespacing=1.2)
fig.text(0.07, 0.765, f"1950–2026 共 {st['5']['n']} 次 · 平均收益", color=GREY, fontsize=24, va="top")
fig.text(0.07, 0.725, "■ 暴跌后买入", color=RED, fontsize=24, va="top")
fig.text(0.36, 0.725, "■ 任意一天买入", color=GREY, fontsize=24, va="top")
ax = fig.add_axes([0.08, 0.24, 0.84, 0.44])
clean(ax)
pair_bars(ax, ["1 周", "1 个月", "3 个月", "1 年"], [st[h]["mean"] * 100 for h in H], [st[h]["base_mean"] * 100 for h in H], RED, "#5b6170", (-2, 24))
fig.text(0.07, 0.165, "1 年胜率 82%，统计上显著（p < 0.001）。", color=GOLD, fontsize=28, weight="bold")
fig.text(0.07, 0.115, "但 39 次里有 16 次在 2008–09 和 2020 两次危机。", color=GREY, fontsize=24)
save(fig, 4)

# 5 drawdown buys
fig = slide(5)
fig.text(0.07, 0.92, "「跌 X% 就抄底」\n之后还会跌多少？", color=TXT, fontsize=48, weight="bold", va="top", linespacing=1.2)
rows = [("标普跌 20%", "−8%", "1 年 +23%", "回本 1.6 年"),
        ("标普跌 30%", "−17%", "1 年 +18%", "回本 3.1 年"),
        ("比特币跌 60%", "−54% / −41%", "1 年 −50% / −3%", "2018 / 2022"),
        ("比特币跌 75%", "−30% / −1%", "1 年 +78% / +130%", "2018 / 2022")]
fig.text(0.07, 0.74, "首次跌到该位置买入后，还要再跌多少（标普为中位数）：", color=GREY, fontsize=25, va="top")
y = 0.66
for name, dd, r1, extra in rows:
    fig.text(0.07, y, name, color=TXT, fontsize=31, weight="bold", va="top")
    fig.text(0.50, y, dd, color=RED, fontsize=31, weight="bold", va="top")
    fig.text(0.07, y - 0.05, f"{r1} · {extra}", color=GREY, fontsize=23, va="top")
    y -= 0.125
fig.text(0.07, 0.115, "这一轮比特币 12 月 4 日刚跌破 60%。", color=GOLD, fontsize=28, weight="bold")
save(fig, 5)

# 6 takeaway
fig = slide(6)
fig.text(0.07, 0.92, "我的结论", color=TXT, fontsize=52, weight="bold", va="top")
pts = [("比特币暴跌 ≠ 好买点", "短期略占优，1 年反而跑输随便一天买", RED),
       ("美股大跌后长期占优", "3 个月以上显著，但主要来自危机底部", GREEN),
       ("最大风险是买完再跌", "标普跌 20% 时买，中位还要再跌 8%", GOLD),
       ("真要抄，就分批", "只用亏得起、拿得住的钱", BLUE)]
y = 0.78
for h, s, c in pts:
    fig.text(0.07, y, h, color=c, fontsize=36, weight="bold", va="top")
    fig.text(0.07, y - 0.055, s, color=GREY, fontsize=25, va="top", linespacing=1.4)
    y -= 0.155
fig.text(0.07, 0.11, "完整数据和代码见知乎 @阿德里安。不构成投资建议。", color=TXT, fontsize=25)
save(fig, 6)
print("ok")
