import csv

# 1. 读取 CSV 并收集去重后的 locationid 及其经纬度
locations = {}

with open('./th/pm25_data_th.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        loc_id = row.get('location_id', '').strip()
        longitude = row.get('longitude', '').strip()
        latitude = row.get('latitude', '').strip()  #
        
        if loc_id:
            locations[loc_id] = {
                'longitude': longitude,
                'latitude': latitude
            }

# 2. 导出为 CSV 文件
with open('pm25_location_zuobiao.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    # 写入表头
    writer.writerow(['location_id', 'longitude', 'latitude'])
    
    # 按 location_id 排序后写入数据
    for loc_id in sorted(locations.keys()):
        writer.writerow([
            loc_id,
            locations[loc_id]['longitude'],
            locations[loc_id]['latitude']
        ])

print(f"✓ 已导出 {len(locations)} 个站点到 output.csv")