#!/usr/bin/env python3
"""
月別降水量分析スクリプト
観測データ(sensor_pcp)と衛星予測データ(sat_pcp)を月別に集計し、表とグラフで表示します。
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib

# 日本語フォントの設定
matplotlib.rcParams['font.family'] = 'Hiragino Sans'

# CSVファイルの読み込み
df = pd.read_csv('weather_comparison_merged.csv')

# 日付列をdatetime型に変換
df['date'] = pd.to_datetime(df['date'])

# 月の列を追加
df['month'] = df['date'].dt.to_period('M')

# 月別に降水量を集計（合計）
monthly_sum = df.groupby('month').agg({
    'sensor_pcp': 'sum',
    'sat_pcp': 'sum'
}).round(2)

# 月別に降水量を集計（平均）
monthly_mean = df.groupby('month').agg({
    'sensor_pcp': 'mean',
    'sat_pcp': 'mean'
}).round(2)

# 表の表示
print("=" * 60)
print("月別降水量 - 合計値")
print("=" * 60)
print(f"{'月':<12} {'観測(sensor_pcp)':<20} {'衛星(sat_pcp)':<20}")
print("-" * 60)
for month, row in monthly_sum.iterrows():
    print(f"{str(month):<12} {row['sensor_pcp']:<20.2f} {row['sat_pcp']:<20.2f}")
print("-" * 60)
print(f"{'総計':<12} {monthly_sum['sensor_pcp'].sum():<20.2f} {monthly_sum['sat_pcp'].sum():<20.2f}")
print()

print("=" * 60)
print("月別降水量 - 日平均値")
print("=" * 60)
print(f"{'月':<12} {'観測(sensor_pcp)':<20} {'衛星(sat_pcp)':<20}")
print("-" * 60)
for month, row in monthly_mean.iterrows():
    print(f"{str(month):<12} {row['sensor_pcp']:<20.2f} {row['sat_pcp']:<20.2f}")
print("-" * 60)
print(f"{'全期間平均':<12} {monthly_mean['sensor_pcp'].mean():<20.2f} {monthly_mean['sat_pcp'].mean():<20.2f}")
print()

# グラフの作成
fig, axes = plt.subplots(2, 1, figsize=(12, 10))

# 月のラベル
months = [str(m) for m in monthly_sum.index]
x = range(len(months))
width = 0.35

# 合計グラフ
ax1 = axes[0]
bars1 = ax1.bar([i - width/2 for i in x], monthly_sum['sensor_pcp'], width, label='観測 (sensor_pcp)', color='steelblue')
bars2 = ax1.bar([i + width/2 for i in x], monthly_sum['sat_pcp'], width, label='衛星 (sat_pcp)', color='coral')
ax1.set_xlabel('月')
ax1.set_ylabel('降水量 (mm)')
ax1.set_title('月別降水量（合計）')
ax1.set_xticks(x)
ax1.set_xticklabels(months, rotation=45)
ax1.legend()
ax1.grid(axis='y', alpha=0.3)

# 棒グラフに値を表示
for bar in bars1:
    height = bar.get_height()
    ax1.annotate(f'{height:.1f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom', fontsize=8)
for bar in bars2:
    height = bar.get_height()
    ax1.annotate(f'{height:.1f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom', fontsize=8)

# 日平均グラフ
ax2 = axes[1]
bars3 = ax2.bar([i - width/2 for i in x], monthly_mean['sensor_pcp'], width, label='観測 (sensor_pcp)', color='steelblue')
bars4 = ax2.bar([i + width/2 for i in x], monthly_mean['sat_pcp'], width, label='衛星 (sat_pcp)', color='coral')
ax2.set_xlabel('月')
ax2.set_ylabel('降水量 (mm)')
ax2.set_title('月別降水量（日平均）')
ax2.set_xticks(x)
ax2.set_xticklabels(months, rotation=45)
ax2.legend()
ax2.grid(axis='y', alpha=0.3)

# 棒グラフに値を表示
for bar in bars3:
    height = bar.get_height()
    ax2.annotate(f'{height:.1f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom', fontsize=8)
for bar in bars4:
    height = bar.get_height()
    ax2.annotate(f'{height:.1f}',
                xy=(bar.get_x() + bar.get_width() / 2, height),
                xytext=(0, 3),
                textcoords="offset points",
                ha='center', va='bottom', fontsize=8)

plt.tight_layout()
plt.savefig('monthly_precipitation_comparison.png', dpi=150, bbox_inches='tight')
plt.show()

print("グラフを 'monthly_precipitation_comparison.png' に保存しました。")
