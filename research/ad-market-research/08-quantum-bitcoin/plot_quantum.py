"""Figures for the quantum-threat-to-Bitcoin study (Chinese, Zhihu)."""
import json, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False
BG, GRID_C, TXT, GREY = "#131722", "#2a2e39", "#d1d4dc", "#8f96a3"
RED, BLUE, GOLD, GREEN, PURPLE = "#ef5350", "#42a5f5", "#f5c542", "#26a69a", "#9b7bff"
WM = "Discord 搜「交易俱乐部」 · discord.gg/ad-market-research"
os.makedirs("figures", exist_ok=True)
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
    fig.savefig(f"figures/{name}", facecolor=BG, dpi=110)
    plt.close(fig)


def fmt(v):
    if v >= 1e9: return f"{v/1e9:g} 亿×10"
    if v >= 1e8: return f"{v/1e8:g} 亿"
    if v >= 1e4: return f"{v/1e4:g} 万"
    return f"{v:g}"


# 1 ---- required physical qubits falling vs hardware rising
fig = fig_base("破解门槛在快速下降，机器在快速变大",
               "红/橙：论文估计的「破解所需物理量子比特数」 · 蓝：已建成的最大量子比特阵列 · 对数坐标",
               "来源：Gidney & Ekerå 2019；Webber 等 2022；Gidney 2025；Google Quantum AI 2026；Cain、Xu 等（Caltech/Oratomic）2026；各公司公开发布")
ax = fig.add_axes([0.07, 0.13, 0.86, 0.71])
style(ax, axis="both")
ax.set_yscale("log")
r = np.array([[a, b] for a, b, _ in L["rsa2048_physical_qubits"]])
e = np.array([[a, b] for a, b, _ in L["ecc256_physical_qubits"]])
h = np.array([[a, b] for a, b, _ in L["largest_physical_arrays"]])
ax.plot(r[:, 0], r[:, 1], color=GOLD, lw=3, marker="o", ms=10, label="破解 RSA-2048（银行、网站常用）")
ax.plot(e[:, 0], e[:, 1], color=RED, lw=3, marker="o", ms=10, label="破解 ECC-256（比特币签名）")
ax.plot(h[:, 0], h[:, 1], color=BLUE, lw=3, marker="s", ms=10, label="已建成的最大量子比特阵列")
ann = [(2012, 1e9, "2012 年估计\n约 10 亿", 0, 1.6), (2019, 2e7, "Gidney & Ekerå 2019\n2000 万，8 小时", 0.3, 2.2),
       (2025, 1e6, "Gidney 2025\n< 100 万，< 1 周", -2.2, 0.35), (2022, 1.3e7, "Webber 2022\n1300 万，1 天", 0.3, 3.2),
       (2026.25, 5e5, "Google 2026\n< 50 万，几分钟", 0.25, 2.2), (2026.26, 2.6e4, "Caltech/Oratomic 2026\n约 2.6 万，约 10 天", -2.7, 3.4),
       (2019, 53, "Google Sycamore\n53", 0.2, 3), (2021.9, 127, "IBM Eagle\n127", 0.2, 3), (2023.9, 1000, "IBM / Atom\n> 1000", 0.2, 3),
       (2025.7, 6100, "Caltech 原子阵列\n6100", -3.5, 2.4)]
for x, y, t, dx, fy in ann:
    ax.annotate(t, (x, y), xytext=(x + dx, y * fy), color=TXT, fontsize=11.5,
                arrowprops=dict(arrowstyle="-", color=GREY, lw=0.8))
ax.fill_between([2025.5, 2027], 6100, 2.6e4, color=RED, alpha=0.12)
ax.text(2026.95, 1.25e4, "差距\n约 4 倍", color=RED, fontsize=14, weight="bold", ha="right", va="center")
ax.set_xlim(2011, 2028)
ax.set_ylim(20, 5e9)
ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: {1e2: "100", 1e3: "1000", 1e4: "1 万", 1e5: "10 万", 1e6: "100 万", 1e7: "1000 万", 1e8: "1 亿", 1e9: "10 亿"}.get(v, "")))
ax.set_ylabel("物理量子比特数", color=TXT, fontsize=13)
ax.legend(facecolor=BG, edgecolor=GRID_C, labelcolor=TXT, fontsize=12.5, loc="upper right")
save(fig, "01_门槛与机器.png")

# 2 ---- logical qubits: need vs have
fig = fig_base("用「逻辑比特」算，差距还有 12 倍",
               "逻辑比特 = 经过纠错、能可靠计算的量子比特 · 柱子越高越接近能破解比特币",
               "来源：Roetteler 等 2017（ASIACRYPT）；Google Quantum AI 2026 白皮书；Microsoft/Quantinuum 2024；Atom Computing/Microsoft 2024；QuEra 2026（Nature）；IBM/芝加哥大学 2026")
ax = fig.add_axes([0.07, 0.18, 0.86, 0.66])
style(ax)
items = [("Roetteler 2017\n估计需要", 2330, RED), ("Google 2026\n估计需要", 1200, RED),
         ("Microsoft +\nQuantinuum 2024", 12, BLUE), ("Atom +\nMicrosoft 2024", 24, BLUE), ("IBM 2026", 70, BLUE), ("QuEra 2026\n（目前最多）", 96, BLUE)]
x = np.arange(len(items))
ax.bar(x, [v for _, v, _ in items], color=[c for _, _, c in items], width=0.6)
for i, (_, v, c) in enumerate(items):
    ax.text(i, v + 40, f"{v:,}", color="white", fontsize=16, weight="bold", ha="center")
ax.set_xticks(x)
ax.set_xticklabels([t for t, _, _ in items], fontsize=12.5, color=TXT)
ax.axvline(1.5, color=GREY, lw=1, ls=":")
ax.text(0.5, 2550, "破解比特币需要", color=RED, fontsize=15, weight="bold", ha="center")
ax.text(3.5, 2550, "目前做到的", color=BLUE, fontsize=15, weight="bold", ha="center")
ax.annotate("", xy=(5, 260), xytext=(5, 1150), arrowprops=dict(arrowstyle="<->", color=GOLD, lw=2))
ax.plot([1, 5], [1200, 1200], color=GOLD, lw=1, ls="--")
ax.text(5.15, 600, "约 12 倍", color=GOLD, fontsize=16, weight="bold", va="center")
ax.set_ylim(0, 2800)
ax.set_ylabel("逻辑量子比特数", color=TXT, fontsize=13)
save(fig, "02_逻辑比特差距.png")

# 3 ---- which BTC is exposed
X = d["exposed_btc"]
tot, exp_, p2pk = X["total_supply_approx"], X["exposed_total"], X["of_which_p2pk"]
fig = fig_base("真正危险的，是公钥已经暴露的那 690 万枚",
               "比特币总量约 2000 万枚 · 公钥一旦上链，量子计算机就可以「慢慢算」私钥",
               "来源：Google Quantum AI 2026 白皮书（经 CoinDesk、CryptoSlate 报道）；Deloitte「Quantum computers and the Bitcoin blockchain」")
ax = fig.add_axes([0.05, 0.12, 0.5, 0.74])
ax.set_facecolor(BG)
vals = [p2pk, exp_ - p2pk, tot - exp_]
cols = [RED, "#ff9e80", "#3a4150"]
w, _ = ax.pie(vals, colors=cols, startangle=90, counterclock=False, wedgeprops=dict(width=0.38, edgecolor=BG, linewidth=3))
ax.text(0, 0.08, "690 万", color="white", fontsize=34, weight="bold", ha="center")
ax.text(0, -0.17, "约占总量 1/3", color=TXT, fontsize=16, ha="center")
y = 0.78
for c, big, txt in [(RED, "170 万枚", "早期 P2PK 地址（公钥直接写在链上）\n大部分是中本聪时代的币，很可能早已丢失"),
                    ("#ff9e80", "约 520 万枚", "重复使用的地址、Taproot 地址等\n公钥在花费或默认设计中已经暴露"),
                    ("#3a4150", "约 1300 万枚", "现代地址、且从没花费过\n公钥藏在哈希后面，静止时基本安全")]:
    fig.text(0.58, y, "■", color=c, fontsize=26, va="center")
    fig.text(0.62, y + 0.025, big, color="white", fontsize=22, weight="bold", va="center")
    fig.text(0.62, y - 0.05, txt, color=TXT, fontsize=13, va="center", linespacing=1.5)
    y -= 0.22
fig.text(0.58, 0.13, "另外：每次转账时公钥会在内存池里暴露几分钟。\nGoogle 估计未来的量子计算机可能在一个区块时间内完成破解。", color=GOLD, fontsize=12.5, linespacing=1.5)
save(fig, "03_哪些币危险.png")

# 4 ---- event study bars
ev = d["events"]
S = d["summary"]
fig = fig_base("过去 7 次「量子威胁」新闻，比特币怎么走？",
               "每根柱子：新闻当天（前一天收盘 → 当天收盘）和之后 30 天的涨跌 · 虚线：2019 年以来任意一天 / 任意 30 天的平均",
               "数据：币安 BTCUSDT 日线，UTC · 事件日期按新闻 / 论文首次公开日")
for k, (key, xpos, title, base, ylim, lx, ly) in enumerate([("r1", 0.06, "新闻当天", S["1"]["all_days_mean"], (-9, 7), 0.55, -1.3),
                                                     ("r30", 0.54, "之后 30 天", S["30"]["all_days_mean"], (-16, 22), 1.55, 2.0)]):
    ax = fig.add_axes([xpos, 0.2, 0.41, 0.62])
    style(ax)
    v = np.array([e[key] for e in ev])
    ax.bar(np.arange(len(v)), v, color=[GREEN if x > 0 else RED for x in v], width=0.65)
    ax.axhline(base, color=GOLD, ls="--", lw=2)
    ax.axhline(v.mean(), color=PURPLE, lw=2.5)
    ax.text(6.4, base, f" 平时\n {base:+.2f}%", color=GOLD, fontsize=12, va="center")
    ax.text(lx, v.mean() + ly, f"7 次平均 {v.mean():+.2f}%", color=PURPLE, fontsize=13, weight="bold", va="center")
    for i, x in enumerate(v):
        ax.text(i, x + (0.4 if x > 0 else -0.4) * (ylim[1] - ylim[0]) / 16, f"{x:+.1f}", color="white", fontsize=11, ha="center", va="bottom" if x > 0 else "top")
    ax.set_xticks(np.arange(len(v)))
    ax.set_xticklabels([e["d"][:7] for e in ev], fontsize=10.5, color=TXT, rotation=35)
    ax.set_title(title, color="white", fontsize=16, weight="bold", loc="left")
    ax.set_ylim(*ylim)
    ax.axhline(0, color=GREY, lw=1)
fig.text(0.06, 0.105, "新闻当天：7 次里 3 次下跌，平均 -0.87%（随机抽 7 天能这么差的概率约 19%）。30 天：7 次里 4 次下跌，平均 +0.54%（概率约 30%）。都不显著。",
         color=TXT, fontsize=12.5)
save(fig, "04_事件回测.png")

# 5 ---- paths
P = d["paths_from_day_minus5_to_plus30"]
fig = fig_base("把 7 次叠在一起看：没有统一的「量子恐慌」走势",
               "每条细线：一次新闻前 5 天到后 30 天的累计涨跌（以新闻前一天收盘为 0） · 粗线：7 次平均 · 红线：这一次（12 月 3 日，截至发稿）",
               "数据：币安 BTCUSDT 日线")
ax = fig.add_axes([0.07, 0.13, 0.8, 0.71])
style(ax, axis="both")
xs = np.arange(-5, 31)
M = np.array([P[k] for k in P])
names = {e["d"]: e["n"] for e in ev}
short = {"2019-10-23": "Google 量子霸权", "2022-01-25": "Webber 论文", "2024-12-09": "Google Willow", "2025-02-19": "微软 Majorana",
         "2025-05-23": "Gidney RSA", "2026-03-31": "Google ECDLP", "2026-04-07": "Cloudflare 路线图"}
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
ax.text(-3.2, -6.5, f"这一次 {cur[-1]:+.1f}%", color=RED, fontsize=15, weight="bold", bbox=dict(facecolor=BG, edgecolor=RED, boxstyle="round,pad=0.3"))
ax.axvline(0, color=GOLD, lw=1.5, ls=":")
ax.text(0.3, 20.5, "新闻日", color=GOLD, fontsize=12)
ax.axhline(0, color=GREY, lw=1)
ax.set_xlabel("距离新闻的天数", color=TXT, fontsize=13)
ax.set_ylabel("累计涨跌 (%)", color=TXT, fontsize=13)
ax.set_xlim(-5.5, 30.2)
ax.set_ylim(-20, 23)
save(fig, "05_叠加走势.png")
print("ok")
