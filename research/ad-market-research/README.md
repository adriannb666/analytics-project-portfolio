# AD市场研究 · Market Research

> **English summary.** Data studies on Bitcoin and US stocks published on Zhihu (@阿德里安). Each folder has code that re-downloads public market data (Binance, or Yahoo Finance for the US stock studies) and reproduces every number, the results, and the article figures. Highlights: a rule-based ICT strategy backtest (473 trades, −57R after fees; no better than on random-walk prices), an hour-of-day study (US Eastern 5–6 pm carries about two-thirds of BTC's 2020–2026 log return, t = 4.97), a 1.05-million-position leverage survival simulation (median life of a 100x position: 4.6 hours), a test of the "CME gaps always fill" rule (they do 97% of the time, but so does a random line, and the opposite level is reached first more often), an S&P 500 Thanksgiving/Santa Claus rally test (1950–2025: real, p ≈ 0.0003, but faded since 2010), an overnight-vs-intraday split of SPY and QQQ (since 1993, SPY held only overnight: $1 → $26; only intraday: $1 → $1.15), and a backtest of bear-market bottom models (of six, only two called the 2022 bottom within 4%; applied to this cycle they point to $34.7k–$37.5k).

加密货币与美股的数据研究、回测代码和配图。每一篇研究一个文件夹，包含：

- **代码**：从公开数据源重新下载数据、复现文中每一个数字
- **结果数据**：文章里用到的统计结果
- **配图**：文章里的全部图片（带水印）

作者：阿德里安（知乎 [@阿德里安](https://www.zhihu.com/people/ad_trading)）· Discord 搜「交易俱乐部」：discord.gg/ad-market-research

## 研究目录

| # | 日期 | 题目 | 一句话结论 |
| --- | --- | --- | --- |
| 01 | 2026-11-05 | [一笔完整的 ICT 交易：从扫流动性到 FVG 入场](01-ict-complete-trade/) | 用 11/03 的真实行情走完五步流程，约 +1.9R |
| 02 | 2026-11-09 | [把 ICT 策略写成代码，两年 BTC 回测 473 笔](02-ict-backtest/) | 扣费后 −57R；扣费前约等于随机；避开亚洲盘和周末后样本外 +0.15R/笔，但不显著 |
| 03 | 2026-11-09 | [比特币一天里哪个小时最赚钱](03-btc-hour-of-day/) | 美东 17–18 点贡献了 2020 年以来约 2/3 的对数涨幅，t = 4.97；但扣手续费后无法直接交易 |
| 04 | 2026-11-12 | [100 倍杠杆能活多久](04-leverage-survival/) | 105 万个随机仓位：100x 中位寿命 4.6 小时；7 天后方向看对的 100x 仓位里 85% 已提前爆仓 |
| 05 | 2026-11-19 | [「CME 缺口必补」是真的吗](05-cme-gap/) | 96.8% 的缺口最终回补，但随机画的线也有 96.6%；反方向同距离位置先到的次数更多（237 : 163） |
| 06 | 2026-11-19 | [「圣诞行情」是真的吗](06-thanksgiving-rally/) | 标普 500 年底最后 5 天 + 新年头 2 天平均 +1.25%，随机 7 天只有 +0.26%（p ≈ 0.0003）；但 2010 年后基本消失，「圣诞老人不来熊市就来」不成立 |
| 07 | 2026-11-30 | [美股的钱都是夜里赚的？](07-overnight-vs-intraday/) | 1993 年起只在夜里持有 SPY，1 美元变 26 美元；只在白天持有，1.15 美元。QQQ 白天持有 27 年亏 59%。差距在缩小，但交易成本让它基本无法套利 |
| 08 | 2026-12-03 | [量子计算离破解比特币有多远？](08-quantum-bitcoin/) | 文献：破解比特币签名的门槛从 2022 年的 1300 万物理比特降到 2026 年不到 50 万；逻辑比特还差约 12 倍。回测 7 次量子新闻：比特币当天、7 天、30 天都没有显著下跌 |
| 09 | 2026-12-05 | [比特币这轮熊市的底在哪？](09-btc-bear-bottom/) | 历次熊市跌幅 93%→85%→84%→77%，本轮已 −67.5%。用前三轮回测 2022 年底部，只有直线递减和牛市回吐比例误差在 4% 以内，两者指向本轮 34,731–37,508 美元；200 周均线、实现价格等老“地板”已全部跌穿 |
| 10 | 2026-12-09 | [定投 vs 一次性买入](10-dca-vs-lump-sum/) | 标普、纳指、比特币：一次性买入约 3 次赢 2 次（76% / 74% / 66%）；定投的价值是降低最坏情况 |
| 11 | 2026-12-09 | [暴跌后抄底](11-buy-the-crash/) | 比特币单日跌 10% 后买入，1 年后反而跑输随机买入；标普单日跌 4% 后 3 个月以上显著占优 |
| 12 | 2026-12-09 | [止损设多宽](12-stop-width/) | 1:1 盈亏比下任何止损宽度胜率都约 50%；「扫完再走」在随机行情里更常见 |
| 13 | 2026-12-09 | [资金费率极端](13-funding-extremes/) | 资金费率最高 5% 之后 7 天 BTC 平均 +2.2%（p=0.02），反向做空历史上亏钱 |
| 14 | 2026-12-09 | [山寨季](14-altcoin-season/) | 2018 年以来只有 8% 的日子是山寨季，等权山寨篮子相对 BTC 亏 95% |
| 15 | 2026-12-09 | [2026 年资产成绩单](15-2026-scoreboard/) | 原油 +43% 第一，ETH、BTC 垫底；数据截至 12 月上旬，年底重跑更新 |
| 16 | 2026-12-09 | [1 月前 5 天](16-january-first-five/) | 标普前 5 天涨的年份剩余时间上涨 78% vs 56%（p=0.04）；纳指、比特币不成立 |
| 17 | 2026-12-09 | [比特币 ETF 三周年](17-btc-etf-three-years/) | 波动率 64%→48%，美股时段占全天波动 40%→49%，和纳指相关性不变 |

## 怎么复现

```bash
# Node.js 18+（计算），Python 3.10+（画图：matplotlib、pandas、numpy，中文字体 Noto Sans CJK SC）
cd research/ad-market-research/02-ict-backtest
node backtest.mjs      # 首次运行会从币安下载数据到 data/（已在 .gitignore 里）
python3 plot_bt.py     # 重新生成 figures/
```

数据来自币安公开行情接口 `data-api.binance.vision`（06、07 用的是 Yahoo Finance 美股日线），不需要 API Key。

## 免责声明

所有内容都是历史数据研究，不构成任何投资建议。
