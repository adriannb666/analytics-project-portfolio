"""Figures and statistics for study 16 (1 月前 5 天). Reads data/results.json, writes data/stats.json."""
import json
import sys

import numpy as np
from scipy.stats import fisher_exact

sys.path.insert(0, "../common")
from zh_style import *  # noqa

d = json.load(open("data/results.json"))
NAMES = {"SPX": "标普 500", "IXIC": "纳斯达克综指", "BTC": "比特币"}
SRC = "数据：Yahoo Finance 日线收盘价 · 前 5 天 = 上一年最后收盘 → 第 5 个交易日收盘 · 剩下的一年 = 第 5 个交易日收盘 → 年末收盘"


def rows(k):
    return [dict(zip(d["cols"], r)) for r in d[k] if r[2] is not None]


stats = {}
for k in NAMES:
    R = rows(k)
    f5 = np.array([r["f5"] for r in R]); rest = np.array([r["rest"] for r in R])
    jan = np.array([r["jan"] for r in R]); raj = np.array([r["restAfterJan"] for r in R])
    up = f5 > 0; ju = jan > 0
    t = [[int(((rest > 0) & up).sum()), int(((rest <= 0) & up).sum())], [int(((rest > 0) & ~up).sum()), int(((rest <= 0) & ~up).sum())]]
    t2 = [[int(((raj > 0) & ju).sum()), int(((raj <= 0) & ju).sum())], [int(((raj > 0) & ~ju).sum()), int(((raj <= 0) & ~ju).sum())]]
    stats[k] = {
        "years": f"{R[0]['y']}-{R[-1]['y']}", "n": len(R), "base": float((rest > 0).mean()),
        "f5": {"n_up": int(up.sum()), "n_down": int((~up).sum()), "p_up": t[0][0] / sum(t[0]), "p_down": t[1][0] / max(1, sum(t[1])),
               "mean_up": float(rest[up].mean()), "mean_down": float(rest[~up].mean()) if (~up).any() else None, "fisher_p": float(fisher_exact(t, alternative="greater")[1]), "table": t},
        "jan": {"n_up": int(ju.sum()), "n_down": int((~ju).sum()), "p_up": t2[0][0] / sum(t2[0]), "p_down": t2[1][0] / max(1, sum(t2[1])),
                "mean_up": float(raj[ju].mean()), "mean_down": float(raj[~ju].mean()) if (~ju).any() else None, "fisher_p": float(fisher_exact(t2, alternative="greater")[1]), "base": float((raj > 0).mean())},
    }
json.dump(stats, open("data/stats.json", "w"), ensure_ascii=False, indent=1)

# 1 scatter SPX
R = rows("SPX")
f5 = np.array([r["f5"] for r in R]) * 100; rest = np.array([r["rest"] for r in R]) * 100; ys = [r["y"] for r in R]
fig = fig_base("标普 500：1 月前 5 天 vs 剩下的一年（1950–2025）", "每个点是一年 · 右上 / 左下 = 「前 5 天说对了」", SRC)
ax = fig.add_axes([0.08, 0.13, 0.86, 0.72])
style(ax, axis="both")
ok = (f5 > 0) == (rest > 0)
ax.scatter(f5[ok], rest[ok], s=90, color=GREEN, label="方向一致", zorder=3)
ax.scatter(f5[~ok], rest[~ok], s=90, color=RED, label="方向相反", zorder=3)
for x, y_, yr in zip(f5, rest, ys):
    if abs(y_) > 25 or abs(x) > 4.5 or yr in (2022, 2025):
        ax.text(x + 0.12, y_ + 1, str(yr), color=TXT, fontsize=10.5)
ax.axhline(0, color=GREY, lw=1); ax.axvline(0, color=GREY, lw=1)
s = stats["SPX"]["f5"]
tt = s["table"]
ax.text(0.98, 0.95, f"前 5 天上涨：{tt[0][0]} 年涨 / {tt[0][1]} 年跌", transform=ax.transAxes, color=GREEN, fontsize=15, ha="right")
ax.text(0.02, 0.88, f"前 5 天下跌：{tt[1][0]} 年涨 / {tt[1][1]} 年跌", transform=ax.transAxes, color=RED, fontsize=15)
ax.set_xlabel("前 5 个交易日涨跌 (%)", color=TXT, fontsize=13)
ax.set_ylabel("剩下的一年涨跌 (%)", color=TXT, fontsize=13)
legend(ax, loc="lower right")
save(fig, "01_标普散点.png")

# 2 hit rates
fig = fig_base("前 5 天上涨的年份，剩下的一年上涨概率更高，但没想象中那么准", "「剩下的一年」上涨的概率：前 5 天涨 vs 前 5 天跌 vs 所有年份 · p = Fisher 精确检验（单侧）", SRC + " · 比特币用自然日（1 月 1–5 日）")
for k, key in enumerate(NAMES):
    ax = fig.add_axes([0.06 + k * 0.32, 0.17, 0.26, 0.64])
    style(ax)
    s = stats[key]
    v = [s["f5"]["p_up"] * 100, s["f5"]["p_down"] * 100, s["base"] * 100]
    ax.bar(range(3), v, color=[GREEN, RED, GREY], width=0.6)
    for i, x in enumerate(v):
        ax.text(i, x + 1.5, f"{x:.0f}%", color="white", fontsize=15, weight="bold", ha="center")
    ax.set_xticks(range(3))
    ax.set_xticklabels([f"前 5 天涨\n{s['f5']['n_up']} 年", f"前 5 天跌\n{s['f5']['n_down']} 年", f"全部\n{s['n']} 年"], fontsize=12, color=TXT)
    ax.set_ylim(0, 100)
    ax.set_title(f"{NAMES[key]}（{s['years']}）", color="white", fontsize=15, weight="bold", loc="left")
    ax.text(0.5, 0.93, f"p = {s['f5']['fisher_p']:.2f}", transform=ax.transAxes, color=GOLD if s["f5"]["fisher_p"] < 0.05 else GREY, fontsize=14, ha="center")
save(fig, "02_命中率.png")

# 3 January barometer vs first five
fig = fig_base("「1 月定全年」比「前 5 天定全年」更准一些", "标普 500：用前 5 天 / 用整个 1 月判断剩下的时间，上涨概率和平均涨幅", SRC + " · 1 月效应：1 月涨跌 vs 2–12 月涨跌")
s = stats["SPX"]
for k, (title, key, lab) in enumerate([("用前 5 天判断", "f5", ("前 5 天涨", "前 5 天跌")), ("用整个 1 月判断", "jan", ("1 月涨", "1 月跌"))]):
    ax = fig.add_axes([0.07 + k * 0.48, 0.17, 0.4, 0.64])
    style(ax)
    q = s[key]
    p = [q["p_up"] * 100, q["p_down"] * 100]
    m = [q["mean_up"] * 100, q["mean_down"] * 100]
    ax.bar([0, 1], p, color=[GREEN, RED], width=0.55)
    for i in range(2):
        ax.text(i, p[i] + 1.5, f"上涨概率 {p[i]:.0f}%", color="white", fontsize=14, weight="bold", ha="center")
        ax.text(i, p[i] / 2, f"平均\n{m[i]:+.1f}%", color=BG, fontsize=15, weight="bold", ha="center", va="center")
    ax.set_xticks([0, 1])
    ax.set_xticklabels([f"{lab[0]}（{q['n_up']} 年）", f"{lab[1]}（{q['n_down']} 年）"], fontsize=13, color=TXT)
    ax.set_ylim(0, 100)
    ax.set_title(f"{title} · p = {q['fisher_p']:.3f}", color="white", fontsize=15, weight="bold", loc="left")
save(fig, "03_1月效应.png")

# 4 BTC by year
R = rows("BTC") + [dict(zip(d["cols"], r)) for r in d["BTC"] if r[2] is None]
fig = fig_base("比特币：1 月 1–5 日和之后的一年（2015–2026）", "绿 = 前 5 天 · 蓝 = 剩下的一年（对数刻度显示涨跌倍数）· 2026 年只有前 5 天", "数据：Yahoo Finance BTC-USD 日线 · 只有 11 个完整年份，任何结论都很不稳")
ax = fig.add_axes([0.08, 0.15, 0.86, 0.68])
style(ax)
x = np.arange(len(R))
f5v = [r["f5"] * 100 for r in R]
rv = [r["rest"] * 100 if r["rest"] is not None else 0 for r in R]
ax.bar(x - 0.2, f5v, width=0.38, color=GREEN, label="前 5 天")
ax.bar(x + 0.2, np.sign(rv) * np.log10(1 + np.abs(rv) / 100) * 100, width=0.38, color=BLUE, label="剩下的一年（压缩刻度）")
for i, r in enumerate(R):
    ax.text(i - 0.2, f5v[i] + (2 if f5v[i] >= 0 else -2), f"{f5v[i]:+.0f}%", color=GREEN, fontsize=10.5, ha="center", va="bottom" if f5v[i] >= 0 else "top")
    if r["rest"] is not None:
        yv = np.sign(rv[i]) * np.log10(1 + abs(rv[i]) / 100) * 100
        ax.text(i + 0.2, yv + (2 if yv >= 0 else -2), f"{rv[i]:+.0f}%", color=BLUE, fontsize=10.5, ha="center", va="bottom" if yv >= 0 else "top")
ax.set_xticks(x)
ax.set_xticklabels([str(r["y"]) for r in R], fontsize=12, color=TXT)
ax.axhline(0, color=GREY, lw=1)
ax.set_yticks([])
legend(ax, loc="upper left")
save(fig, "04_比特币.png")
print(json.dumps({k: {"f5": v["f5"]["p_up"], "down": v["f5"]["p_down"], "p": v["f5"]["fisher_p"], "jp": v["jan"]["fisher_p"]} for k, v in stats.items()}))
