import os
import numpy as np
from osgeo import gdal
from decimal import Decimal, getcontext
import matplotlib.pyplot as plt

getcontext().prec = 28

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(CURRENT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "01_Data")
OUT_DIR = os.path.join(BASE_DIR, "03_Outputs")
os.makedirs(OUT_DIR, exist_ok=True)

years = [2020, 2021, 2022, 2023]
valid_years = []
total_carbons = []

for year in years:
    red_path = os.path.join(DATA_DIR, f"Huangshan_{year}_B04.tif")
    nir_path = os.path.join(DATA_DIR, f"Huangshan_{year}_B08.tif")
    
    if not os.path.exists(red_path) or not os.path.exists(nir_path):
        print(f"⚠️ 缺失 {year} 年数据，跳过该年计算。")
        continue
        
    ds_red = gdal.Open(red_path)
    ds_nir = gdal.Open(nir_path)
    red = ds_red.GetRasterBand(1).ReadAsArray().astype(np.float32)
    nir = ds_nir.GetRasterBand(1).ReadAsArray().astype(np.float32)

    valid_mask = (red > 0) & (nir > 0)
    red[~valid_mask] = np.nan
    nir[~valid_mask] = np.nan

    ndvi = (nir - red) / (nir + red + 1e-10)
    carbon = (500 * ndvi) * 0.5
    carbon[ndvi <= 0.1] = np.nan

    geo = ds_red.GetGeoTransform()
    pixel_area_ha = (float(Decimal(str(geo[1])) * Decimal(str(abs(geo[5]))))) / 10000.0
    total_tons = np.nansum(carbon * pixel_area_ha)
    
    if not np.isnan(total_tons) and total_tons > 0:
        valid_years.append(year)
        total_carbons.append(total_tons)
        print(f"✅ {year} 年碳储量: {total_tons:.2f} 吨")

# 出图
plt.figure(figsize=(8, 5))
plt.plot(valid_years, total_carbons, marker='o', color='#2ca02c', linewidth=2, markersize=8)
plt.title('Huangshan Carbon Stock Trend (Real Data)', fontsize=14)
plt.xlabel('Year')
plt.ylabel('Carbon Stock (Tons)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.savefig(os.path.join(OUT_DIR, "Huangshan_Trend_Final.png"), dpi=300, bbox_inches='tight')
plt.close()

if len(valid_years) < 2:
    print("❌ 致命错误：有效年份少于2年，无法生成有意义的趋势折线图！")
else:
    print("🎉 多时相趋势图已生成至 03_Outputs。")