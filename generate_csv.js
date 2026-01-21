// 1. 位置と期間の設定
var point = ee.Geometry.Point([36.515861, -0.473972]);
var start = '2024-04-12';
var end = '2025-12-11';

// 2. 降水量 (CHIRPS)
var chirps = ee.ImageCollection("UCSB-CHG/CHIRPS/DAILY")
  .filterDate(start, end)
  .select(['precipitation'], ['pcp']);

// 3. 気温・日射量 (ERA5-Land)
var era5 = ee.ImageCollection("ECMWF/ERA5_LAND/DAILY_AGGR")
  .filterDate(start, end)
  .select(
    ['temperature_2m_max', 'temperature_2m_min', 'surface_solar_radiation_downwards_sum'],
    ['tmax', 'tmin', 'srad']
  );

// 4. 内部結合 (Inner Join): 両方のデータが存在する日だけを抽出
var filter = ee.Filter.equals({
  leftField: 'system:time_start',
  rightField: 'system:time_start'
});

var join = ee.Join.inner();
var joinedCollection = join.apply(era5, chirps, filter);

// 5. 結合されたデータから値を計算
var finalData = joinedCollection.map(function(feature) {
  var eImg = ee.Image(feature.get('primary'));
  var pImg = ee.Image(feature.get('secondary'));
  var date = eImg.date();
  
  var stats = eImg.addBands(pImg).reduceRegion({
    reducer: ee.Reducer.mean(),
    geometry: point,
    scale: 10000
  });

  return ee.Feature(null, {
    'date': date.format('YYYY-MM-dd'),
    'sat_pcp': stats.get('pcp'),
    'sat_tavg': ee.Number(stats.get('tmax')).add(ee.Number(stats.get('tmin'))).divide(2).subtract(273.15),
    'sat_solrad': ee.Number(stats.get('srad')).divide(1e6)
  });
});

// 6. CSVエクスポート
Export.table.toDrive({
  collection: finalData,
  description: 'Githioro_Weather_Data_Final_Join',
  fileFormat: 'CSV'
});

print('内部結合により、データが揃っている日のみを抽出しました。Tasksを確認してください。');
