"""Shared figure style for AD市场研究 (dark background, Chinese labels, Discord watermark)."""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = "Noto Sans CJK SC"
plt.rcParams["axes.unicode_minus"] = False

BG, GRID_C, TXT, GREY = "#131722", "#2a2e39", "#d1d4dc", "#8f96a3"
RED, BLUE, GOLD, GREEN, PURPLE, ORANGE = "#ef5350", "#42a5f5", "#f5c542", "#26a69a", "#9b7bff", "#ff9e80"
WM = "Discord 搜「交易俱乐部」 · discord.gg/ad-market-research"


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


def legend(ax, **kw):
    kw.setdefault("fontsize", 12)
    return ax.legend(facecolor=BG, edgecolor=GRID_C, labelcolor=TXT, **kw)


def save(fig, name, folder="figures"):
    os.makedirs(folder, exist_ok=True)
    fig.savefig(f"{folder}/{name}", facecolor=BG, dpi=110)
    plt.close(fig)


def pct(v, d=1):
    return f"{v * 100:+.{d}f}%"
