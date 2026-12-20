> **English portfolio:** [Open the main portfolio](README.md) · [All 16 projects](PROJECTS.md)
>
> 本页是中文简介，作品集和各项目文档以英文为主。

# 张逸天 Yitian (Adrian) Zhang｜分析与量化研究作品集

波士顿大学应用商业分析硕士（在读）· Kenyon College 应用数学学士

这里收录商业分析、运筹优化、统计建模和量化金融方面的项目。**其中 12 个项目已经从源码重新运行，结果和当初报告的数字一致**，详见 [复现汇总](REPRODUCTION.md)。

[个人主页](https://adriannb666.github.io/) · [全部 16 项项目](PROJECTS.md) · [复现结果](REPRODUCTION.md)

## 重点项目

| 项目 | 问题 → 结果 | 工具 |
| --- | --- | --- |
| [早期职业人才与雇主对标](projects/early-career-talent) 🏆 | 帮 Accenture 改进面向早期职业人才的雇佣方案和招聘信息：将 Accenture 与 Booz Allen、Capgemini 对标，分析 504 条招聘广告及 1,245 条员工评价（原始广告 505 条，排除 1 条），提出两个试点方案。**2026 BU ABA 黑客松冠军团队** | Python、文本筛查、证据核对 |
| [黄金与比特币交易策略](research/gold-bitcoin-strategy) | 2022 美赛 C 题：在 VaR/CVaR 约束下配置资产，再用 EMA 信号交易，1,000 美元增长到 13,236 美元（2016–2021），最大回撤从 81% 降到 47% | Python、SciPy 优化、风险指标 |
| [纽约 Murray Hill 房产交易](projects/nyc-property-analysis) | 比较 2020 年前后的交易：中位价下降，均价却上升；用 K-means 分出异常值；用 Welch t 检验比较建筑类型 | R、K-means、假设检验 |
| [航空机队优化](research/airline-optimization) | 在 1.6 亿美元预算内选机型、排航线的整数规划：购买 6 + 4 架飞机，每天利润 163,600 美元 | MATLAB、LP / MILP |
| [贷款审批预测](research/loan-approval) | 最小二乘分类器准确率 0.89（基准 0.73）；去掉信用分后降到 0.82 | MATLAB、线性代数 |
| [交易研究与风险终端](projects/trading-terminal) | 集交易计划、仓位计算、交易前检查、交易日志和 DEX 账户风险监控于一体的网页应用 | React、TypeScript、Base44 |

## 优化、统计与建模

| 项目 | 结果 | 已复现 |
| --- | --- | --- |
| [沼气厂施工排期（CPM）](research/construction-scheduling) | 工期 38 周；把原论文的 4 条关键路径更正为 2 条 | ✅ |
| [鱼缸库存动态规划](research/fish-tank-dp) | 7 天最优订货策略；需求变化时损失只有约 2.5% | ✅ |
| [平方根算法蒙特卡洛](research/sqrt-monte-carlo) | 1–3 次迭代的最优初值；证明两种初值方式其实等价 | ✅ |
| [Auto MPG：OLS 与岭回归](research/auto-mpg) | 在这组数据上正则化没有带来提升（RMSE 4.14） | ✅ |
| [新北房价回归](research/taipei-housing) | 对数价格模型 R² = 0.725；离捷运站的距离影响最大 | ✅ |
| [Celonis 雇主分析](projects/celonis-employer-analysis) | 不改动原始数据，预处理 758 条招聘广告和 933 条评价，并标记数据质量问题 | ✅ |
| [比特币动态配置（毕业设计）](research/bitcoin-dynamic-allocation) | 用 MDP / Bellman 方程求再平衡策略；辅助实验已复现，最终 DP 代码尚未找回 | 部分 |

另有 [TVEM Bands](projects/tvem-bands) TradingView 指标、[B-SIM 营销案例](projects/bsim-marketing)，以及 Python、R、MATLAB 练习代码和[中英文简历生成脚本](tools/resume-generator)。

每个 `reproduction/` 文件夹都有复现脚本、完整输出和结果对照页，并注明用到的公开数据集。比赛原始数据和纽约房产数据不在仓库中。团队项目注明了成员，AI 辅助情况写在各项目页里。历史回测只是研究练习，不代表实盘收益。

## 加密市场研究（AD市场研究）

[`research/ad-market-research`](research/ad-market-research) 收录知乎文章背后的数据研究：ICT 策略两年回测（473 笔，扣费后 −57R）、比特币分时效应（美东 17–18 点贡献约 2/3 的对数涨幅）、105 万个随机仓位的杠杆存活模拟（100 倍中位寿命 4.6 小时）、「CME 缺口必补」检验（97% 会补，但随机画的线也一样），标普 500 76 年的「圣诞行情」检验（7 天平均 +1.25%，是随机 7 天的近 5 倍，但 2010 年后基本消失），以及 SPY/QQQ 夜里 vs 白天收益拆分（1993 年起只在夜里持有 SPY，1 美元变 26 美元；只在白天持有，1.15 美元），以及量子计算对比特币威胁的文献综述和事件回测（破解门槛 4 年降了约 26 倍，但 7 次量子新闻后比特币都没有显著下跌）。每篇都附带可复现的代码和配图。

