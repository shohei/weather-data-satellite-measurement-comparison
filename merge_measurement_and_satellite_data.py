import pandas as pd

# 1. 衛星データ（GEEから出力したCSV）の読み込み
df_sat = pd.read_csv('Githioro_Weather_Data_Final_Join.csv')
# 日付形式を揃える
df_sat['date'] = pd.to_datetime(df_sat['date']).dt.date

# 2. 地上センサデータ（Excelから変換したCSV）の読み込み
# df_sensor = pd.read_csv('24-25Weather_Mawingu.xlsx - Nyandarua.csv')
df_sensor = pd.read_csv('24-25Weather_Mawingu_Nyandarua.csv')
# 日付列をdatetime型に変換
df_sensor['Date'] = pd.to_datetime(df_sensor['Date'], errors='coerce')
# 日付が不正な行を削除
df_sensor = df_sensor.dropna(subset=['Date'])

# 3. センサデータの1日単位への集計
# 降水量は「合計」、気温は「平均」、日射量は「合計」を計算
df_sensor_daily = df_sensor.groupby(df_sensor['Date'].dt.date).agg({
    'Rainfall': 'sum',
    '℃': 'mean',
    'MJ/m2': 'sum'
}).reset_index()

# カラム名を衛星データと区別しやすいように変更
df_sensor_daily.columns = ['date', 'sensor_pcp', 'sensor_tavg', 'sensor_solrad']

# 4. 2つのデータを日付（date）をキーにして結合（Inner Join）
# 両方のデータが存在する日付のみが残ります
df_merged = pd.merge(df_sensor_daily, df_sat, on='date', how='inner')

# 日付順に並び替え
df_merged = df_merged.sort_values('date')

# 5. CSVファイルとして保存
df_merged.to_csv('weather_comparison_merged.csv', index=False)

print("weather_comparison_merged.csv の生成が完了しました。")
# データの先頭数行を表示して確認
print(df_merged.head())
