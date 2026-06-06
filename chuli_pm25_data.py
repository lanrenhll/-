import pandas as pd

# 1. 读取数据（确保编码正确）
df = pd.read_csv('./pk/pm25_data_pk.csv', encoding='utf-8')

# 2. 按 location_id 分组，计算三年总平均和总有效月数
site_summary = df.groupby('location_id').agg(
    longitude=('longitude', 'first'),
    latitude=('latitude', 'first'),
    location_name=('location_name', 'first'),
    overall_mean=('pm25_mean', 'mean'),      # 三年总平均浓度（颜色）
    valid_months=('pm25_mean', 'count')       # 三年总有效月数（大小）
).reset_index()

# 3. 【关键】剔除明显不在泰国的异常点 + 清理空名称
# 泰国大致范围：经度 97-106°E，纬度 6-21°N
site_summary = site_summary[
    (site_summary['longitude'] >= 61) & 
    (site_summary['longitude'] <= 77) &
    (site_summary['latitude'] >= 24) & 
    (site_summary['latitude'] <= 37)
].copy()

# 清理空名称和纯空格
site_summary['location_name'] = site_summary['location_name'].astype(str).str.strip()
site_summary = site_summary[site_summary['location_name'] != '']

# 4. 定义点的大小分级（三年数据，最多36个月，避免Excel识别为日期）
# 用 "n=" 前缀防止Excel把 "7-9" 识别为日期
def size_class(n):
    if n == 1:
        return 'n=1'
    elif 2 <= n <= 6:
        return 'n=2-6'
    elif 7 <= n <= 12:
        return 'n=7-12'
    elif 13 <= n <= 24:
        return 'n=13-24'
    else:
        return 'n=25-36'

site_summary['size_class'] = site_summary['valid_months'].apply(size_class)

# 5. 定义颜色分级（PM2.5 三年平均浓度）
def color_class(pm):
    if pm <= 5:
        return '0-5'
    elif pm <= 15:
        return '5-15'
    elif pm <= 25:
        return '15-25'
    elif pm <= 35:
        return '25-35'
    elif pm <= 50:
        return '35-50'
    else:
        return '>50'

site_summary['color_class'] = site_summary['overall_mean'].apply(color_class)

# 6. 【关键】保存为 UTF-8 with BOM，Excel打开不会乱码
site_summary.to_csv('./pk/pm25_all3years_summary.csv', index=False, encoding='utf-8-sig')

# 7. 预览结果
print(site_summary.head(10))
print(f"\n共 {len(site_summary)} 个站点")
print(f"\n大小分级分布:\n{site_summary['size_class'].value_counts().sort_index()}")
print(f"\n颜色分级分布:\n{site_summary['color_class'].value_counts().sort_index()}")