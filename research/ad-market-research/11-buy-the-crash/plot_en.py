"""English figures for study 11 (buying the crash) — LinkedIn / X. Reads data/btc.json and data/spx.json."""
import json
import sys

import numpy as np

sys.path.insert(0, "../common")
from zh_style import *  # noqa
import zh_style
plt.rcParams["font.family"] = "DejaVu Sans"
zh_style.WM = "AD Market Research · discord.gg/ad-market-research"
_save = save
save = lambda fig, name: _save(fig, name, folder="figures_en")

B = json.load(open("data/btc.json"))
S = json.load(open("data/spx.json"))


def grouped(ax, labels, ev, base, pvals=None, fmt="{:+.1f}%"):
    x = np.arange(len(labels))
    ax.bar(x - 0.2, np.array(ev) * 100, width=0.38, color=RED, label="Bought after the crash")
    ax.bar(x + 0.2, np.array(base) * 100, width=0.38, color=GREY, label="Bought on any day")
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
LAB = ["7 days", "30 days", "90 days", "180 days", "1 year"]
fig = fig_base("Bitcoin fell 10%+ in a day. Did buying the close pay off?", f"Aug 2017 – Dec 2026, {st['7']['n']} events (repeat drops within 5 days count once) · Left: median return · Right: share of wins",
               "Data: Binance BTCUSDT daily (UTC close) · \"Any day\" = buying on every day in the same period")
ax = fig.add_axes([0.06, 0.15, 0.52, 0.68])
style(ax)
grouped(ax, LAB, [st[h]["median"] for h in H], [st[h]["base_median"] for h in H])
ax.set_ylabel("Median return (%)", color=TXT, fontsize=13)
legend(ax, loc="lower left")
ax2 = fig.add_axes([0.64, 0.15, 0.32, 0.68])
style(ax2)
x = np.arange(5)
ax2.plot(x, [st[h]["win"] * 100 for h in H], color=RED, lw=3, marker="o", ms=9, label="After the crash")
ax2.plot(x, [st[h]["base_win"] * 100 for h in H], color=GREY, lw=3, marker="o", ms=9, label="Any day")
for i, h in enumerate(H):
    ax2.text(i, st[h]["win"] * 100 - 3.5, f"{st[h]['win']*100:.0f}%", color=RED, fontsize=12, ha="center")
ax2.axhline(50, color=GREY, lw=1, ls=":")
ax2.set_xticks(x)
ax2.set_xticklabels(LAB, fontsize=12, color=TXT)
ax2.set_ylim(30, 70)
ax2.set_ylabel("Win rate (%)", color=TXT, fontsize=13)
legend(ax2, loc="upper left")
save(fig, "01_btc_10pct_drops.png")

# 2 BTC events scatter
ev = B["drop10"]["events"]
fig = fig_base("Holding 1 year after a crash: 10 wins, 14 losses, but the wins were huge", "x: crash date · y: 1-year return from that day's close · bigger dot = bigger drop",
               "Data: Binance BTCUSDT daily · 2026 events don't have a full year yet; the one with 90 days of data is shown hollow (90-day return)")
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
        ax.text(x + 0.1, f90 * 100, f"{d}\n90d {f90*100:+.0f}%", color=GOLD, fontsize=10.5, va="center")
        continue
    c = GREEN if f365 > 0 else RED
    ax.scatter(x, min(f365, 4) * 100, s=-r1 * 3000, color=c, alpha=0.85)
    if d in ("2017-12-22", "2020-03-12", "2020-09-03", "2022-11-09", "2017-09-14", "2021-09-07"):
        yy = min(f365, 4) * 100 - (28 if d == "2020-09-03" else 0)
        ax.text(x + 0.1, yy, f"{d}  {f365*100:+.0f}%" + (" (off chart)" if f365 > 4 else ""), color=TXT, fontsize=10.5, va="center")
ax.axhline(0, color=GREY, lw=1)
ax.set_ylabel("1-year return (%)", color=TXT, fontsize=13)
ax.set_ylim(-90, 420)
save(fig, "02_btc_each_crash.png")

# 3 SPX -4% days
st = S["drop4"]["stats"]
H = ["5", "21", "63", "126", "252"]
LAB = ["1 week", "1 month", "3 months", "6 months", "1 year"]
fig = fig_base("S&P 500 down 4%+ in a day: no short-term edge, but a real one after 3+ months", f"1950–2026, {st['5']['n']} events (repeats within 5 trading days count once) · Mean return · Labels = p-value vs random days",
               "Data: Yahoo Finance ^GSPC (price index, no dividends) · p = share of random same-size samples whose mean is at least the crash group's")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
grouped(ax, LAB, [st[h]["mean"] for h in H], [st[h]["base_mean"] for h in H])
for i, h in enumerate(H):
    p = st[h]["p_upper"]
    ax.text(i, -2.6, f"p = {p:.3f}" if p >= 0.001 else "p < 0.001", color=GOLD if p < 0.05 else GREY, fontsize=12.5, ha="center", weight="bold" if p < 0.05 else None)
ax.set_ylim(-3.5, 23)
ax.set_ylabel("Mean return (%)", color=TXT, fontsize=13)
legend(ax, loc="upper left")
save(fig, "03_spx_4pct_drops.png")

# 4 SPX drawdown crossings
fig = fig_base("\"Buy when it's down 20%\": how much further can it fall?", "Buying the S&P 500 the first day it is 10% / 20% / 30% / 40% below its all-time high (once per cycle)",
               "Data: Yahoo Finance ^GSPC 1950–2026 · Further drop = lowest point before the old high is regained · Recovery = time to regain the old high")
lv = ["-0.1", "-0.2", "-0.3", "-0.4"]
names = ["−10%", "−20%", "−30%", "−40%"]
for k, (title, fn, col) in enumerate([("Median 1-year return", lambda e: e[2], GREEN), ("Median further drop", lambda e: e[3], RED), ("Median years to recover", lambda e: (e[4] or np.nan) / 252, GOLD)]):
    ax = fig.add_axes([0.05 + k * 0.32, 0.19, 0.27, 0.62])
    style(ax)
    vals, ns = [], []
    for l in lv:
        e = [x for x in S["dd"][l]["events"] if x[1] is not None]
        v = [fn(x) for x in e if fn(x) is not None and not (isinstance(fn(x), float) and np.isnan(fn(x)))]
        vals.append(np.median(v)); ns.append(len(v))
    ax.bar(range(4), [v * (100 if k < 2 else 1) for v in vals], color=col, width=0.6)
    for i, v in enumerate(vals):
        s = f"{v*100:+.0f}%" if k < 2 else f"{v:.1f} y"
        yv = v * (100 if k < 2 else 1)
        ax.text(i, yv + (1 if yv >= 0 else -1) * (0.6 if k < 2 else 0.08), s, color="white", fontsize=13, weight="bold", ha="center", va="bottom" if yv >= 0 else "top")
    ax.set_xticks(range(4))
    ax.set_xticklabels([f"{n}\nn = {c}" for n, c in zip(names, ns)], fontsize=12, color=TXT)
    ax.margins(y=0.15)
    ax.set_title(title, color="white", fontsize=15, weight="bold", loc="left", pad=12)
    ax.axhline(0, color=GREY, lw=1)
save(fig, "04_spx_drawdown_buys.png")

# 5 BTC drawdown crossings
fig = fig_base("Buying Bitcoin 60%, 67%, 75% below its high: only two cycles to learn from", "First day each bear market crossed the level (Binance data starts in 2017, so only 2018 and 2022)",
               "Data: Binance BTCUSDT daily · This cycle (Oct 2025 high close $124,659) first closed 60% below on 2026-12-04")
ax = fig.add_axes([0.07, 0.15, 0.86, 0.68])
style(ax)
rows = []
for l, nm in [("-0.6", "−60%"), ("-0.67", "−67%"), ("-0.75", "−75%")]:
    for e in B["dd"][l]:
        if e["f365"] is None:
            continue
        rows.append((nm, e["d"][:7], e["f365"], e["further"]))
x = np.arange(len(rows))
ax.bar(x - 0.2, [r[2] * 100 for r in rows], width=0.38, color=GREEN, label="1-year return")
ax.bar(x + 0.2, [r[3] * 100 for r in rows], width=0.38, color=RED, label="Further drop after buying")
for i, r in enumerate(rows):
    ax.text(i - 0.2, r[2] * 100 + (2 if r[2] >= 0 else -2), f"{r[2]*100:+.0f}%", color="white", fontsize=12, ha="center", va="bottom" if r[2] >= 0 else "top")
    ax.text(i + 0.2, r[3] * 100 - 2, f"{r[3]*100:.0f}%", color="white", fontsize=12, ha="center", va="top")
ax.set_xticks(x)
ax.set_xticklabels([f"{r[0]}\n{r[1]}" for r in rows], fontsize=12.5, color=TXT)
ax.axhline(0, color=GREY, lw=1)
ax.set_ylim(-80, 150)
legend(ax, loc="upper left")
save(fig, "05_btc_drawdown_buys.png")
print("ok")
