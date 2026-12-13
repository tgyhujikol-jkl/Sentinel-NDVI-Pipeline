import os
import logging
import planetary_computer as pc
from pystac_client import Client
import rioxarray

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(CURRENT_DIR)
DATA_DIR = os.path.join(BASE_DIR, "01_Data")
os.makedirs(DATA_DIR, exist_ok=True)

def fetch_data():
    catalog = Client.open("https://planetarycomputer.microsoft.com/api/stac/v1")
    years = [2020, 2021, 2022, 2023]
    
    for year in years:
        logging.info(f"正在检索 {year} 年数据...")
        search = catalog.search(
            collections=["sentinel-2-l2a"],
            intersects={"type": "Point", "coordinates": [118.16, 29.71]},
            datetime=f"{year}-06-01/{year}-08-31", 
            query={"eo:cloud_cover": {"lt": 20}}
        )
        
        items = list(search.items())
        if not items:
            logging.warning(f"⚠️ {year} 年无符合条件的影像，跳过。")
            continue
            
        item = items[0]
        signed_item = pc.sign(item)
        
        for band in ["B04", "B08"]:
            url = signed_item.assets[band].href
            try:
                data = rioxarray.open_rasterio(url)
                cy, cx = data.rio.height // 2, data.rio.width // 2
                sliced = data.isel(y=slice(cy-256, cy+256), x=slice(cx-256, cx+256))
                out_path = os.path.join(DATA_DIR, f"Huangshan_{year}_{band}.tif")
                sliced.rio.to_raster(out_path)
                logging.info(f"✅ 下载成功: Huangshan_{year}_{band}.tif")
            except Exception as e:
                logging.error(f"❌ {year}年{band}波段下载失败: {e}")

if __name__ == "__main__":
    fetch_data()