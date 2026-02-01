#!/usr/bin/env python3
"""
S&P 500成分股技术分析
找出当前技术面最具投机潜力的股票
"""

import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# S&P 500主要成分股
SP500_SYMBOLS = [
    'AAPL', 'MSFT', 'GOOGL', 'GOOG', 'AMZN', 'META', 'NVDA', 'TSLA', 'NFLX', 'ADBE',
    'CRM', 'INTC', 'AMD', 'QCOM', 'TXN', 'AMAT', 'MU', 'LRCX', 'KLAC', 'MPWR',
    'NOW', 'INTU', 'SNPS', 'CDNS', 'PANW', 'FTNT', 'CHKP', 'SYMC',
    'JPM', 'BAC', 'WFC', 'C', 'GS', 'MS', 'AXP', 'V', 'MA', 'BLK',
    'SCHW', 'USB', 'PNC', 'TFC', 'COF', 'AIG', 'MET', 'PRU', 'ALL', 'TRV',
    'WMT', 'COST', 'TGT', 'HD', 'LOW', 'NKE', 'SBUX', 'MCD', 'KO', 'PEP',
    'PG', 'CL', 'EL', 'KMB', 'GIS', 'K', 'MDLZ', 'KHC', 'HSY', 'DG',
    'UNH', 'JNJ', 'PFE', 'MRK', 'ABBV', 'LLY', 'BMY', 'AMGN', 'GILD', 'VRTX',
    'CVS', 'CI', 'HUM', 'ABT', 'TMO', 'ABMD', 'ISRG', 'DXCM', 'BSX', 'EW',
    'XOM', 'CVX', 'COP', 'SLB', 'EOG', 'MPC', 'PSX', 'VLO', 'OXY', 'PXD',
    'BA', 'CAT', 'DE', 'GE', 'HON', 'UPS', 'FDX', 'LMT', 'RTX', 'NSC',
    'UNP', 'CSX', 'WM', 'RSG', 'FDN', 'FAST', 'PCAR', 'ODFL', 'CARR', 'TT',
    'T', 'VZ', 'TMUS', 'NEE', 'DUK', 'SO', 'D', 'AEP', 'EXC', 'XEL',
    'AMT', 'PLD', 'CCI', 'EQIX', 'PSA', 'SPG', 'O', 'WELL', 'AVB', 'EQR',
]

def calculate_technical_indicators(df):
    """计算技术指标"""
    if df.empty or len(df) < 50:
        return None
    
    result = {}
    
    # 基础价格数据
    result['current_price'] = df['Close'].iloc[-1]
    result['price_change'] = ((df['Close'].iloc[-1] - df['Close'].iloc[0]) / df['Close'].iloc[0]) * 100
    
    # 移动平均线
    result['sma_20'] = df['Close'].rolling(window=20).mean().iloc[-1]
    result['sma_50'] = df['Close'].rolling(window=50).mean().iloc[-1]
    result['sma_200'] = df['Close'].rolling(window=200).mean().iloc[-1]
    
    # 均线位置判断
    price = result['current_price']
    result['above_sma_20'] = price > result['sma_20']
    result['above_sma_50'] = price > result['sma_50']
    result['above_sma_200'] = price > result['sma_200']
    
    if result['above_sma_20'] and result['above_sma_50'] and result['above_sma_200']:
        result['ma_status'] = 'bullish'
    elif not result['above_sma_20'] and not result['above_sma_50'] and not result['above_sma_200']:
        result['ma_status'] = 'bearish'
    else:
        result['ma_status'] = 'mixed'
    
    # RSI (14)
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    result['rsi_14'] = (100 - (100 / (1 + rs))).iloc[-1]
    
    # MACD
    ema_12 = df['Close'].ewm(span=12, adjust=False).mean()
    ema_26 = df['Close'].ewm(span=26, adjust=False).mean()
    result['macd'] = (ema_12 - ema_26).iloc[-1]
    result['macd_signal'] = df['Close'].ewm(span=9, adjust=False).mean().iloc[-1]
    result['macd_histogram'] = result['macd'] - result['macd_signal']
    result['macd_bullish'] = result['macd'] > result['macd_signal']
    
    # 布林带
    bb_sma = df['Close'].rolling(window=20).mean()
    bb_std = df['Close'].rolling(window=20).std()
    result['bb_upper'] = (bb_sma + 2 * bb_std).iloc[-1]
    result['bb_lower'] = bb_sma.iloc[-1] - 2 * bb_std.iloc[-1]
    bb_width = result['bb_upper'] - result['bb_lower']
    if bb_width > 0:
        result['bb_position'] = (price - result['bb_lower']) / bb_width * 100
    else:
        result['bb_position'] = 50
    
    # 波动率
    daily_returns = df['Close'].pct_change().dropna()
    result['volatility_20d'] = daily_returns.rolling(window=20).std().iloc[-1] * 100
    result['volatility_60d'] = daily_returns.rolling(window=60).std().iloc[-1] * 100
    
    # 成交量分析
    volume = df['Volume'].iloc[-20:]
    result['avg_volume_20d'] = volume.mean()
    result['volume_today'] = df['Volume'].iloc[-1]
    result['volume_ratio'] = result['volume_today'] / result['avg_volume_20d'] if result['avg_volume_20d'] > 0 else 1
    
    # 价格动量
    result['momentum_5d'] = ((price - df['Close'].iloc[-6]) / df['Close'].iloc[-6]) * 100 if len(df) > 6 else 0
    result['momentum_20d'] = ((price - df['Close'].iloc[-21]) / df['Close'].iloc[-21]) * 100 if len(df) > 21 else 0
    
    # ATR (14)
    high_low = df['High'] - df['Low']
    high_close = abs(df['High'] - df['Close'].shift())
    low_close = abs(df['Low'] - df['Close'].shift())
    tr = pd.concat([high_low, high_close, low_close], axis=1).max(axis=1)
    result['atr_14'] = tr.rolling(window=14).mean().iloc[-1]
    result['atr_percent'] = (result['atr_14'] / price) * 100
    
    return result

def calculate_speculative_score(result):
    """计算投机潜力评分 (0-100)"""
    score = 0
    
    # 均线状态 (0-25分)
    ma_scores = {'bullish': 25, 'mixed': 12, 'bearish': 0}
    score += ma_scores.get(result.get('ma_status', 'mixed'), 12)
    
    # RSI (0-20分)
    rsi = result.get('rsi_14', 50)
    if 40 <= rsi <= 70:
        score += 15
    elif rsi < 40:
        score += 20
    elif rsi > 80:
        score += 10
    else:
        score += 5
    
    # MACD (0-20分)
    if result.get('macd_bullish'):
        score += 15
        if result.get('macd_histogram', 0) > 0:
            score += 5
    else:
        score += 5
    
    # 布林带位置 (0-15分)
    bb_pos = result.get('bb_position', 50)
    if bb_pos < 20:
        score += 15
    elif bb_pos > 80:
        score += 8
    else:
        score += 10
    
    # 波动率 (0-10分)
    volatility = result.get('volatility_20d', 1)
    if 1.5 <= volatility <= 3.0:
        score += 10
    elif volatility > 3.0:
        score += 8
    else:
        score += 5
    
    # 成交量放大 (0-10分)
    volume_ratio = result.get('volume_ratio', 1)
    if volume_ratio > 1.5:
        score += 10
    elif volume_ratio > 1.2:
        score += 7
    else:
        score += 4
    
    return min(score, 100)

def main():
    print("=" * 60)
    print("S&P 500成分股技术分析")
    print("找出当前技术面最具投机潜力的股票")
    print("=" * 60)
    print()
    
    end_date = datetime.now()
    start_date = end_date - timedelta(days=365)
    
    results = []
    total = len(SP500_SYMBOLS)
    
    print("分析 {} 只股票...".format(total))
    print()
    
    for i, symbol in enumerate(SP500_SYMBOLS, 1):
        try:
            print("\r[{:3d}/{}] 分析 {}...".format(i, total, symbol), end='')
            
            df = yf.download(symbol, start=start_date, end=end_date, progress=False)
            
            if df.empty or len(df) < 200:
                continue
                
            indicators = calculate_technical_indicators(df)
            
            if indicators:
                speculative_score = calculate_speculative_score(indicators)
                indicators['symbol'] = symbol
                indicators['speculative_score'] = speculative_score
                results.append(indicators)
                
        except Exception as e:
            continue
    
    print("\n\n成功分析 {} 只股票".format(len(results)))
    
    # 按投机评分排序
    df_results = pd.DataFrame(results)
    df_results = df_results.sort_values('speculative_score', ascending=False)
    
    # 保存详细结果
    df_results.to_csv('sp500_analysis_results.csv', index=False)
    
    # 打印Top 30
    print("\n" + "=" * 80)
    print("技术面最具投机潜力TOP 30股票")
    print("=" * 80)
    print()
    
    print("{:<4} {:<8} {:<10} {:<6} {:<10} {:<8} {:<8} {:<8} {:<8}".format(
        '排名', '代码', '价格', '得分', 'MA状态', 'RSI', 'MACD', 'BB位置', '波动率'))
    print("-" * 80)
    
    for idx, (i, row) in enumerate(df_results.head(30).iterrows()):
        rank = idx + 1
        macd_signal = '买入' if row['macd_bullish'] else '卖出'
        print("{:<4} {:<8} {:<10.2f} {:<6.1f} {:<10} {:<8.1f} {:<8} {:<8.1f} {:<8.2f}".format(
            rank, row['symbol'], row['current_price'], row['speculative_score'], 
            row['ma_status'], row['rsi_14'], macd_signal, 
            row['bb_position'], row['volatility_20d']))
    
    print()
    
    # 保存Top 30
    top30_cols = ['symbol', 'current_price', 'speculative_score', 'ma_status', 
                  'rsi_14', 'macd_bullish', 'bb_position', 'volatility_20d',
                  'momentum_20d', 'atr_percent', 'volume_ratio']
    top30 = df_results.head(30)[top30_cols]
    top30.to_csv('top30_speculative_stocks.csv', index=False)
    
    # 生成分析报告
    generate_report(df_results.head(30), df_results)
    
    print("=" * 60)
    print("分析完成！")
    print("生成文件:")
    print("  - sp500_analysis_results.csv (所有股票分析结果)")
    print("  - top30_speculative_stocks.csv (Top 30股票)")
    print("  - technical_analysis_report.md (完整分析报告)")
    print("=" * 60)

def generate_report(top30_df, all_df):
    """生成Markdown分析报告"""
    
    report = """# S&P 500成分股技术分析报告

**报告日期**: {report_date}  
**分析范围**: S&P 500主要成分股  
**分析方法**: 均线系统、RSI、MACD、布林带、波动率分析

---

## 一、执行摘要

### 分析概述

本次技术分析覆盖了**{total_stocks}只**S&P 500成分股，通过多维度技术指标综合评估，筛选出当前技术面最具投机潜力的股票。

### 核心发现

| 指标 | 数值 |
|------|------|
| 分析股票数量 | {total_stocks}只 |
| 平均投机评分 | {avg_score:.1f}分 |
| 最高评分 | {max_score:.1f}分 |
| 均线多头排列 | {ma_bullish}只 |
| MACD金叉 | {macd_bullish}只 |
| RSI超卖(<40) | {rsi_oversold}只 |
| RSI超买(>70) | {rsi_overbought}只 |

---

## 二、Top 30 技术面最具投机潜力股票

| 排名 | 代码 | 价格 | 评分 | 均线 | RSI | MACD | 布林带 | 20日波动率 |
|------|------|------|------|------|-----|------|--------|-----------|
""".format(
        report_date=datetime.now().strftime('%Y-%m-%d'),
        total_stocks=len(all_df),
        avg_score=all_df['speculative_score'].mean(),
        max_score=all_df['speculative_score'].max(),
        ma_bullish=len(all_df[all_df['ma_status']=='bullish']),
        macd_bullish=len(all_df[all_df['macd_bullish']]),
        rsi_oversold=len(all_df[all_df['rsi_14']<40]),
        rsi_overbought=len(all_df[all_df['rsi_14']>70])
    )
    
    for idx, (i, row) in enumerate(top30_df.iterrows()):
        rank = idx + 1
        macd_text = '金叉' if row['macd_bullish'] else '死叉'
        report += "| {} | {} | ${:.2f} | **{:.1f}** | {} | {:.1f} | {} | {:.1f}% | {:.2f}% |\n".format(
            rank, row['symbol'], row['current_price'], row['speculative_score'],
            row['ma_status'], row['rsi_14'], macd_text, 
            row['bb_position'], row['volatility_20d'])
    
    report += """
---

## 三、技术指标解读

### 3.1 均线系统分析

| 均线状态 | 数量 | 占比 | 解读 |
|----------|------|------|------|
| 多头排列 | {ma_bullish_count} | {ma_bullish_pct:.1f}% | 短期均线>中期均线>长期均线 |
| 震荡整理 | {ma_mixed_count} | {ma_mixed_pct:.1f}% | 均线缠绕，方向不明 |
| 空头排列 | {ma_bearish_count} | {ma_bearish_pct:.1f}% | 均线呈空头排列，下降趋势 |

### 3.2 RSI分布

| RSI区间 | 数量 | 占比 | 信号 |
|---------|------|------|------|
| 超买 (>70) | {rsi_ob} | {rsi_ob_pct:.1f}% | 可能回调 |
| 强势 (55-70) | {rsi_strong} | {rsi_strong_pct:.1f}% | 强势上涨 |
| 中性 (45-55) | {rsi_neutral} | {rsi_neutral_pct:.1f}% | 震荡整理 |
| 弱势 (40-45) | {rsi_weak} | {rsi_weak_pct:.1f}% | 偏弱整理 |
| 超卖 (<40) | {rsi_os} | {rsi_os_pct:.1f}% | 可能有反弹机会 |

### 3.3 MACD信号

| MACD状态 | 数量 | 占比 |
|----------|------|------|
| 金叉 (看涨) | {macd_gold} | {macd_gold_pct:.1f}% |
| 死叉 (看跌) | {macd_dead} | {macd_dead_pct:.1f}% |

---

## 四、投机机会分类

### 4.1 高评分股票推荐

""".format(
        ma_bullish_count=len(all_df[all_df['ma_status']=='bullish']),
        ma_bullish_pct=len(all_df[all_df['ma_status']=='bullish'])/len(all_df)*100,
        ma_mixed_count=len(all_df[all_df['ma_status']=='mixed']),
        ma_mixed_pct=len(all_df[all_df['ma_status']=='mixed'])/len(all_df)*100,
        ma_bearish_count=len(all_df[all_df['ma_status']=='bearish']),
        ma_bearish_pct=len(all_df[all_df['ma_status']=='bearish'])/len(all_df)*100,
        rsi_ob=len(all_df[all_df['rsi_14']>70]),
        rsi_ob_pct=len(all_df[all_df['rsi_14']>70])/len(all_df)*100,
        rsi_strong=len(all_df[(all_df['rsi_14']>=55) & (all_df['rsi_14']<=70)]),
        rsi_strong_pct=len(all_df[(all_df['rsi_14']>=55) & (all_df['rsi_14']<=70)])/len(all_df)*100,
        rsi_neutral=len(all_df[(all_df['rsi_14']>=45) & (all_df['rsi_14']<55)]),
        rsi_neutral_pct=len(all_df[(all_df['rsi_14']>=45) & (all_df['rsi_14']<55)])/len(all_df)*100,
        rsi_weak=len(all_df[(all_df['rsi_14']>=40) & (all_df['rsi_14']<45)]),
        rsi_weak_pct=len(all_df[(all_df['rsi_14']>=40) & (all_df['rsi_14']<45)])/len(all_df)*100,
        rsi_os=len(all_df[all_df['rsi_14']<40]),
        rsi_os_pct=len(all_df[all_df['rsi_14']<40])/len(all_df)*100,
        macd_gold=len(all_df[all_df['macd_bullish']]),
        macd_gold_pct=len(all_df[all_df['macd_bullish']])/len(all_df)*100,
        macd_dead=len(all_df[~all_df['macd_bullish']]),
        macd_dead_pct=len(all_df[~all_df['macd_bullish']])/len(all_df)*100
    )
    
    # Top 5详细分析
    for idx, (i, row) in enumerate(top30_df.head(5).iterrows()):
        rank = idx + 1
        report += """#### {}. {} - 评分 {:.1f}

| 指标 | 数值 | 信号 |
|------|------|------|
| 当前价格 | ${price:.2f} | - |
| 均线状态 | {ma_status} | {ma_signal} |
| RSI(14) | {rsi:.1f} | {rsi_signal} |
| MACD | {macd} | {macd_signal} |
| 布林带位置 | {bb_pos:.1f}% | {bb_signal} |
| 20日波动率 | {vol:.2f}% | {vol_signal} |
| 20日动能 | {mom:.2f}% | {mom_signal} |

""".format(
            rank, row['symbol'], row['speculative_score'],
            price=row['current_price'],
            ma_status=row['ma_status'],
            ma_signal='看涨' if row['ma_status']=='bullish' else '震荡' if row['ma_status']=='mixed' else '看跌',
            rsi=row['rsi_14'],
            rsi_signal='超买' if row['rsi_14']>70 else '超卖' if row['rsi_14']<40 else '中性',
            macd='金叉' if row['macd_bullish'] else '死叉',
            macd_signal='看涨' if row['macd_bullish'] else '看跌',
            bb_pos=row['bb_position'],
            bb_signal='接近下轨，反弹空间大' if row['bb_position']<20 else '接近上轨，有压力' if row['bb_position']>80 else '中间位置',
            vol=row['volatility_20d'],
            vol_signal='高波动' if row['volatility_20d']>2.5 else '适中' if row['volatility_20d']>1.5 else '低波动',
            mom=row['momentum_20d'],
            mom_signal='上涨动能强' if row['momentum_20d']>5 else '下跌动能强' if row['momentum_20d']<-5 else '动能中性'
        )
    
    report += """
### 4.2 高波动高机会股票 (波动率>2.5%)

"""
    
    high_vol = top30_df[top30_df['volatility_20d'] > 2.5].head(10)
    for i, row in high_vol.iterrows():
        report += "- **{}**: 波动率 {:.2f}%, 评分 {:.1f}\n".format(row['symbol'], row['volatility_20d'], row['speculative_score'])
    
    report += """

### 4.3 潜在反弹机会 (RSI<40)

"""
    
    oversold = top30_df[top30_df['rsi_14'] < 40].head(10)
    for i, row in oversold.iterrows():
        report += "- **{}**: RSI {:.1f}, 评分 {:.1f}\n".format(row['symbol'], row['rsi_14'], row['speculative_score'])
    
    report += """

---

## 五、投资建议

### 6.1 短期交易机会

| 策略 | 股票池 | 风险提示 |
|------|--------|---------|
| 突破追涨 | 均线多头排列 + MACD金叉 | 设好止损 |
| 超卖反弹 | RSI<40 + 布林带下轨 | 快进快出 |
| 高波动搏杀 | 波动率>2.5% + 成交量放大 | 严格仓位管理 |

### 6.2 风险提示

1. **市场风险**: 本分析基于历史技术数据，不构成投资建议
2. **个股风险**: 个股可能受到公司特定因素影响
3. **波动风险**: 高波动股票可能快速亏损
4. **时效性**: 技术分析结论可能快速变化

### 6.3 仓位建议

| 风险偏好 | 单只仓位 | 总仓位 |
|----------|---------|--------|
| 保守 | <=2% | <=10% |
| 稳健 | <=5% | <=20% |
| 激进 | <=10% | <=30% |

---

## 六、数据附录

### 6.1 完整数据文件

- `sp500_analysis_results.csv` - 所有{total}只股票分析结果
- `top30_speculative_stocks.csv` - Top 30投机潜力股票
- `technical_analysis_report.md` - 本分析报告

### 6.2 分析参数

| 参数 | 设置 |
|------|------|
| 分析周期 | 1年历史数据 |
| 均线周期 | 20日、50日、200日 |
| RSI周期 | 14日 |
| MACD参数 | 12, 26, 9 |
| 布林带周期 | 20日，2倍标准差 |
| 波动率周期 | 20日、60日 |

---

## 免责声明

本报告仅供技术分析研究参考，不构成任何投资建议。投资者应根据自身风险承受能力谨慎决策。

---

**报告生成时间**: {gen_time}
""".format(
        total=len(all_df),
        gen_time=datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    )
    
    with open('technical_analysis_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    print("\n分析报告已生成: technical_analysis_report.md")

if __name__ == "__main__":
    main()
