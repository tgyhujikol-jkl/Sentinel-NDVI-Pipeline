import os
import glob
import numpy as np
from osgeo import gdal

# ==========================================
# ⚠️ 只需要根据导师的要求修改这里的三行
# ==========================================
# 1. 如果导师给的是文件夹，写文件夹路径（比如 r"C:\导师给的数据"）
# 2. 如果给的是单个文件，直接写文件路径
INPUT_PATH = r"C:\Users\王怡婷\Downloads\test\01_Data" 

# 目标格式：导师要 JPG 就写 "JPEG"，要 PNG 就写 "PNG"
TARGET_FORMAT = "JPEG" 

# 输出文件夹
OUTPUT_DIR = r"C:\Users\王怡婷\Downloads\test\03_Outputs"

# ==========================================
# 核心逻辑区（严禁修改）
# ==========================================
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

# 自动判断是单个文件还是文件夹
if os.path.isfile(INPUT_PATH):
    file_list = [INPUT_PATH]
else:
    file_list = glob.glob(os.path.join(INPUT_PATH, "*.tif"))

if len(file_list) == 0:
    print("❌ 错误：在指定路径没有找到 .tif 文件！")
else:
    print(f"准备开始转换，共找到 {len(file_list)} 个文件...")
    
    for file in file_list:
        filename = os.path.basename(file)
        out_name = os.path.splitext(filename)[0] + "." + TARGET_FORMAT.lower()
        out_path = os.path.join(OUTPUT_DIR, out_name)
        
        try:
            # 【关键防御】读取原图，先做拉伸防止JPG全黑
            ds = gdal.Open(file)
            if ds is None: continue
            arr = ds.GetRasterBand(1).ReadAsArray().astype(np.float32)
            
            p2, p98 = np.percentile(arr, (2, 98))
            arr_stretched = np.clip((arr - p2) / (p98 - p2 + 1e-10) * 255, 0, 255).astype(np.uint8)
            
            # 用一个临时的内存文件来存拉伸后的结果，然后再转格式
            driver = gdal.GetDriverByName("GTiff")
            mem_ds = driver.Create("/vsimem/temp.tif", ds.RasterXSize, ds.RasterYSize, 1, gdal.GDT_Byte)
            mem_ds.GetRasterBand(1).WriteArray(arr_stretched)
            
            # 正式转换格式
            gdal.Translate(out_path, mem_ds, format=TARGET_FORMAT)
            
            # 清理内存
            mem_ds = None
            ds = None
            print(f"✅ 成功转换: {filename} -> {out_name}")
            
        except Exception as e:
            print(f"❌ {filename} 转换失败: {e}")

print("🎉 所有格式转换任务执行完毕！")
