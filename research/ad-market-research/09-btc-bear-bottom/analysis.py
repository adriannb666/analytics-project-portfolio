"""Study 09: where could this Bitcoin bear market bottom?

Reproduces every number in article_zh.md from the inputs below (all taken from
the sources cited in README.md) and writes results.json for plot_bottom.py.

    python3 analysis.py
"""
import datetime as dt
import json

import numpy as np

D = dt.date.fromisoformat

# ---------------------------------------------------------------- inputs
ATH, ATH_DATE = 126296, "2025-10-06"          # Galaxy Research
LOW_NOW, LOW_DATE = 40988.10, "2026-12-05"    # OKX intraday low (PANews)

# Completed bear markets: peak price and peak-to-bottom drawdown (Motley Fool, Jul 2026)
CYCLES = ["2011", "2013-15", "2017-18", "2021-22"]
PEAK = np.array([32, 1150, 19800, 69000])
DD = np.array([0.93, 0.85, 0.84, 0.77])
# Peak and bottom dates: Glassnode cycle anchors
PEAK_DATES = ["2011-06-08", "2013-11-30", "2017-12-16", "2021-11-08"]
BOTTOM_DATES = ["2011-11-18", "2015-01-14", "2018-12-16", "2022-11-22"]
# Years since 2009-01-01 at each peak (rounded to 2 decimals, as used in the article)
T = np.array([2.44, 4.91, 8.96, 12.85])
T_NOW = 16.76
# Bottom prices used for the "share of bull-run gain kept" and "bottom-to-bottom" methods
# (2011: $2.10 and 2015: $175 from Nasdaq/CoinMetrics; 2018: $3,200; 2022: $15,500)
BOTTOMS = np.array([2.10, 175, 3200, 15500])
PEAKS_KEPT = np.array([1135, 19800, 69000, ATH])   # 2013 peak $1,135 (Nasdaq/CoinMetrics)
ACTUAL_2022_BOTTOM = 15516                          # Barchart

HALVINGS = ["2012-11-28", "2016-07-09", "2020-05-11", "2024-04-20"]
NEXT_HALVING_EST = "2028-04-15"                     # estimate

REALIZED_PRICE = 53418          # 2026-11-19, CryptoBriefing
WMA200 = 68000                  # mid-Nov 2026, CryptoBriefing
WMA_2022_RATIO = 0.68           # 2022 bottom vs its 200WMA, Digital Today
MVRV_BOTTOMS = {"2011": 0.40, "2015": 0.39, "2018": 0.70, "2022": 0.75}   # Axel Adler Jr.
POWER_LAW_FLOOR_FEB, POWER_LAW_DATE, POWER_LAW_DRIFT = 51128, "2026-02-15", 0.00093  # Newhedge via CryptoSlate

REFERENCE_LEVELS = {            # published levels, not computed here
    "mining_all_in_cost_jpm": 86000,
    "strategy_cost_basis": 75424,
    "iren_power_cost_per_btc": 34325,
}
ANALYST_RANGES = {
    "BitMEX": [45000, 55000],
    "Ecoinometrics": [40000, 45000],
    "Galaxy base case": [40000, 46000],
    "Tony Severino": [38000, 42000],
    "Analysts (Feb 2026)": [30000, 45000],
}


# ---------------------------------------------------------------- helpers
def r2(y, yhat):
    return float(1 - ((y - yhat) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def fit_all(dd, n, t, pk, n_next, t_next, peak_next):
    """Fit the six drawdown curves; return {name: (pred_dd, pred_bottom, r2, param)}."""
    out = {}
    b, a = np.polyfit(n, dd, 1)
    out["linear_per_cycle"] = (a + b * n_next, a + b * n, b)
    b, a = np.polyfit(t, dd, 1)
    out["linear_per_year"] = (a + b * t_next, a + b * t, b)
    b, a = np.polyfit(np.log(t), dd, 1)
    out["log_curve"] = (a + b * np.log(t_next), a + b * np.log(t), b)
    b, a = np.polyfit(n, np.log(1 - dd), 1)
    out["remaining_x_per_cycle"] = (1 - np.exp(a + b * n_next), 1 - np.exp(a + b * n), np.exp(b))
    b, a = np.polyfit(t, np.log(1 - dd), 1)
    out["remaining_exp_per_year"] = (1 - np.exp(a + b * t_next), 1 - np.exp(a + b * t), np.exp(b))
    b, a = np.polyfit(np.log10(pk), dd, 1)
    out["vs_peak_size"] = (a + b * np.log10(peak_next), a + b * np.log10(pk), b)
    return {k: {"pred_dd": float(p), "pred_bottom": float(peak_next * (1 - p)),
                "r2": r2(dd, fitted), "param": float(par)}
            for k, (p, fitted, par) in out.items()}


# ---------------------------------------------------------------- results
res = {"inputs": {"ath": ATH, "ath_date": ATH_DATE, "low_now": LOW_NOW, "low_date": LOW_DATE,
                  "cycles": CYCLES, "peak": PEAK.tolist(), "drawdown": DD.tolist()}}
res["current_drawdown"] = 1 - LOW_NOW / ATH

# Drawdown trend: six curve fits on the four completed bear markets
n = np.arange(1, 5)
res["step_reductions_pts"] = (-np.diff(DD) * 100).round().tolist()
res["fits"] = fit_all(DD, n, T, PEAK, 5, T_NOW, ATH)

# Peak-to-bottom durations
res["durations_days"] = {c: (D(b) - D(p)).days for c, p, b in zip(CYCLES, PEAK_DATES, BOTTOM_DATES)}
res["durations_days"]["2025-now"] = (D(LOW_DATE) - D(ATH_DATE)).days

# Share of the bull run's log gain kept at the bottom
kept = np.log(BOTTOMS[1:] / BOTTOMS[:-1]) / np.log(PEAKS_KEPT[:3] / BOTTOMS[:-1])
b, a = np.polyfit([1, 2, 3], kept, 1)
kept_next = a + b * 4
res["kept_share"] = {"history": kept.tolist(), "slope_per_cycle": float(b), "next": float(kept_next),
                     "bottom": float(BOTTOMS[-1] * np.exp(kept_next * np.log(ATH / BOTTOMS[-1]))),
                     "today": float(np.log(LOW_NOW / BOTTOMS[-1]) / np.log(ATH / BOTTOMS[-1]))}

# Bottom-to-bottom multiples
lm = np.log(BOTTOMS[1:] / BOTTOMS[:-1])
ratio = lm[1:] / lm[:-1]
nxt = lm[-1] * ratio.mean()
res["bottom_multiples"] = {"history": np.exp(lm).tolist(), "next_multiple": float(np.exp(nxt)),
                           "bottom": float(BOTTOMS[-1] * np.exp(nxt))}

# On-chain and moving-average levels
res["mvrv_today"] = LOW_NOW / REALIZED_PRICE
res["price_over_200wma_today"] = LOW_NOW / WMA200
res["mvrv_levels"] = {y: m * REALIZED_PRICE for y, m in MVRV_BOTTOMS.items()}
res["wma_2022_depth_level"] = WMA_2022_RATIO * WMA200
res["power_law_floor_today"] = POWER_LAW_FLOOR_FEB * (1 + POWER_LAW_DRIFT) ** (D(LOW_DATE) - D(POWER_LAW_DATE)).days
res["replay"] = {"-77%": ATH * 0.23, "-84%": ATH * 0.16}
res["reference_levels"] = REFERENCE_LEVELS
res["analyst_ranges"] = ANALYST_RANGES

# Halving timing
res["halving"] = {"bottom_to_next_halving_days": [(D(h) - D(b)).days for h, b in zip(HALVINGS, BOTTOM_DATES)],
                  "halving_to_peak_days": [(D(p) - D(h)).days for h, p in zip(HALVINGS, PEAK_DATES[1:] + [ATH_DATE])]}
nh = D(NEXT_HALVING_EST)
res["halving"]["bottom_window"] = [str(nh - dt.timedelta(542)), str(nh - dt.timedelta(512))]

# Backtest: fit on 2011-2018 only, predict the 2022 bottom
bt = fit_all(DD[:3], n[:3], T[:3], PEAK[:3], 4, T[3], PEAK[3])
bt_rows = {k: {"pred_2022": v["pred_bottom"], "error": v["pred_bottom"] / ACTUAL_2022_BOTTOM - 1}
           for k, v in bt.items() if k in ("linear_per_cycle", "log_curve", "remaining_x_per_cycle", "vs_peak_size")}
k2 = kept[:2]
k4 = k2[1] + (k2[1] - k2[0])
p = BOTTOMS[2] * np.exp(k4 * np.log(PEAKS_KEPT[2] / BOTTOMS[2]))
bt_rows["kept_share"] = {"pred_2022": float(p), "error": float(p / ACTUAL_2022_BOTTOM - 1)}
p = BOTTOMS[2] * np.exp(lm[1] * lm[1] / lm[0])
bt_rows["bottom_multiples"] = {"pred_2022": float(p), "error": float(p / ACTUAL_2022_BOTTOM - 1)}
res["backtest_2022"] = {"actual": ACTUAL_2022_BOTTOM, "methods": bt_rows}

# Cluster of the nine computed estimates
est = {"MVRV 0.75": res["mvrv_levels"]["2022"], "MVRV 0.70": res["mvrv_levels"]["2018"],
       "kept_share": res["kept_share"]["bottom"], "bottom_multiples": res["bottom_multiples"]["bottom"],
       **{k: res["fits"][k]["pred_bottom"] for k in ("linear_per_cycle", "linear_per_year", "log_curve", "vs_peak_size")},
       "replay_-77%": res["replay"]["-77%"]}
v = np.array(list(est.values()))
res["estimates"] = est
res["cluster"] = {"median": float(np.median(v)), "min": float(v.min()), "max": float(v.max()),
                  "in_30k_40k": int(((v >= 30000) & (v <= 40000)).sum()), "count": len(v)}

with open("results.json", "w") as f:
    json.dump(res, f, indent=2, ensure_ascii=False)

# ---------------------------------------------------------------- summary
usd = lambda x: f"${x:,.0f}"
print(f"Current drawdown: -{res['current_drawdown']*100:.1f}%")
for k, f_ in res["fits"].items():
    print(f"  {k:24s} -{f_['pred_dd']*100:.1f}% -> {usd(f_['pred_bottom'])}  R2 {f_['r2']:.3f}")
print("Durations (days):", res["durations_days"])
print(f"Kept share {[round(float(x)*100, 1) for x in kept]} -> {kept_next*100:.1f}% -> {usd(res['kept_share']['bottom'])}")
print(f"Bottom multiples -> {res['bottom_multiples']['next_multiple']:.2f}x -> {usd(res['bottom_multiples']['bottom'])}")
print(f"MVRV today {res['mvrv_today']:.3f}; levels", {k: usd(x) for k, x in res["mvrv_levels"].items()})
print(f"Power-law floor today {usd(res['power_law_floor_today'])}; 0.68x200WMA {usd(res['wma_2022_depth_level'])}")
print("Backtest 2022:", {k: f"{usd(x['pred_2022'])} ({x['error']:+.0%})" for k, x in bt_rows.items()})
print("Halving:", res["halving"])
c = res["cluster"]
print(f"Cluster: median {usd(c['median'])}, {c['in_30k_40k']} of {c['count']} within $30k-$40k")
