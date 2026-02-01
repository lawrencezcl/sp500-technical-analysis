# S&P 500 技术分析报告

![S&P 500](https://img.shields.io/badge/S%26P%20500-Technical%20Analysis-blue)
![Version](https://img.shields.io/badge/version-2.0.0-green)

## 概述

本项目对S&P 500成分股进行全面深度的技术分析，包含30+技术指标、概率统计和蒙特卡洛模拟。

### 分析方法

| 方法 | 指标数 | 说明 |
|------|--------|------|
| 技术分析 | 15+ | 均线、RSI、MACD、布林带、随机指标等 |
| 概率统计 | 5+ | 胜率、风报比、期望值、凯利公式 |
| 蒙特卡洛模拟 | 1000次 | 模拟收益分布、风险评估 |

### 分析范围

- **指数**: S&P 500成分股
- **数量**: 58只代表性股票
- **更新**: 定期更新

## 文档列表

| 文档 | 说明 |
|------|------|
| [DEEP_TECHNICAL_ANALYSIS_REPORT.md](DEEP_TECHNICAL_ANALYSIS_REPORT.md) | 完整深度分析报告 |
| [technical_analysis_report.md](technical_analysis_report.md) | 基础技术分析报告 |
| [deep_technical_analysis_v2.py](deep_technical_analysis_v2.py) | 深度分析脚本 |
| [deep_technical_analysis_results.csv](deep_technical_analysis_results.csv) | 详细分析数据 |
| [README.md](README.md) | 项目说明 |

## 核心发现

### Top 5 最具投资价值股票

| 排名 | 代码 | 公司 | 评分 | 胜率 | 风报比 | 期望值 |
|------|------|------|------|------|-------|--------|
| 1 | AMZN | 亚马逊 | 83 | 61.2% | 3.00 | 1.447 |
| 2 | JNJ | 强生 | 79 | 60.1% | 2.50 | 1.104 |
| 3 | JPM | 摩根大通 | 77 | 61.5% | 2.80 | 1.337 |
| 4 | EOG | 依欧格资源 | 77 | 60.2% | 2.50 | 1.109 |
| 5 | BA | 波音 | 75 | 59.8% | 2.50 | 1.093 |

### 行业板块排名

1. **Energy** - 评分66.2, 胜率57.9%
2. **Consumer Discretionary** - 评分65.8, 胜率57.7%
3. **Financials** - 评分65.6, 胜率57.2%
4. **Healthcare** - 评分65.5, 胜率57.4%
5. **Consumer Staples** - 评分65.2, 胜率57.0%

### 评分分布

- 80-100分: 1只 (1.7%) - 强烈买入
- 70-80分: 16只 (27.6%) - 买入
- 60-70分: 20只 (34.5%) - 偏强
- 50-60分: 19只 (32.8%) - 中性
- 40-50分: 2只 (3.4%) - 偏弱

## 使用的技术指标

### 技术指标列表

1. **移动平均线**: SMA(5,20,50,200), EMA(12,26)
2. **RSI系列**: RSI(7,14)
3. **MACD系列**: MACD, Signal, Histogram
4. **布林带**: Upper, Middle, Lower, Position
5. **随机指标**: Stoch %K, %D
6. **ATR系列**: ATR(14), ATR%
7. **ADX**: ADX(14)
8. **动量指标**: ROC(5,20)
9. **威廉指标**: Williams %R
10. **CCI**: CCI(20)
11. **价格位置**: 52周价格位置
12. **肯特纳通道**: KC Upper, Lower
13. **成交量**: Volume Ratio, CMF

## 使用说明

### 运行分析

```bash
# 克隆仓库
git clone https://github.com/lawrencezcl/sp500-technical-analysis.git
cd sp500-technical-analysis

# 运行分析
python3 deep_technical_analysis_v2.py
```

### 查看报告

直接在GitHub上查看 `DEEP_TECHNICAL_ANALYSIS_REPORT.md`

## 核心结论

1. **整体市场**: 57%股票评分在60分以上，处于偏强格局
2. **最强板块**: Energy、Financials、Healthcare表现最佳
3. **交易机会**: 37只股票提供丰富的交易选择
4. **风险控制**: 所有股票均具有正期望值

## 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|---------|
| 2.0 | 2026-02-01 | 深度技术分析，30+指标 |
| 1.0 | 2026-02-01 | ## 许可证

基础技术分析 |

MIT License

## 联系方式

- GitHub: [@lawrencezcl](https://github.com/lawrencezcl)
- Email: Lawrencezcl@gmail.com

---

*本项目仅供学习和研究使用*
