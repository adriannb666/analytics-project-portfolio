# 09 · Where could this Bitcoin bear market bottom?

**Question.** BTC hit $40,988 intraday on 2026-12-05, down 67.5% from the $126,296 peak of 2025-10-06. Using the four completed bear markets (2011, 2013–15, 2017–18, 2021–22), where is this cycle's bottom most likely to be, and which bottom-finding methods would actually have worked in the past?

## Findings

- **Drawdowns have shrunk every cycle**: 93% → 85% → 84% → 77% (8, 1 and 7 points less; 5.3 on average). Three of the four bottoms came 365–410 days after the peak; this cycle is at 425 days, the longest on record.
- **Six curve fits of the drawdown trend** (four points each, R² 0.85–0.93):

  | Fit | Predicted drawdown | Implied bottom |
  |---|---|---|
  | Remaining value, exponential per year | 64.4% | $44,911 |
  | Remaining value, ×1.438 per cycle | 65.2% | $43,917 |
  | Straight line per year | 72.0% | $35,416 |
  | Straight line per cycle (−4.9 pts) | 72.5% | $34,731 |
  | Log curve | 76.0% | $30,253 |
  | vs peak size (−4.19 pts per 10× peak) | 77.7% | $28,124 |

  The cycle has already fallen 67.5%, past both "accelerating" curves.
- **Classic floors are all broken**: mining all-in cost (~$86k, JPMorgan), Strategy's cost basis ($75,424), the 200-week MA (~$68k; today's low is 0.603× it, below the 2022 extreme of 0.68×), the power-law floor (~$67,134 projected) and the realized price ($53,418).
- **MVRV** at today's low is 0.767, close to the 2018 (0.70) and 2022 (0.75) bottoms; those levels imply $37,393 and $40,064.
- **Backtest** (fit on 2011–2018 only, predict the 2022 bottom of $15,516):

  | Method | Predicted 2022 bottom | Error | Applied to this cycle |
  |---|---|---|---|
  | Linear drawdown decline | $14,950 | −4% | $34,731 |
  | Share of bull-run log gain kept at the bottom | $16,108 | +4% | $37,508 |
  | Log curve | $13,572 | −13% | $30,253 |
  | vs peak size | $13,038 | −16% | $28,124 |
  | Remaining-value multiple | $18,749 | +21% | $43,917 |
  | Bottom-to-bottom multiple | $21,600 | +39% | $39,942 |

- **Conclusion**: the two methods that passed the backtest point to **$34.7k–$37.5k**. Six of nine quantitative estimates fall in $30k–$40k (median $35,416). By halving timing (bottoms 512–542 days before the next halving) the window was 2026-10-21 to 2026-11-20, and the new low on 12-05 is already outside it.

## Files

- `analysis.py`: all inputs (with sources) and every number in the article; writes `results.json`.
- `plot_bottom.py`: draws `figures/` (Chinese) and `figures_en/` (English) from `results.json`.
- `article_zh.md`: Zhihu article with links to every source ([published version](https://zhuanlan.zhihu.com/p/2112672883126317625)).
- `x_posts.md`, `linkedin_post_en.md`, `instagram_caption_zh.md`: social posts as published.

```bash
python3 analysis.py && python3 plot_bottom.py
```

## Inputs and sources

No market data is downloaded: the study works from published figures, each cited in `analysis.py` and the article. Cycle peaks and drawdowns: Motley Fool (Jul 2026); cycle dates: Glassnode; 2011/2015 lows: Nasdaq/CoinMetrics; 2018 low: AOL; 2022 low: Barchart; ATH: Galaxy Research; 2026-12-05 low: OKX via PANews; realized price and 200-week MA: CryptoBriefing (Nov 2026); MVRV history: Axel Adler Jr.; power-law floor: Newhedge via CryptoSlate; mining cost: JPMorgan via CryptoBriefing; Strategy cost basis: The Block; IREN power cost: CoinShares via ETFdb; analyst ranges: Galaxy, Ecoinometrics (Cointelegraph), BitMEX, Tony Severino (NewsBTC), Cointelegraph.

Caveats: only four completed cycles; sources differ by a few points depending on intraday vs closing prices and exchange; the next halving date is an estimate. Not investment advice.
