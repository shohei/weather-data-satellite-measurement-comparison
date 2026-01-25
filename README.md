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


## 月別の降水量の比較
スクリプト:                              
monthly_precipitation_analysis.py                
                                                   
  出力内容:                                        
  1. 月別降水量の合計値表 - 2024年4月〜2025年12月までの全21ヶ月分 
  2. 月別降水量の日平均値表                        
  3. 比較グラフ -  monthly_precipitation_comparison.pngに保存       
![](monthly_precipitation_comparison.png)  
                                                   
  主な傾向:                                        
  - 全期間の総降水量: 観測値 2625.8mm / 衛星予測   
  2492.4mm                                         
  - 2024年4〜5月は両データで高い降水量（月合計200mm
  超                            
  - 2025年3月は観測値が0mmに対し衛星予測は156mm（大
  きな乖離
  - 日平均では観測4.31mm/日、衛星4.09mm/日でほぼ同 
  程度                                        
                                                   
  実行方法:                                        
```
  source venv/bin/activate                         
  python monthly_precipitation_analysis.py 
```
