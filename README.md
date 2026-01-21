# Weather data with satellites

観測データ：24-25Weather_Mawingu.xlsx(2024年4月から2025年12月までの観測データ)

観測場所：Githioro
![](image/measurement_location.png)
https://maps.app.goo.gl/kxkqCVjcfWazoWbu7

GEE上でgenerate_csvを実行→Githioro_Weather_Data_Final_Join.csvが生成される
（CHIRPSで降水量、ERA5で日射量、気温が計算される）

## プロット

### キャリブレーション前
1. convert_xlsx_to_csv.pyを実行→24-25Weather_Mawingu.xlsxから24-25Weather_Mawingu_Nyandarua.csvが生成される
2. plot.pyを実行
![](plot.png)

## キャリブレーション後
1. merge_measurement_and_satellite_data.pyを実行→weather_comparison_merged.csvが生成される
2. calibration_plot.pyを実行
![](calibration_plot.png)



