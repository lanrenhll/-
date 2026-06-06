import geopandas as gpd
import requests
import zipfile
import io
import os

os.makedirs("gadm_data", exist_ok=True)

def download_gadm(country_code, country_name):
    """
    从 GADM 下载国家数据
    country_code: 3位ISO代码，如 PAK, THA
    country_name: 国家英文名
    """
    # GADM 4.1 下载链接格式
    url = f"https://geodata.ucdavis.edu/gadm/gadm4.1/shp/gadm41_{country_code}_shp.zip"
    
    print(f"正在下载 {country_name} ({country_code})...")
    response = requests.get(url, timeout=120)
    
    if response.status_code != 200:
        print(f"下载失败，状态码: {response.status_code}")
        return None
    
    # 解压
    with zipfile.ZipFile(io.BytesIO(response.content)) as z:
        z.extractall(f"gadm_data/{country_code}")
    
    print(f"✓ {country_name} 下载完成")
    return f"gadm_data/{country_code}"

# 下载巴基斯坦 (ISO代码: PAK)
download_gadm("PAK", "Pakistan")

# 下载泰国 (ISO代码: THA)  
download_gadm("THA", "Thailand")