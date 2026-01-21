import pandas as pd

# 1. Excelファイルの読み込み
# 特定のシート名（例: 'Nyandarua'）を指定して読み込みます
file_path = '24-25Weather_Mawingu.xlsx'
sheet_name = 'Nyandarua'  # ファイル内のシート名に合わせて変更してください

try:
    # データの読み込み（10分ごとの気象データが含まれるシート）
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    
    # 2. データのクリーニング
    # 日付列（Date）が空の行は解析に不要なため削除します
    df_clean = df.dropna(subset=['Date'])
    
    # 3. CSV形式で保存
    output_file = '24-25Weather_Mawingu_Nyandarua.csv'
    df_clean.to_csv(output_file, index=False, encoding='utf-8-sig')
    
    print(f"変換が完了しました: {output_file}")

except Exception as e:
    print(f"エラーが発生しました: {e}")
