import pandas as pd
from datetime import datetime, timedelta

# 读取数据集
set1 = pd.read_csv('updated_dataset1_with_activity.csv')
set2 = pd.read_csv('dataset2.csv')

# 确保时间列为 datetime 类型
set1['sunset_time'] = pd.to_datetime(set1['sunset_time'], format='%d/%m/%Y %H:%M')

# set2 的 time 列可能是完整的日期时间格式，需要使用正确的格式进行转换
set2['time'] = pd.to_datetime(set2['time'], format='%d/%m/%Y %H:%M').dt.time

# 定义一个函数，找到set2中时间段的最小值，并进行合并
def merge_time(row, set2, time_threshold=timedelta(minutes=5)):
    sunset_time = row['sunset_time']

    # 将 sunset_time 的日期部分去除，仅保留时间部分，方便跨日处理
    sunset_time_only = sunset_time.time()

    # 找到 set2 中所有时间段并判断是否在阈值范围内
    possible_rows = set2[(set2['time'] <= sunset_time_only) & (
            set2['time'] >= (datetime.combine(datetime.today(), sunset_time_only) - time_threshold).time())]

    # 如果没有找到符合条件的时间段，使用跨日时间判断
    if possible_rows.empty:
        # 检查是否有跨日的时间段
        possible_rows = set2[(set2['time'] <= sunset_time_only) & (set2['time'] >= (
                datetime.combine(datetime.today(), sunset_time_only) - time_threshold).time())]

    # 如果找到符合条件的时间区间
    if not possible_rows.empty:
        # 取出set2中的最接近的时间
        closest_time_row = possible_rows.iloc[0]
        closest_time = closest_time_row['time']

        # 返回最小时间，并将 set1 的时间修改为该时间
        return closest_time, closest_time_row['rat_arrival_number'], closest_time_row['food_availability'], closest_time_row['rat_minutes']
    else:
        # 如果没有找到，返回 NaT 或 None（可以根据需要选择）
        return None, 0, 0, None


# 使用 apply 将 set1 中的数据合并到 set2 中，并添加 rat_arrival_number 和 food_availability 列
set1[['merged_time', 'rat_arrival_number', 'food_availability', 'rat_minutes']] = set1.apply(
    lambda row: pd.Series(merge_time(row, set2)), axis=1)

# 处理 rat_arrival_number 列：如果是0，保持0，否则设置为1
set1['rat_arrival_number'] = set1['rat_arrival_number'].apply(lambda x: 0 if x == 0 else 1)

# 将合并后的数据保存
set1.to_csv('merged_dataset.csv', index=False)

print("合并后的数据已保存为 'merged_dataset.csv'")
