"""Figures for study 11 (暴跌后抄底). Reads data/btc.json and data/spx.json."""
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa

B = json.load(open("data/btc.json"))
S = json.load(open("data/spx.json"))


def grouped(ax, labels, ev, base, pvals=None, fmt="{:+.1f}%"):
    x = np.arange(len(labels))
    ax.bar(x - 0.2, np.array(ev) * 100, width=0.38, color=RED, label="暴跌后买入")
    ax.bar(x + 0.2, np.array(base) * 100, width=0.38, color=GREY, label="任意一天买入")
    for i in range(len(labels)):
        for dx, v in [(-0.2, ev[i]), (0.2, base[i])]:
            ax.text(x[i] + dx, v * 100 + (0.4 if v >= 0 else -0.4) * (1 if abs(v) < 1 else 1), fmt.format(v * 100), color="white", fontsize=11.5, ha="center", va="bottom" if v >= 0 else "top")
        if pvals:
            ax.text(x[i], ax.get_ylim()[1] if False else None or 0, "", color=GREY)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=13, color=TXT)
    ax.axhline(0, color=GREY, lw=1)


# 1 BTC -10% days: median forward returns
st = B["drop10"]["stats"]
H = ["7", "30", "90", "180", "365"]
LAB = ["7 天", "30 天", "90 天", "180 天", "1 年"]
fig = fig_base("比特币单日暴跌 10% 以上，第二天抄底赚钱吗？", f"2017-08 至 2026-12 共 {st['7']['n']} 次（5 天内连续暴跌只算第一次）· 左：中位收益 · 右：赚钱的概率",
               "数据：币安 BTCUSDT 日线（UTC 收盘价）· 「任意一天」= 同期所有交易日买入的结果")
ax = fig.add_axes([0.06, 0.15, 0.52, 0.68])
style(ax)
grouped(ax, LAB, [st[h]["median"] for h in H], [st[h]["base_median"] for h in H])
ax.set_ylabel("中位收益 (%)", color=TXT, fontsize=13)
legend(ax, loc="lower left")
ax2 = fig.add_axes([0.64, 0.15, 0.32, 0.68])
style(ax2)
x = np.arange(5)
ax2.plot(x, [st[h]["win"] * 100 for h in H], color=RED, lw=3, marker="o", ms=9, label="暴跌后买入")
ax2.plot(x, [st[h]["base_win"] * 100 for h in H], color=GREY, lw=3, marker="o", ms=9, label="任意一天")
for i, h in enumerate(H):
    ax2.text(i, st[h]["win"] * 100 - 3.5, f"{st[h]['win']*100:.0f}%", color=RED, fontsize=12, ha="center")
ax2.axhline(50, color=GREY, lw=1, ls=":")
ax2.set_xticks(x)
ax2.set_xticklabels(LAB, fontsize=12, color=TXT)
ax2.set_ylim(30, 70)
ax2.set_ylabel("赚钱的概率 (%)", color=TXT, fontsize=13)
legend(ax2, loc="upper left")
save(fig, "01_比特币单日暴跌.png")

# 2 BTC events scatter
ev = B["drop10"]["events"]
fig = fig_base("暴跌后持有 1 年：10 次赚、14 次亏，但赚的时候赚很多", "横轴：暴跌日期 · 纵轴：暴跌当天收盘买入、持有 1 年的收益 · 点越大当天跌得越多",
               "数据：币安 BTCUSDT 日线 · 2026 年的两次还不满 1 年，用 90 天收益标出（空心）")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax, axis="both")
import datetime as dt
for d, r1, f30, f90, f365, fur in ev:
    t = dt.date.fromisoformat(d)
    x = t.year + (t.timetuple().tm_yday - 1) / 365
    if f365 is None:
        if f90 is None:
            continue
        ax.scatter(x, f90 * 100, s=-r1 * 3000, facecolors="none", edgecolors=GOLD, lw=2)
        ax.text(x + 0.1, f90 * 100, f"{d}\n90 天 {f90*100:+.0f}%", color=GOLD, fontsize=10.5, va="center")
        continue
    c = GREEN if f365 > 0 else RED
    ax.scatter(x, min(f365, 4) * 100, s=-r1 * 3000, color=c, alpha=0.85)
    if d in ("2017-12-22", "2020-03-12", "2020-09-03", "2022-11-09", "2017-09-14", "2021-09-07"):
        ax.text(x + 0.1, min(f365, 4) * 100, f"{d}  {f365*100:+.0f}%" + ("（图外）" if f365 > 4 else ""), color=TXT, fontsize=10.5, va="center")
ax.axhline(0, color=GREY, lw=1)
ax.set_ylabel("持有 1 年收益 (%)", color=TXT, fontsize=13)
ax.set_ylim(-90, 420)
save(fig, "02_每次暴跌之后.png")

# 3 SPX -4% days
st = S["drop4"]["stats"]
H = ["5", "21", "63", "126", "252"]
LAB = ["1 周", "1 个月", "3 个月", "6 个月", "1 年"]
fig = fig_base("标普 500 单日跌 4% 以上：短期没用，拿 3 个月以上才有优势", f"1950–2026 共 {st['5']['n']} 次（5 个交易日内只算第一次）· 平均收益 · 标注 = 随机对照的 p 值",
               "数据：Yahoo Finance ^GSPC（价格指数，不含分红）· p = 随机抽同样数量的日子，平均收益不低于暴跌组的比例")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
grouped(ax, LAB, [st[h]["mean"] for h in H], [st[h]["base_mean"] for h in H])
for i, h in enumerate(H):
    p = st[h]["p_upper"]
    ax.text(i, -2.6, f"p = {p:.3f}" if p >= 0.001 else "p < 0.001", color=GOLD if p < 0.05 else GREY, fontsize=12.5, ha="center", weight="bold" if p < 0.05 else None)
ax.set_ylim(-3.5, 23)
ax.set_ylabel("平均收益 (%)", color=TXT, fontsize=13)
legend(ax, loc="upper left")
save(fig, "03_标普暴跌.png")

# 4 SPX drawdown crossings
fig = fig_base("「跌 20% 进入熊市就抄底」：之后还会再跌多少？", "标普 500 从历史最高点回撤首次达到 10% / 20% / 30% / 40% 那天买入（每轮只算一次）",
               "数据：Yahoo Finance ^GSPC 1950–2026 · 「之后还跌」= 回到前高之前的最低点 · 「回本」= 回到前高需要的交易日")
lv = ["-0.1", "-0.2", "-0.3", "-0.4"]
names = ["跌 10%", "跌 20%", "跌 30%", "跌 40%"]
for k, (title, fn, col) in enumerate([("持有 1 年的中位收益", lambda e: e[2], GREEN), ("买入后中位还要再跌", lambda e: e[3], RED), ("回到前高的中位时间（年）", lambda e: (e[4] or np.nan) / 252, GOLD)]):
    ax = fig.add_axes([0.05 + k * 0.32, 0.19, 0.27, 0.62])
    style(ax)
    vals, ns = [], []
    for l in lv:
        e = [x for x in S["dd"][l]["events"] if x[1] is not None]
        v = [fn(x) for x in e if fn(x) is not None and not (isinstance(fn(x), float) and np.isnan(fn(x)))]
        vals.append(np.median(v)); ns.append(len(v))
    ax.bar(range(4), [v * (100 if k < 2 else 1) for v in vals], color=col, width=0.6)
    for i, v in enumerate(vals):
        s = f"{v*100:+.0f}%" if k < 2 else f"{v:.1f} 年"
        yv = v * (100 if k < 2 else 1)
        ax.text(i, yv + (1 if yv >= 0 else -1) * (0.6 if k < 2 else 0.08), s, color="white", fontsize=13, weight="bold", ha="center", va="bottom" if yv >= 0 else "top")
    ax.set_xticks(range(4))
    ax.set_xticklabels([f"{n}\n{c} 次" for n, c in zip(names, ns)], fontsize=12, color=TXT)
    ax.margins(y=0.15)
    ax.set_title(title, color="white", fontsize=15, weight="bold", loc="left", pad=12)
    ax.axhline(0, color=GREY, lw=1)
save(fig, "04_标普回撤买入.png")

# 5 BTC drawdown crossings
fig = fig_base("比特币从最高点跌 60%、67%、75% 时买入：样本只有两轮", "每轮熊市首次跌破该比例的那一天（币安数据从 2017 年起，所以只有 2018 和 2022 两轮）",
               "数据：币安 BTCUSDT 日线 · 这一轮（2025-10 高点 124,659 美元）在 2026-12-04 首次跌破 60%")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
rows = []
for l, nm in [("-0.6", "跌 60%"), ("-0.67", "跌 67%"), ("-0.75", "跌 75%")]:
    for e in B["dd"][l]:
        if e["f365"] is None:
            continue
        rows.append((nm, e["d"][:7], e["f365"], e["further"]))
x = np.arange(len(rows))
ax.bar(x - 0.2, [r[2] * 100 for r in rows], width=0.38, color=GREEN, label="持有 1 年收益")
ax.bar(x + 0.2, [r[3] * 100 for r in rows], width=0.38, color=RED, label="买入后最多还要再跌")
for i, r in enumerate(rows):
    ax.text(i - 0.2, r[2] * 100 + (2 if r[2] >= 0 else -2), f"{r[2]*100:+.0f}%", color="white", fontsize=12, ha="center", va="bottom" if r[2] >= 0 else "top")
    ax.text(i + 0.2, r[3] * 100 - 2, f"{r[3]*100:.0f}%", color="white", fontsize=12, ha="center", va="top")
ax.set_xticks(x)
ax.set_xticklabels([f"{r[0]}\n{r[1]}" for r in rows], fontsize=12.5, color=TXT)
ax.axhline(0, color=GREY, lw=1)
ax.set_ylim(-80, 150)
legend(ax, loc="upper left")
save(fig, "05_比特币回撤买入.png")
print("ok")
