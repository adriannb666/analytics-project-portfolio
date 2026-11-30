# 07 · Overnight vs intraday: is all of the US stock market's return made while you sleep?

**Question.** Split every trading day of SPY (since 1993) and QQQ (since 1999) into the overnight part (prior close → open, including any dividend) and the intraday part (open → close). Where does the return come from?

## Findings (through 2026-11-27, before trading costs)

| | Overnight only | Intraday only | Buy and hold |
|---|---|---|---|
| SPY, $1 since Feb 1993 | **$26.25** (10.1%/yr) | **$1.15** (0.4%/yr) | $30.30 (10.6%/yr) |
| QQQ, $1 since Mar 1999 | **$36.80** (13.9%/yr) | **$0.41** (−3.2%/yr) | $15.15 (10.3%/yr) |

- **Not a few lucky nights.** SPY's average overnight return is +0.041% (t = 5.6) vs +0.006% intraday (t = 0.6). Trimming the most extreme 1% of days on each side doesn't change this. Overnight beat intraday in 24 of 34 calendar years for SPY, and 23 of 28 for QQQ.
- **Overnight is also calmer.** SPY's daily standard deviation is 0.67% overnight vs 0.96% intraday.
- **The gap has narrowed but never flipped.** SPY annualized, overnight vs intraday: 1993–2007 +13.4% vs −2.8%; 2008–2019 +6.4% vs +2.4%; 2020–2026 +9.7% vs +4.0%.
- **2026 so far:** SPY +14.5% overnight, −6.0% intraday. In the November AI selloff (Oct 30 → Nov 27), +5.6% overnight vs −8.8% intraday.
- **Hard to harvest.** Trading it means ~500 trades a year. Even at zero cost, overnight-only SPY ($26.25) trails buy-and-hold ($30.30). At 1 bp per buy or sell it falls to $4.78. QQQ's overnight-only edge over buy-and-hold disappears above roughly 0.65 bp per side.

## Method

- Data: Yahoo Finance daily open, close and dividends for SPY (1993-01-29 →) and QQQ (1999-03-10 →); last day used 2026-11-27.
- Overnight return includes the dividend on its ex-date (the price drop happens at the open). Intraday return is close / open − 1.
- Costs are modeled as a flat cost per buy and per sell, applied twice per day to the overnight-only strategy. Taxes are ignored.

## Files

- `overnight.mjs` – downloads the data and computes every statistic above (Node 18+).
- `data/plot_data.json` – the series used for the figures, plus summary statistics in `meta`.
- `plot_overnight.py` – makes the figures (`figures/` in Chinese; `LANG_OUT=en python3 plot_overnight.py` → `figures_en/`).
- `article_zh.md` – the Zhihu article.
