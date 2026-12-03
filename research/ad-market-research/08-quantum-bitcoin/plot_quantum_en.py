"""English figures for the quantum-threat-to-Bitcoin study (LinkedIn / X)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False
BG, GRID_C, TXT, GREY = "#131722", "#2a2e39", "#d1d4dc", "#8f96a3"
RED, BLUE, GOLD, GREEN, PURPLE = "#ef5350", "#42a5f5", "#f5c542", "#26a69a", "#9b7bff"
WM = "Adrian Zhang · AD Market Research"
os.makedirs("figures_en", exist_ok=True)
d = json.load(open("data/event_study.json"))
L = d["literature_resource_estimates"]


def fig_base(title, subtitle, src):
    fig = plt.figure(figsize=(16, 9), dpi=110)
    fig.patch.set_facecolor(BG)
    fig.text(0.04, 0.945, title, color="white", fontsize=23, weight="bold")
    fig.text(0.04, 0.905, subtitle, color=GREY, fontsize=13)
    fig.text(0.04, 0.03, src, color=GREY, fontsize=10.5, va="bottom")
    fig.text(0.96, 0.065, WM, color="white", alpha=0.55, fontsize=13, ha="right", va="bottom")
    return fig


def style(ax, axis="y"):
    ax.set_facecolor(BG)
    for s in ax.spines.values():
        s.set_color(GRID_C)
    ax.tick_params(colors=TXT, labelsize=12)
    ax.grid(color=GRID_C, linewidth=0.6, axis=axis)
    ax.set_axisbelow(True)


def save(fig, name):
    fig.savefig(f"figures_en/{name}", facecolor=BG, dpi=110)
    plt.close(fig)


def fmt(v):
    if v >= 1e9: return f"{v/1e9:g} 亿×10"
    if v >= 1e8: return f"{v/1e8:g} 亿"
    if v >= 1e4: return f"{v/1e4:g} 万"
    return f"{v:g}"


# 1 ---- required physical qubits falling vs hardware rising
fig = fig_base("The bar to break Bitcoin is falling. The machines are growing.",
               "Red / yellow: physical qubits papers estimate are needed  ·  Blue: largest qubit arrays actually built  ·  log scale",
               "Sources: Gidney & Ekerå 2019; Webber et al. 2022; Gidney 2025; Google Quantum AI 2026; Cain, Xu et al. (Caltech/Oratomic) 2026; company announcements")
ax = fig.add_axes([0.07, 0.13, 0.86, 0.71])
style(ax, axis="both")
ax.set_yscale("log")
r = np.array([[a, b] for a, b, _ in L["rsa2048_physical_qubits"]])
e = np.array([[a, b] for a, b, _ in L["ecc256_physical_qubits"]])
h = np.array([[a, b] for a, b, _ in L["largest_physical_arrays"]])
ax.plot(r[:, 0], r[:, 1], color=GOLD, lw=3, marker="o", ms=10, label="Break RSA-2048 (banks, the web)")
ax.plot(e[:, 0], e[:, 1], color=RED, lw=3, marker="o", ms=10, label="Break ECC-256 (Bitcoin signatures)")
ax.plot(h[:, 0], h[:, 1], color=BLUE, lw=3, marker="s", ms=10, label="Largest qubit array built")
ann = [(2012, 1e9, "2012 estimate\n~1 billion", 0, 1.6), (2019, 2e7, "Gidney & Ekerå 2019\n20M, 8 hours", 0.3, 2.2),
       (2025, 1e6, "Gidney 2025\n<1M, <1 week", -2.2, 0.35), (2022, 1.3e7, "Webber 2022\n13M, 1 day", 0.3, 3.2),
       (2026.25, 5e5, "Google 2026\n<500k, minutes", 0.25, 2.2), (2026.26, 2.6e4, "Caltech/Oratomic 2026\n~26k, ~10 days", -2.7, 3.4),
       (2019, 53, "Google Sycamore\n53", 0.2, 3), (2021.9, 127, "IBM Eagle\n127", 0.2, 3), (2023.9, 1000, "IBM / Atom\n>1,000", 0.2, 3),
       (2025.7, 6100, "Caltech atom array\n6,100", -3.5, 2.4)]
for x, y, t, dx, fy in ann:
    ax.annotate(t, (x, y), xytext=(x + dx, y * fy), color=TXT, fontsize=11.5,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
ax.fill_between([2025.5, 2027], 6100, 2.6e4, color=RED, alpha=0.12)
ax.text(2026.95, 1.25e4, "gap\n~4x", color=RED, fontsize=14, weight="bold", ha="right", va="center")
ax.set_xlim(2011, 2028)
ax.set_ylim(20, 5e9)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: {1e2: "100", 1e3: "1k", 1e4: "10k", 1e5: "100k", 1e6: "1M", 1e7: "10M", 1e8: "100M", 1e9: "1B"}.get(v, "")))
ax.set_ylabel("Physical qubits", color=TXT, fontsize=13)
ax.legend(facecolor=BG, edgecolor=GRID_C, labelcolor=TXT, fontsize=12.5, loc="upper right")
save(fig, "01_threshold_vs_hardware.png")

# 2 ---- logical qubits: need vs have
fig = fig_base("In error-corrected (logical) qubits, the gap is still ~12x",
               "A logical qubit is built from many physical qubits with error correction  ·  it is what Shor's algorithm actually needs",
               "Sources: Roetteler et al. 2017 (ASIACRYPT); Google Quantum AI 2026; Microsoft/Quantinuum 2024; Atom Computing/Microsoft 2024; QuEra 2026 (Nature); IBM/UChicago 2026")
ax = fig.add_axes([0.07, 0.18, 0.86, 0.66])
style(ax)
items = [("Roetteler 2017\nestimate", 2330, RED), ("Google 2026\nestimate", 1200, RED),
         ("Microsoft +\nQuantinuum 2024", 12, BLUE), ("Atom +\nMicrosoft 2024", 24, BLUE), ("IBM 2026", 70, BLUE), ("QuEra 2026\n(record)", 96, BLUE)]
x = np.arange(len(items))
ax.bar(x, [v for _, v, _ in items], color=[c for _, _, c in items], width=0.6)
for i, (_, v, c) in enumerate(items):
    ax.text(i, v + 40, f"{v:,}", color="white", fontsize=16, weight="bold", ha="center")
ax.set_xticks(x)
ax.set_xticklabels([t for t, _, _ in items], fontsize=12.5, color=TXT)
ax.axvline(1.5, color=GREY, lw=1, ls=":")
ax.text(0.5, 2550, "Needed to break Bitcoin", color=RED, fontsize=15, weight="bold", ha="center")
ax.text(3.5, 2550, "Demonstrated so far", color=BLUE, fontsize=15, weight="bold", ha="center")
ax.annotate("", xy=(5, 260), xytext=(5, 1150), arrowprops=dict(arrowstyle="<->", color=GOLD, lw=2))
ax.plot([1, 5], [1200, 1200], color=GOLD, lw=1, ls="--")
ax.text(5.15, 600, "~12x", color=GOLD, fontsize=16, weight="bold", va="center")
ax.set_ylim(0, 2800)
ax.set_ylabel("Logical qubits", color=TXT, fontsize=13)
save(fig, "02_logical_gap.png")

# 3 ---- which BTC is exposed
X = d["exposed_btc"]
tot, exp_, p2pk = X["total_supply_approx"], X["exposed_total"], X["of_which_p2pk"]
fig = fig_base("The coins at risk: ~6.9M BTC with exposed public keys",
               "~20M BTC in circulation  ·  once a public key is on-chain, a quantum computer can take its time",
               "Sources: Google Quantum AI 2026 whitepaper (via CoinDesk, CryptoSlate); Deloitte, Quantum computers and the Bitcoin blockchain")
ax = fig.add_axes([0.05, 0.12, 0.5, 0.74])
ax.set_facecolor(BG)
vals = [p2pk, exp_ - p2pk, tot - exp_]
cols = [RED, "#ff9e80", "#3a4150"]
w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops=dict(width=0.38, edgecolor=BG, linewidth=3))
ax.text(0, 0.08, "6.9M", color="white", fontsize=34, weight="bold", ha="center")
ax.text(0, -0.17, "~1/3 of supply", color=TXT, fontsize=16, ha="center")
y = 0.78
for c, big, txt in [(RED, "1.7M BTC", "Early P2PK outputs (public key written on-chain)\nmostly Satoshi-era coins, likely lost"),
                    ("#ff9e80", "~5.2M BTC", "Reused addresses, Taproot outputs, etc.\nkey revealed by spending or by design"),
                    ("#3a4150", "~13M BTC", "Modern addresses never spent from\nkey hidden behind a hash: safe at rest")]:
    fig.text(0.58, y, "■", color=c, fontsize=26, va="center")
    fig.text(0.62, y + 0.025, big, color="white", fontsize=22, weight="bold", va="center")
    fig.text(0.62, y - 0.05, txt, color=TXT, fontsize=13, va="center", linespacing=1.5)
    y -= 0.22
fig.text(0.58, 0.13, "Also: every spend reveals the key in the mempool for minutes.\nGoogle says a future machine could break it within one block.", color=GOLD, fontsize=12.5, linespacing=1.5)
save(fig, "03_exposed_btc.png")

# 4 ---- event study bars
ev = d["events"]
S = d["summary"]
fig = fig_base("7 quantum scare headlines. What did Bitcoin do?",
               "Bars: BTC return on the news day (prior close → close) and over the next 30 days  ·  dashed: average of any day / any 30 days since 2019",
               "Data: Binance BTCUSDT daily, UTC  ·  event date = first public release")
for k, (key, xpos, title, base, ylim, lx, ly) in enumerate([("r1", 0.06, "News day", S["1"]["all_days_mean"], (-9, 7), 0.55, -1.3),
                                                     ("r30", 0.54, "Next 30 days", S["30"]["all_days_mean"], (-16, 22), 1.55, 2.0)]):
    ax = fig.add_axes([xpos, 0.2, 0.41, 0.62])
    style(ax)
    v = np.array([e[key] for e in ev])
    ax.bar(np.arange(len(v)), v, color=[GREEN if x > 0 else RED for x in v], width=0.65)
    ax.axhline(base, color=GOLD, ls="--", lw=2)
    ax.axhline(v.mean(), color=PURPLE, lw=2.5)
    ax.text(6.4, base, f" normal\n {base:+.2f}%", color=GOLD, fontsize=12, va="center")
    ax.text(lx, v.mean() + ly, f"7-event avg {v.mean():+.2f}%", color=PURPLE, fontsize=13, weight="bold", va="center")
    for i, x in enumerate(v):
        ax.text(i, x + (0.4 if x > 0 else -0.4) * (ylim[1] - ylim[0]) / 16, f"{x:+.1f}", color="white", fontsize=11, ha="center", va="bottom" if x > 0 else "top")
    ax.set_xticks(np.arange(len(v)))
    ax.set_xticklabels([e["d"][:7] for e in ev], fontsize=10.5, color=TXT, rotation=35)
    ax.set_title(title, color="white", fontsize=16, weight="bold", loc="left")
    ax.set_ylim(*ylim)
    ax.axhline(0, color=GREY, lw=1)
fig.text(0.06, 0.105, "News day: down 3 of 7, avg -0.87% (a random 7 days do this badly ~19% of the time). 30 days: down 4 of 7, avg +0.54% (~30%). Neither is significant.",
         color=TXT, fontsize=12.5)
save(fig, "04_event_returns.png")

# 5 ---- paths
P = d["paths_from_day_minus5_to_plus30"]
fig = fig_base("Stack all 7 and there is no common 'quantum panic' pattern",
               "Thin lines: cumulative BTC return from day -5 to +30 (0 = close before the news)  ·  thick: 7-event average  ·  red: this time (Dec 3, intraday)",
               "Data: Binance BTCUSDT daily")
ax = fig.add_axes([0.07, 0.13, 0.8, 0.71])
style(ax, axis="both")
xs = np.arange(-5, 31)
M = np.array([P[k] for k in P])
names = {e["d"]: e["n"] for e in ev}
short = {"2019-10-23": "Sycamore", "2022-01-25": "Webber paper", "2024-12-09": "Google Willow", "2025-02-19": "MS Majorana",
         "2025-05-23": "Gidney RSA", "2026-03-31": "Google ECDLP", "2026-04-07": "Cloudflare plan"}
ys, last = {}, None
for k in sorted(P, key=lambda k: P[k][-1]):
    y = P[k][-1] if last is None else max(P[k][-1], last + 1.6)
    ys[k] = last = y
for k, row in zip(P, M):
    ax.plot(xs, row, color=GREY, lw=1.3, alpha=0.7)
    ax.text(30.5, ys[k], f"{k[:7]} {short[k]}", color=GREY, fontsize=10, va="center", clip_on=False)
ax.plot(xs, M.mean(0), color=PURPLE, lw=4)
cur = d["current_2026_12_03_partial"]["path_day_minus5_to_0"]
ax.plot(np.arange(-5, 1), cur, color=RED, lw=4, marker="o")
ax.text(-3.2, -6.5, f"This time {cur[-1]:+.1f}%", color=RED, fontsize=15, weight="bold", bbox=dict(facecolor=BG, edgecolor=RED, boxstyle="round,pad=0.3"))
ax.axvline(0, color=GOLD, lw=1.5, ls=":")
ax.text(0.3, 20.5, "news day", color=GOLD, fontsize=12)
ax.axhline(0, color=GREY, lw=1)
ax.set_xlabel("Days from the news", color=TXT, fontsize=13)
ax.set_ylabel("Cumulative return (%)", color=TXT, fontsize=13)
ax.set_xlim(-5.5, 30.2)
ax.set_ylim(-20, 23)
save(fig, "05_event_paths.png")
print("ok")
