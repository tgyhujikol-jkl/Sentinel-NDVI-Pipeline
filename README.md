# Huangshan Carbon Stock Automation System

## 📌 Project Overview
This project is an enterprise-grade, cloud-native automated pipeline designed for regional carbon stock estimation and monitoring. It leverages real Sentinel-2 satellite imagery to calculate the Normalized Difference Vegetation Index (NDVI), estimate vegetation biomass, and derive total carbon stocks. 

The system provides an end-to-end workflow: from automated cloud data fetching (STAC API) and robust data masking, to time-series trend analysis and spatial change detection.

## 🛠 Tech Stack
- **Language**: Python 3
- **Geospatial Libraries**: GDAL/OGR, Rioxarray, Pystac-client, NumPy
- **Data Source**: Microsoft Planetary Computer (Sentinel-2 L2A)
- **Visualization**: Matplotlib

## 📂 Directory Structure
- `01_Scripts/`: Core processing modules (fetch, calculate, advanced analysis).
- `02_Data/`: Raw satellite imagery (B04, B08 bands).
- `03_Outputs/`: Generated carbon density maps, trend charts, and CSV reports.
- `04_Docs/`: Methodology (IPCC coefficients) and calculation citations.

## 🚀 Core Features
- **Cloud-Native Fetching**: Automatically retrieves real satellite data via STAC API, bypassing traditional manual downloads.
- **Robust Data Handling**: Implements `try-except` blocks and `raise ValueError` assertions to intercept empty vegetation datasets, ensuring data reliability. Invalid pixels (value <= 0) are masked to `NaN` before calculations.
- **Time-Series Analysis**: Generates multi-year (2020-2022) carbon stock trend lines.
- **Change Detection**: Visualizes spatial gains and losses in carbon density using red-blue color mapping.

## ⚙️ How to Run
1. Install dependencies: 
   `pip install -r requirements.txt`
2. Execute the main pipeline: 
   `python main.py`
3. Check the `03_Outputs` folder for generated figures and CSV reports.

## 📊 Methodology & Limitations
- **Formula**: Biomass = `a * NDVI` (simulated parameters); Carbon Stock = `Biomass * Carbon Fraction (0.5)`.
- **Citation**: Carbon fraction default of 0.5 is cited from the *IPCC 2006 Guidelines for National Greenhouse Gas Inventories, Volume 4*.
- **Limitations**: The empirical coefficients are not locally validated with ground-truth data. This project serves as a methodological and engineering demonstration, not a verified carbon credit report.
