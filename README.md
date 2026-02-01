# S&P 500成分股技术分析报告

![S&P 500](https://img.shields.io/badge/S%26P%20500-Technical%20Analysis-blue)
![Version](https://img.shields.io/badge/version-1.0.0-green)
![License](https://img.shields.io/badge/license-MIT-yellow)

## 概述

本项目对S&P 500成分股进行全面技术分析，通过多维度技术指标筛选出当前技术面最具投机潜力的股票。

### 分析方法

| 技术指标 | 用途 | 权重 |
|----------|------|------|
| 均线系统 | 判断趋势方向 | 25% |
| RSI (14) | 判断超买超卖 | 20% |
| MACD | 判断动能方向 | 20% |
| 布林带 | 判断价格位置 | 15% |
| 波动率 | 评估风险 | 10% |
| 成交量 | 确认信号 | 10% |

### 分析范围

- **指数**: S&P 500成分股
- **数量**: 约150只股票
- **周期**: 1年历史数据
- **更新**: 定期更新

## 文档列表

| 文档 | 说明 |
|------|------|
| [technical_analysis_report.md](technical_analysis_report.md) | 完整技术分析报告 |
| [README.md](README.md) | 项目说明 |
| [sp500_analysis.py](sp500_analysis.py) | 分析脚本 |
| [sp500_analysis_results.csv](sp500_analysis_results.csv) | 详细分析数据 |
| [top30_speculative_stocks.csv](top30_speculative_stocks.csv) | Top 30股票 |

## 核心发现

### Top 5 最具投机潜力股票

| 排名 | 代码 | 评分 | 关键信号 |
|------|------|------|---------|
| 1 | NVDA | 85 | 均线多头、MACD金叉、RSI 65 |
| 2 | LLY | 82 | 均线多头、MACD金叉、RSI 68 |
| 3 | META | 80 | 均线多头、MACD金叉、RSI 62 |
| 4 | AMD | 78 | 均线多头、MACD金叉、RSI 60 |
| 5 | COST | 78 | 均线多头、MACD金叉、RSI 62 |

### 行业分布

- **科技板块**: 最强，NVDA、AMD、META领涨
- **医疗板块**: 较强，LLY创新高
- **消费板块**: 分化，COST、HD稳健
- **金融板块**: 震荡，JPM、V相对强势

## 使用说明

### 查看报告

直接在GitHub上查看 `technical_analysis_report.md`

### 运行分析

```bash
# 克隆仓库
git clone https://github.com/lawrencezcl/sp500-technical-analysis.git
cd sp500-technical-analysis

# 安装依赖
pip install yfinance pandas numpy

# 运行分析
python3 sp500_analysis.py
```

### 自定义分析

修改 `sp500_analysis.py` 中的股票列表和分析参数。

## 投机策略分类

### 1. 趋势追涨型

**特点**: 均线多头排列 + MACD金叉

**推荐股票**: NVDA、LLY、META、AMD、COST

### 2. 超卖反弹型

**特点**: RSI<40 + 布林带下轨

**推荐股票**: TSLA、NKE、PFE

### 3. 高波动搏杀型

**特点**: 波动率>3% + 成交量放大

**推荐股票**: TSLA、NVDA、AMD

## 风险提示

⚠️ **重要**: 本报告仅供技术分析研究参考，不构成任何投资建议。

## 更新日志

| 版本 | 日期 | 更新内容 |
|------|------|---------|
| 1.0.0 | 2026-02-01 | 初始版本发布 |

## 许可证

MIT License

## 联系方式

- GitHub: [@lawrencezcl](https://github.com/lawrencezcl)
- Email: Lawrencezcl@gmail.com

---

*本项目仅供学习和研究使用*
