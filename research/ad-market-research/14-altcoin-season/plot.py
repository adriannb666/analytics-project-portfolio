"""Figures for study 14 (山寨季). Reads data/results.json."""
import datetime as dt
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
SRC = "数据：币安现货日线，60 个目前仍在交易的山寨币（幸存者偏差：已下架的币不在里面，结果偏向山寨币）· 指数 = 过去 90 天跑赢 BTC 的山寨币比例"


def yr(s):
    t = dt.date.fromisoformat(s)
    return t.year + (t.timetuple().tm_yday - 1) / 365


ser = d["series"]
xs = np.array([yr(x[0]) for x in ser])
idx = np.array([x[1] for x in ser]) * 100
bas = np.array([x[2] for x in ser])
btc = np.array([x[3] for x in ser])
eb = np.array([x[4] for x in ser])

# 1 index
fig = fig_base("山寨季指数：2018 年以来只有 8% 的日子是「山寨季」", "上：比特币价格（对数）· 下：山寨季指数（≥75 = 山寨季，≤25 = 比特币季）", SRC)
ax = fig.add_axes([0.07, 0.6, 0.86, 0.25])
style(ax, axis="both")
ax.plot(xs, btc, color="white", lw=1.8)
ax.set_yscale("log")
ax.set_yticks([5000, 10000, 20000, 50000, 100000])
ax.set_yticklabels(["5k", "10k", "20k", "50k", "100k"])
ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.set_xticklabels([])
for h in ["2020-05-11", "2024-04-20"]:
    for a in (ax,):
        a.axvline(yr(h), color=GOLD, ls=":", lw=1.2)
    ax.text(yr(h) + 0.03, 60000 if h < "2022" else 8000, "减半", color=GOLD, fontsize=12)
ax2 = fig.add_axes([0.07, 0.13, 0.86, 0.44])
style(ax2)
ax2.fill_between(xs, 0, idx, color=BLUE, alpha=0.35, step="mid")
ax2.plot(xs, idx, color=BLUE, lw=1.4, drawstyle="steps-mid")
ax2.axhline(75, color=GREEN, ls="--", lw=1.5)
ax2.axhline(25, color=ORANGE, ls="--", lw=1.5)
ax2.text(xs[-1] + 0.05, 75, " 山寨季", color=GREEN, fontsize=12, va="center")
ax2.text(xs[-1] + 0.05, 25, " 比特币季", color=ORANGE, fontsize=12, va="center")
for e in d["alt"]:
    ax2.axvspan(yr(e["start"]), yr(e["end"]), color=GREEN, alpha=0.25)
for h in ["2020-05-11", "2024-04-20"]:
    ax2.axvline(yr(h), color=GOLD, ls=":", lw=1.2)
ax2.set_ylim(0, 105)
ax2.set_xlim(xs[0], xs[-1] + 0.05)
ax.set_xlim(xs[0], xs[-1] + 0.05)
ax2.set_ylabel("指数", color=TXT, fontsize=12)
save(fig, "01_山寨季指数.png")

# 2 by year
by = [x for x in d["byYear"] if x["y"] != "2018"]
fig = fig_base("2021 年之后，山寨季几乎消失了", "每年有多少天处在山寨季 / 比特币季（2018 年数据不满一年，略去；2026 年截至 12 月 10 日）", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
x = np.arange(len(by))
a = np.array([b["alt"] for b in by]) * 100
c = np.array([b["btc"] for b in by]) * 100
ax.bar(x - 0.2, a, width=0.38, color=GREEN, label="山寨季")
ax.bar(x + 0.2, c, width=0.38, color=ORANGE, label="比特币季")
for i in range(len(by)):
    ax.text(i - 0.2, a[i] + 1, f"{a[i]:.0f}%", color="white", fontsize=13, ha="center")
    ax.text(i + 0.2, c[i] + 1, f"{c[i]:.0f}%", color="white", fontsize=13, ha="center")
ax.set_xticks(x)
ax.set_xticklabels([b["y"] for b in by], fontsize=13, color=TXT)
ax.set_ylabel("占全年天数 (%)", color=TXT, fontsize=13)
ax.set_ylim(0, 80)
legend(ax, loc="upper left")
save(fig, "02_每年占比.png")

# 3 basket & ETH/BTC
fig = fig_base("拿着一篮子山寨币对比特币：2018 年以来亏了 95%", "等权山寨币篮子相对比特币的表现（每天再平衡，起点 = 1）和 ETH/BTC 汇率 · 对数坐标", SRC)
ax = fig.add_axes([0.07, 0.15, 0.4, 0.66])
style(ax, axis="both")
ax.plot(xs, bas, color=RED, lw=2.5)
ax.set_yscale("log")
ax.set_yticks([0.05, 0.1, 0.2, 0.5, 1])
ax.set_yticklabels(["0.05", "0.1", "0.2", "0.5", "1"])
ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.set_title("等权山寨篮子 ÷ 比特币", color="white", fontsize=15, loc="left")
ax.text(xs[-1], bas[-1] * 1.3, f"{bas[-1]:.3f}", color=RED, fontsize=16, weight="bold", ha="right")
ax2 = fig.add_axes([0.55, 0.15, 0.4, 0.66])
style(ax2, axis="both")
ax2.plot(xs, eb, color=PURPLE, lw=2.5)
ax2.set_title("ETH / BTC", color="white", fontsize=15, loc="left")
k = int(np.argmax(eb))
ax2.text(xs[k], eb[k] * 1.03, f"高点 {eb[k]:.4f}\n{ser[k][0][:7]}", color=PURPLE, fontsize=12, ha="center")
ax2.text(xs[-1], eb[-1] * 0.85, f"现在 {eb[-1]:.4f}", color=PURPLE, fontsize=13, ha="right", weight="bold")
save(fig, "03_山寨篮子.png")

# 4 episodes table
fig = fig_base("历次山寨季：最长不到 3 个月", "山寨季指数连续 ≥75（间隔 14 天以内合并，至少持续 14 天）", SRC)
ax = fig.add_axes([0.06, 0.12, 0.88, 0.72])
ax.set_facecolor(BG)
ax.axis("off")
hdr = ["开始", "结束", "持续", "期间 BTC 涨跌", "山寨篮子跑赢 BTC", "开始时 BTC 距高点", "距上次减半"]
colx = [0.0, 0.13, 0.26, 0.37, 0.53, 0.70, 0.86]
for cx, h in zip(colx, hdr):
    ax.text(cx, 0.95, h, color=GREY, fontsize=14, transform=ax.transAxes)
for r, e in enumerate(d["alt"]):
    y = 0.8 - r * 0.15
    vals = [e["start"], e["end"], f"{e['days']} 天", pct(e["btcChange"], 0), pct(e["basketVsBtc"], 0), pct(e["btcDdAtStart"], 0), f"{e['daysAfterHalving']} 天" if e["daysAfterHalving"] else "—"]
    cols = [TXT, TXT, "white", GREEN if e["btcChange"] > 0 else RED, GREEN if e["basketVsBtc"] > 0 else RED, TXT, GOLD]
    for cx, v, c in zip(colx, vals, cols):
        ax.text(cx, y, v, color=c, fontsize=17, weight="bold" if c != TXT else None, transform=ax.transAxes)
ax.text(0, 0.02, "注：「山寨篮子跑赢 BTC」只算山寨季期间；2022-08 那次是熊市里的反弹，指数很高但篮子并没有跑赢多少。", color=GREY, fontsize=12.5, transform=ax.transAxes)
save(fig, "04_历次山寨季.png")
print("ok")
