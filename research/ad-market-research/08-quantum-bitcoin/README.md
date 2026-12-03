# 08 · Quantum computing vs Bitcoin: literature review + event study

**Question.** After Cloudflare's "do not ignore this" warning and Musk/Grok's "safe for now" (Dec 2026), how close is a quantum computer to breaking Bitcoin's ECDSA/Schnorr signatures, and do "quantum scare" headlines move BTC?

## Findings

- **The literature shows the estimated resources falling fast.**
  - RSA-2048: about 1B physical qubits (2012), 20M (2019), <1M (2025).
  - Bitcoin's ECC-256: 13M physical qubits for a 1-day break (Webber 2022). Google Quantum AI (Mar 2026) gets it to <500k physical / <1,200 logical qubits, broken in minutes. Caltech/Oratomic (2026) estimate ~26k neutral-atom qubits for a ~10-day break.
- **Hardware is still short by about 12x in logical qubits.** The best demonstrations so far are 96 logical qubits (QuEra, 2026) against the ~1,200 needed.
- **About 6.9M BTC (~1/3 of supply) have exposed public keys**, including ~1.7M in early P2PK addresses.
- **Event study** of 7 quantum headlines since 2019 (Binance BTCUSDT daily):

  | Window | Mean after headline | Unconditional mean | Bootstrap p (lower) |
  |---|---|---|---|
  | 1 day | −0.87% | +0.15% | 0.19 |
  | 7 days | +3.42% | +1.02% | 0.80 |
  | 30 days | +0.54% | +4.83% | 0.30 |

  None of the windows shows a significant effect.

## Files

- `data/event_study.json`: per-event returns, percentiles, bootstrap summary, −5..+30 day paths, and the literature resource estimates.
- `plot_quantum.py`: draws the 5 figures in `figures/` (Chinese labels, Discord watermark).
- `article_zh.md`: Zhihu article, with references.

Data was fetched in-browser from `data-api.binance.vision` (BTCUSDT 1d klines, 2019-01-01 to 2026-12-03). Not investment advice.
