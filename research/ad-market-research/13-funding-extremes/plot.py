"""Figures for study 13 (资金费率极端). Reads data/results.json."""
import datetime as dt
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
SRC = "数据：Deribit BTC/ETH 永续合约资金费率（每天 00/08/16 UTC 取样）和指数价格，2019-09 至 2026-12 · 「极端」= 过去 365 天的前 5% / 后 5%"

# 1 history
w = d["weekly"]
t = [dt.date.fromisoformat(x[0]) for x in w]
xs = np.array([a.year + (a.timetuple().tm_yday - 1) / 365 for a in t])
f = np.array([x[1] for x in w]) * 100
p = np.array([x[2] for x in w])
fig = fig_base("资金费率：牛市里多头一直在付钱", "上：比特币价格（对数）· 下：资金费率（按年化，正 = 多头付钱给空头）", SRC)
ax = fig.add_axes([0.07, 0.5, 0.86, 0.35])
style(ax, axis="both")
ax.plot(xs, p, color="white", lw=1.8)
ax.set_yscale("log")
ax.set_yticks([5000, 10000, 20000, 50000, 100000])
ax.set_yticklabels(["5k", "10k", "20k", "50k", "100k"])
ax.yaxis.set_minor_formatter(matplotlib.ticker.NullFormatter())
ax.set_xticklabels([])
ax.set_xlim(xs[0], xs[-1] + 0.05)
ax2 = fig.add_axes([0.07, 0.13, 0.86, 0.34])
style(ax2)
ax2.bar(xs, np.clip(f, -60, 80), width=14 / 365, color=[GREEN if v > 0 else RED for v in f])
ax2.axhline(0, color=GREY, lw=1)
ax2.set_xlim(xs[0], xs[-1] + 0.05)
ax2.set_ylabel("年化 (%)", color=TXT, fontsize=12)
ax2.text(2020.2, -55, "2020-03 新冠暴跌\n年化 −112%（图外）", color=RED, fontsize=11)
ax2.text(2022.85, -55, "2022-11 FTX\n−69%", color=RED, fontsize=11)
save(fig, "01_资金费率历史.png")

# 2 deciles
fig = fig_base("资金费率最高的那 10%，之后 7 天反而涨得最多", "把每一期资金费率按过去 365 天的分位数分成 10 组，看之后 7 天的平均涨跌", SRC)
for k, (sym, col) in enumerate([("BTC", GOLD), ("ETH", PURPLE)]):
    ax = fig.add_axes([0.06 + k * 0.47, 0.15, 0.42, 0.66])
    style(ax)
    v = [x["mean7d"] * 100 for x in d[sym]["deciles"]]
    ax.bar(range(10), v, color=[GREEN if x > 0 else RED for x in v], width=0.7)
    for i, x in enumerate(v):
        ax.text(i, x + (0.08 if x >= 0 else -0.08), f"{x:+.1f}", color="white", fontsize=11, ha="center", va="bottom" if x >= 0 else "top")
    ax.axhline(d[sym]["base"]["7d"]["mean"] * 100, color=GREY, ls="--", lw=1.5)
    ax.text(9.4, d[sym]["base"]["7d"]["mean"] * 100, " 平均", color=GREY, fontsize=11, va="center")
    ax.set_xticks(range(10))
    ax.set_xticklabels(["最低\n10%"] + [f"{i*10}–{i*10+10}" for i in range(1, 9)] + ["最高\n10%"], fontsize=10, color=TXT)
    ax.set_title("比特币" if sym == "BTC" else "以太坊", color=col, fontsize=17, weight="bold", loc="left")
    ax.set_ylabel("之后 7 天平均涨跌 (%)", color=TXT, fontsize=12)
    ax.set_ylim(-1.4, 1.9)
save(fig, "02_十分位.png")

# 3 extremes
fig = fig_base("「资金费率太高就做空」历史上是亏的", "不同信号出现后（3 天内只算一次）比特币和以太坊 7 天的平均涨跌 · 灰线 = 任意时刻的平均",
               SRC + " · p = 随机抽同样多的时刻，平均涨幅不低于信号组的比例")
labs = [("top5", "费率处在\n最高 5%"), ("hot", "费率 ≥ 0.05%\n每 8 小时"), ("bot5", "费率处在\n最低 5%"), ("neg", "费率\n为负")]
for k, sym in enumerate(["BTC", "ETH"]):
    ax = fig.add_axes([0.06 + k * 0.47, 0.17, 0.42, 0.64])
    style(ax)
    for i, (key, nm) in enumerate(labs):
        s = d[sym][key]["7d"]
        ax.bar(i, s["mean"] * 100, color=GREEN if s["mean"] > 0 else RED, width=0.6)
        ax.text(i, s["mean"] * 100 + 0.12, f"{s['mean']*100:+.1f}%", color="white", fontsize=13, weight="bold", ha="center")
        pv = min(s["p_upper"], s["p_lower"])
        ax.text(i, -0.45, f"{s['n']} 次\np={s['p_upper']:.2f}", color=GOLD if s["p_upper"] < 0.05 else GREY, fontsize=11, ha="center", va="top")
    ax.axhline(d[sym]["base"]["7d"]["mean"] * 100, color=GREY, ls="--", lw=1.5)
    ax.axhline(0, color=GREY, lw=1)
    ax.set_xticks(range(4))
    ax.set_xticklabels([n for _, n in labs], fontsize=12, color=TXT)
    ax.set_ylim(-1.3, 3.8)
    ax.set_title("比特币" if sym == "BTC" else "以太坊", color=GOLD if sym == "BTC" else PURPLE, fontsize=17, weight="bold", loc="left")
save(fig, "03_极端信号.png")

# 4 short P&L
fig = fig_base("费率最高时开空 7 天：收到的资金费，远不够赔价格", "比特币，费率处在过去一年最高 5% 时开空，持有 7 天的平均盈亏拆分（不含手续费）", SRC)
ax = fig.add_axes([0.1, 0.15, 0.8, 0.66])
style(ax)
s = d["BTC"]["top5"]
price = -s["7d"]["mean"] * 100
carry = s["carry7d_mean"] * 100
net = price + carry
ax.bar([0, 1, 2], [price, carry, net], color=[RED, GREEN, RED if net < 0 else GREEN], width=0.55)
for i, v in enumerate([price, carry, net]):
    ax.text(i, v + (0.08 if v >= 0 else -0.08), f"{v:+.2f}%", color="white", fontsize=22, weight="bold", ha="center", va="bottom" if v >= 0 else "top")
ax.set_xticks([0, 1, 2])
ax.set_xticklabels(["价格变动\n（空单亏）", "收到的资金费\n（7 天 21 期）", "合计"], fontsize=15, color=TXT)
ax.axhline(0, color=GREY, lw=1)
ax.set_ylim(-3, 1.2)
save(fig, "04_做空的账.png")
print("ok")
