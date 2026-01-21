# Weather data with satellites

観測データ：24-25Weather_Mawingu.xlsx(2024年4月から2025年12月までの観測データ)

GEE上でgenerate_csvを実行→Githioro_Weather_Data_Final_Join.csvが生成される
（CHIRPSで降水量、ERA5で日射量、気温が計算される）

## プロット

### キャリブレーション前
plot.pyを使う
![](plot.png)


## キャリブレーション後
calibration_plot.pyを使う
![](calibration_plot.png)



