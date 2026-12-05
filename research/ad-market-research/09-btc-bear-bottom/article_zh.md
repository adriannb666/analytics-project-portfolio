# 比特币这轮熊市的底在哪？用历史周期做一次系统测算

> 2026-12-05 · 阿德里安 · 知乎原文：https://zhuanlan.zhihu.com/p/2112672883126317625

## 摘要

按历史周期推算，这轮比特币熊市的底部最可能在 3.5 万到 3.75 万美元之间：回测中预测最准的两种方法分别给出 34,731 和 37,508 美元；更宽的参考区间是 3 万到 4 万美元。

今天（12 月 5 日）比特币盘中最低跌到 [40,988 美元](https://panews.io/articles/01a24652-9c02-7557-86e1-60a13e863f34)，距离 2025 年 10 月 6 日的历史高点 [126,296 美元](https://galaxy.com/insights/research/bitcoin-drawdown-nears-40-weakness-suggests-lower-prices-coming)回撤了 67.5%。

本文做了三件事：回顾过去四轮熊市跌了多少、跌了多久；检验“跌幅一轮比一轮小”有没有弧度；把市面上常见的抄底方法和我自己的历史外推放在一起比较，并用回测筛选。

最需要警惕的一点：这一轮几乎所有传统意义上的“地板”都已被跌穿，历史规律本身正在接受检验。

## 历次熊市：跌了多少，跌了多久

比特币每轮熊市的跌幅都在收窄，从 93% 降到 77%；而本轮跌得最浅，却已经跌得最久。

| 周期 | 高点（美元） | 低点（美元） | 跌幅 | 高点到低点用时 |
| --- | --- | --- | --- | --- |
| 2025 年至今 | 126,296 | 40,988（尚未确认见底） | 67.5% | 425 天（仍在继续） |
| 2021–2022 年 | 69,000 | [15,516](https://www.barchart.com/story/news/12104286/crypto-winter-continues) | 77% | 379 天 |
| 2017–2018 年 | 19,800 | [3,200](https://www.aol.com/finance/long-until-bitcoin-recovers-50-175927069.html) | 84% | 365 天 |
| 2013–2015 年 | 1,150 | [175](https://www.nasdaq.com/articles/bitcoin-bear-markets:-what-why-when) | 85% | 410 天 |
| 2011 年 | 32 | [2.10](https://www.nasdaq.com/articles/bitcoin-bear-markets:-what-why-when) | 93% | 163 天 |

历次高点和跌幅取自 [Motley Fool 的周期统计](https://www.fool.com/investing/2026/07/14/bitcoin-has-fallen-50-from-its-peak-history-points/)，高低点日期采用 [Glassnode 的周期锚点](https://studio.glassnode.com/charts/bf532ce2-a66b-4798-6deb-bf3ba7decc59)，用时为按日期计算。

- **跌幅一轮比一轮小**：每轮分别少跌 8、1、7 个百分点，平均每轮约 5.3 个点。
- **见底时间很稳定**：除了最早的 2011 年，后三轮都在 365 到 410 天之间见底。
- **本轮跌得最久**：[Charlie Bilello 统计](https://www.webull.com/news/15974949275561984)，本轮到 11 月 21 日的低点就用了 411 天，打破了 2013–2015 年 410 天的纪录；今天又创新低，已经 425 天。

## 跌幅收窄的弧度

用四轮跌幅拟合不同曲线，本轮预测跌幅在 64% 到 78% 之间，对应底部约 2.8 万到 4.5 万美元。

| 拟合方式 | 含义 | 预测跌幅 | 对应底部（美元） | 拟合优度 |
| --- | --- | --- | --- | --- |
| 剩余价值按年指数增长 | 收窄在加速，每年放大约 1.103 倍 | 64.4% | 44,911 | 0.846 |
| 剩余价值按轮倍数增长 | 收窄在加速，每轮放大约 1.438 倍 | 65.2% | 43,917 | 0.889 |
| 直线（按年份） | 每年固定少跌 | 72.0% | 35,416 | 0.891 |
| 直线（按轮次） | 每轮少跌约 4.9 个点 | 72.5% | 34,731 | 0.932 |
| 对数曲线 | 收窄在放缓 | 76.0% | 30,253 | 0.914 |
| 按峰值规模 | 峰值每大 10 倍，跌幅约少 4.19 个点 | 77.7% | 28,124 | 0.896 |

“剩余价值”指跌完还剩多少：跌 93% 剩 7%，跌 77% 剩 23%。同样少跌 5 个点，从跌 93% 变成跌 88%，剩下的价值多了七成；从跌 30% 变成跌 25%，只多了不到一成。对持币者来说，决定亏多少的是还剩多少，所以这种算法有它的道理。

六种拟合的拟合优度都在 0.85 到 0.93 之间，四个样本在统计上分不出哪条更对。但本轮已经跌到 67.5%，跌穿了“收窄加速”两条线的预测，现实更接近直线或对数曲线的走法。

![跌幅收窄曲线](figures/01_跌幅收窄曲线.png)

## 为什么这轮跌得浅、又跌得久

分析师的主流解释是：这是比特币第一次以机构为主的熊市，“浅”和“久”来自同一个原因。

**跌得浅的原因**

- **持币结构变了**：长期配置型的机构占比更高（[Bitwise](https://coinmarketcap.com/academy/article/bitwise-bitcoin-bear-markets-getting-milder)）；ETF 和上市公司的囤币买盘在持续承接抛压（[Pierre Rochard](https://cointelegraph.com/news/bitcoin-may-avoid-historic-bear-market-losses-etf-flows-grow-says-analyst)）。
- **没有爆雷**：基金、托管和做市商都在正常运转，不像 2022 年由连环倒闭主导（[CryptoSlate](https://cryptoslate.com/bitcoins-first-institutional-bear-market-is-starting-to-take-shape-and-draining-liquidity/)）。
- **波动率被压低**：隐含波动率明显下降（[CryptoBriefing](https://cryptobriefing.com/bitcoin-bear-markets-milder-institutional-growth/)）。
- **盘子更大**：按上一节的测算，峰值每大 10 倍，跌幅约少 4.19 个点。

**跌得久的原因**

- **从“爆仓”变成“赎回”**：ETF 赎回和囤币公司卖币持续抽走需求，机构按部就班地减仓取代了连环爆仓，被压低的波动反而拉长了下跌（[CryptoSlate](https://cryptoslate.com/bitcoins-first-institutional-bear-market-is-starting-to-take-shape-and-draining-liquidity/)）。
- **宏观压制**：就业数据偏强后，掉期市场已经完全定价 2026 年底前加息一次（[Leodex](https://news.leodex.io/news/bitcoin-recovers-to-61-000-after-1-6b-liquidations-sparked-by-jobs-report)）。
- **资金分流**：有观点认为，离开加密市场的流动性会流向股票或大宗商品，而不是回来（[Decrypt](https://decrypt.co/357151/bitcoins-retreat-signal-new-bear-market-crypto)）。

今天这一跌的直接诱因是量子安全方面的警告、ETF 大额流出和疲弱的美国就业数据（[The Crypto Times](https://www.cryptotimes.io/2026/12/05/crypto-markets-live-bitcoin-eth-sol-xrp-price-crashes/)），24 小时内从约 5.3 万美元跌到约 4.1 万美元（[WiseVoter](https://wisevoter.com/world/2026/12/05/bitcoin-falls-41000-24-hours-volatility)）。“跌得浅”的说法几个月前还成立，现在回撤已到 67.5%，“机构托底”的逻辑正在被检验。

## 底部测算：各种方法一览

把市面上常见的抄底方法和本文的历史外推放在一起，多数推算落在 3 万到 4 万美元，今日低点已经跌到这个区间的上沿。

![底部测算一览](figures/02_底部测算一览.png)

**已被跌穿的“地板”**：挖矿全成本（[摩根大通 11 月估计](https://cryptobriefing.com/jpmorgan-bitcoin-mining-cost-86k/)）、[Strategy 持仓均价](https://theblock.co/news/business/2026-11-30-michael-saylor-strategy-buys-more-bitcoin-holdings-remain-underwater-447662)、[200 周均线](https://cryptobriefing.com/bitcoin-below-200-week-moving-average/)、幂律模型下轨（[2 月中旬的数值按每天约 0.093% 的增速推算](https://cryptoslate.com/if-bitcoin-stays-near-67k-it-breaks-the-power-law-floor-by-mid-december/)）和[链上实现价格](https://cryptobriefing.com/bitcoin-trades-above-realized-price/)，过去都常被当作底部参考，本轮已全部失守。今天的低点只有 200 周均线的 0.603 倍，比 [2022 年最深时的 0.68 倍](https://www.digitaltoday.co.kr/en/view/76699/bitcoin-breaks-below-200-week-moving-average-for-first-time-since-2022-june-will-40000s-open)还低。

**链上估值（MVRV）**：MVRV 是价格与链上实现价格之比，低于 1 代表全网平均处于亏损。[历次熊市的最低值](https://axeladlerjr.com/bitcoin-mvrv-ratio-definition-formula-cycle-signals.md)分别是 2011 年 0.40、2015 年 0.39、2018 年 0.70、2022 年 0.75；今天的低点对应约 0.767，已经接近后两轮的底部水平。早期那种 0.4 出现时市场规模还很小，参考意义有限。

**历史周期外推（本文测算）**

- 牛市涨幅回吐比例：每轮底部分别保留了上一轮牛市对数涨幅的 70.3%、61.5%、51.4%，每轮下降约 9.5 个点；照此本轮应保留 42.1%，今天的低点还保留 46.4%。
- 底部间倍数：每轮底部比上一轮底部分别高 83.33 倍、18.29 倍、4.84 倍，按递减速度推算本轮约 2.58 倍。
- 跌幅曲线拟合：四种曲线的结果见上文“跌幅收窄的弧度”。

**最低挖矿成本**：[IREN 是上市矿企里电费成本最低的](https://etfdb.com/coinshares-crypto-etf-hub/coinshares-channel/bitcoin-miners-face-tightest-profit-squeeze-2-years/)（2025 年四季度数据）。跌到这条线，连效率最高的矿工都接近亏电费，历史上只在极端底部出现。

**机构与分析师预测**：来源分别是 [Galaxy](https://www.galaxy.com/insights/research/bitcoin-four-year-cycle-where-is-the-bottom)、[Ecoinometrics](https://cointelegraph.com/news/potential-bitcoin-crash-below-dollar60k-may-delay-recovery-to-2027-data)（对应回撤 64% 到 68%）、[BitMEX](https://www.bitmex.com/blog/hunting-bitcoin-bottom)、[Tony Severino](https://www.newsbtc.com/es/news/bitcoin/bitcoin-eyes-38000-42000) 和 [2 月的多位分析师](https://cointelegraph.com/features/bitcoin-to-30k-analysts-debate-when-what-price-btc-price-will-bottom)。这些预测大多在价格更高时给出，今天的价格已经落进或跌穿了其中不少区间。

## 回测：哪些方法以前预测得准

只用 2011 到 2018 年前三轮的数据去预测 2022 年的底部（实际 15,516 美元），直线递减和牛市回吐比例误差都在 4% 以内，剩余价值倍数和底部间倍数则明显偏高。

| 方法 | 预测 2022 年底部（美元） | 误差 | 对本轮的预测（美元） |
| --- | --- | --- | --- |
| 跌幅直线递减（按轮次） | 14,950 | −4% | 34,731 |
| 牛市涨幅回吐比例 | 16,108 | +4% | 37,508 |
| 跌幅对数曲线 | 13,572 | −13% | 30,253 |
| 按峰值规模 | 13,038 | −16% | 28,124 |
| 剩余价值倍数 | 18,749 | +21% | 43,917 |
| 底部间倍数 | 21,600 | +39% | 39,942 |

![回测](figures/03_回测.png)

回测只有一次，说服力有限，但足以说明：方法不在多，要看它过去准不准。回测最准的两种方法，对本轮的预测落在 34,731 到 37,508 美元。

## 时间维度：减半周期

按减半节奏推算，本轮底部的时间窗口是 2026 年 10 月 21 日到 11 月 20 日，已经过去，但今天又创了新低。

| 周期 | 底部到下次减半 | 减半到周期顶部 |
| --- | --- | --- |
| 2025 年至今 | 尚未见底 | 534 天 |
| 2021–2022 年 | 515 天 | 546 天 |
| 2017–2018 年 | 512 天 | 525 天 |
| 2013–2015 年 | 542 天 | 367 天 |

前三轮的底部都出现在下一次减半之前 512 到 542 天。本轮顶部出现在减半后 534 天，完全合拍。

下一次减半按 2028 年 4 月中旬估算，倒推出上面的窗口。11 月 21 日的低点几乎踩在窗口末端；今天的新低说明时间模型也开始偏离。减半日期是估计值，窗口会随之移动。

## 结论

按回测筛选后，本轮底部最可能在 34,731 到 37,508 美元之间，也就是回测中预测最准的两种方法给出的区间；更宽的参考区间是 3 万到 4 万美元，9 个量化测算中有 6 个落在这里。

- MVRV、牛市回吐比例和底部间倍数指向 37,393 到 40,064 美元，和今天的低点已经很接近。
- 跌幅曲线和重演历史跌幅指向更低的 28,124 到 35,416 美元。
- 时间上，按历史节奏底部应该就在这一两个月。

两点提醒：第一，这一轮几乎所有传统“地板”都已被跌穿，历史规律可能正在失效。第二，绝大部分模型只有三到四个历史样本，只能当参考区间，不能当定律。

## 方法

- 价格、成本和链上指标来自公开报道和机构研究，各处已附链接。
- 所有测算见 `analysis.py`（Python / NumPy），配图见 `plot_bottom.py`。
- 跌幅趋势：用最小二乘分别拟合直线、对数曲线和剩余价值的指数曲线。
- 牛市回吐比例：底部相对上轮底部的对数涨幅，除以高点相对上轮底部的对数涨幅。
- MVRV 对应价格：链上实现价格乘以历史底部的 MVRV 值。
- 幂律模型下轨：按其公布的日增速推算到今天。
- 减半日期采用历史区块高度对应的日期，下一次减半为估计值。

## 局限与风险提示

- 样本太少：完整的熊市只有四轮，任何曲线拟合都只是参考。
- 数据口径：用盘中最低价还是收盘价、用哪家交易所，跌幅会差几个百分点。
- 链上实现价格和 200 周均线取的是 11 月中下旬的数值，今天暴跌后会有小幅变化。
- 本文只是基于历史数据的测算，不构成任何投资建议。

---

加入交易俱乐部，一起跟踪这轮行情：discord.gg/ad-market-research（Discord 搜「交易俱乐部」）
