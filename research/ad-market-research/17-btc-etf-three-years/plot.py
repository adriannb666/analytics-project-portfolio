"""Figures for study 17 (比特币 ETF 三周年). Reads data/btc.json and data/corr.json."""
import datetime as dt
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

B = json.load(open("data/btc.json"))
C = json.load(open("data/corr.json"))
SRC = "数据：币安 BTCUSDT 日线和 1 小时线（UTC）；Yahoo Finance BTC-USD、QQQ、GLD · 上市前 = 2021-01-11 至 2024-01-10，上市后 = 2024-01-11 至今"
L = 2024 + 10 / 365


def yr(s):
    t = dt.date.fromisoformat(s)
    return t.year + (t.timetuple().tm_yday - 1) / 365


# 1 volatility
v = B["vol30"]
xs = np.array([yr(x[0]) for x in v]); vol = np.array([x[1] for x in v]) * 100
fig = fig_base("ETF 上市后，比特币的波动率降了四分之一", "30 天滚动年化波动率 · 虚线 = 上市前 / 上市后的平均", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax, axis="both")
ax.plot(xs, vol, color=BLUE, lw=2)
ax.axvline(L, color=GOLD, lw=2, ls="--")
ax.text(L + 0.03, 112, "2024-01-11\n现货 ETF 上市", color=GOLD, fontsize=13, va="top")
pre, post = B["pre"]["vol"] * 100, B["post"]["vol"] * 100
ax.hlines(pre, xs[0], L, color=RED, lw=2.5, ls=":")
ax.hlines(post, L, xs[-1], color=GREEN, lw=2.5, ls=":")
ax.text(2021.1, pre + 3, f"上市前平均 {pre:.0f}%", color=RED, fontsize=14, weight="bold")
ax.text(2025.0, post + 3 + 25, f"上市后平均 {post:.0f}%", color=GREEN, fontsize=14, weight="bold")
ax.set_ylabel("年化波动率 (%)", color=TXT, fontsize=13)
ax.set_ylim(0, 125)
save(fig, "01_波动率.png")

# 2 hour of day
fig = fig_base("波动越来越集中在美股开盘时段", "比特币每小时收益的标准差（按 UTC 小时）· 美股开盘 = UTC 13:30（夏令时）/ 14:30（冬令时），即北京时间 21:30 / 22:30", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
h = np.arange(24)
pv, qv = np.array(B["pre"]["hourVol"]), np.array(B["post"]["hourVol"])
ax.bar(h - 0.2, pv, width=0.38, color=GREY, label="上市前")
ax.bar(h + 0.2, qv, width=0.38, color=BLUE, label="上市后")
ax.axvspan(13.5, 20.5, color=GOLD, alpha=0.08)
ax.text(17, 0.99, "美股交易时段", color=GOLD, fontsize=13, ha="center")
ax.set_xticks(h)
ax.set_xticklabels([f"{i}" for i in h], fontsize=11, color=TXT)
ax.set_xlabel("UTC 小时（北京时间 = +8）", color=TXT, fontsize=12)
ax.set_ylabel("每小时收益标准差 (%)", color=TXT, fontsize=13)
ax.set_ylim(0, 1.05)
legend(ax, loc="upper left")
share_pre, share_post = B["pre"]["sessions"]["us"]["varShare"] * 100, B["post"]["sessions"]["us"]["varShare"] * 100
ax.text(0.99, 0.78, f"UTC 13–21 点贡献的\n全天波动（方差）占比\n{share_pre:.0f}% → {share_post:.0f}%", transform=ax.transAxes, color="white", fontsize=14, ha="right", weight="bold", bbox=dict(facecolor=BG, edgecolor=GRID_C))
save(fig, "02_交易时段.png")

# 3 correlation
r = C["roll"]
xs = np.array([yr(x[0]) for x in r]); cq = np.array([x[1] for x in r]); cg = np.array([x[2] for x in r])
fig = fig_base("和纳指的相关性：没有变；和黄金：变高了", "90 个交易日滚动相关系数（日收益率）", SRC)
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax, axis="both")
ax.plot(xs, cq, color=BLUE, lw=2.5, label="比特币 vs 纳指 100（QQQ）")
ax.plot(xs, cg, color=GOLD, lw=2.5, label="比特币 vs 黄金（GLD）")
ax.axvline(L, color=GREY, lw=2, ls="--")
ax.axhline(0, color=GREY, lw=1)
ax.text(L + 0.03, 0.7, "ETF 上市", color=GREY, fontsize=13)
pre, post = C["pre"], C["post"]
ax.text(0.02, 0.06, f"整段相关：纳指 {pre['btcQqq']:.2f} → {post['btcQqq']:.2f} · 黄金 {pre['btcGld']:.2f} → {post['btcGld']:.2f}", transform=ax.transAxes, color="white", fontsize=14)
ax.set_ylim(-0.3, 0.8)
legend(ax, loc="upper left")
save(fig, "03_相关性.png")

# 4 summary
fig = fig_base("ETF 三年，比特币变了什么：一张表", "上市前三年 vs 上市后近三年", SRC)
ax = fig.add_axes([0.06, 0.12, 0.88, 0.74])
ax.set_facecolor(BG)
ax.axis("off")
P, Q = B["pre"], B["post"]
items = [
    ("年化波动率", f"{P['vol']*100:.0f}%", f"{Q['vol']*100:.0f}%"),
    ("单日涨跌超过 5% 的天数占比", f"{P['big5']*100:.1f}%", f"{Q['big5']*100:.1f}%"),
    ("单日涨跌超过 10% 的天数占比", f"{P['big10']*100:.1f}%", f"{Q['big10']*100:.1f}%"),
    ("周末波动率 ÷ 工作日波动率", f"{P['volWeekend']/P['volWeekday']:.2f}", f"{Q['volWeekend']/Q['volWeekday']:.2f}"),
    ("美股时段（UTC 13–21）占全天波动", f"{P['sessions']['us']['varShare']*100:.0f}%", f"{Q['sessions']['us']['varShare']*100:.0f}%"),
    ("和纳指 100 的相关系数", f"{C['pre']['btcQqq']:.2f}", f"{C['post']['btcQqq']:.2f}"),
    ("和黄金的相关系数", f"{C['pre']['btcGld']:.2f}", f"{C['post']['btcGld']:.2f}"),
    ("波动率是纳指的几倍", f"{C['pre']['volRatio']:.1f} 倍", f"{C['post']['volRatio']:.1f} 倍"),
]
ax.text(0.0, 0.95, "指标", color=GREY, fontsize=15, transform=ax.transAxes)
ax.text(0.58, 0.95, "上市前", color=GREY, fontsize=15, transform=ax.transAxes)
ax.text(0.8, 0.95, "上市后", color=GREY, fontsize=15, transform=ax.transAxes)
for i, (a, b, c) in enumerate(items):
    y = 0.85 - i * 0.105
    ax.text(0.0, y, a, color=TXT, fontsize=17, transform=ax.transAxes)
    ax.text(0.58, y, b, color=GREY, fontsize=19, weight="bold", transform=ax.transAxes)
    ax.text(0.8, y, c, color="white", fontsize=19, weight="bold", transform=ax.transAxes)
save(fig, "04_对比表.png")
print("ok")
