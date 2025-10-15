import pandas as pd
from datetime import datetime, timedelta

# 读取CSV文件
df = pd.read_csv('updated_dataset1.csv')

# 定义一个函数来检查时间是否在7:00 PM 到凌晨4:00 AM之间
def check_activity(row):
    # 1. 计算新时间
    sunset_time_str = row['sunset_time']  # 例如 '30/12/2017 16:45'
    hours_after_sunset = row['hours_after_sunset']  # 例如 2

    # 转换日落时间为datetime对象
    try:
        sunset_time = datetime.strptime(sunset_time_str, "%d/%m/%Y %H:%M")  # 更新为正确的格式
    except ValueError:
        print(f"错误：日期时间格式不匹配，日期为: {sunset_time_str}")
        return 0  # 如果日期格式错误，返回不活跃（0）

    # 加上hours_after_sunset
    new_time = sunset_time + timedelta(hours=hours_after_sunset)

    # 2. 设置当天7:00 PM 和次日凌晨4:00 AM的时间
    start_time = new_time.replace(hour=19, minute=0, second=0, microsecond=0)  # 7:00 PM
    end_time = (new_time + timedelta(days=1)).replace(hour=4, minute=0, second=0, microsecond=0)  # 凌晨4:00

    # 3. 判断新时间是否在7:00 PM到4:00 AM之间
    if start_time <= new_time <= end_time:
        return 1  # 活跃
    else:
        return 0  # 不活跃

# 使用apply方法对每一行进行处理
df['activity'] = df.apply(check_activity, axis=1)

# 输出更新后的DataFrame
print(df[['sunset_time', 'hours_after_sunset', 'activity']])

# 保存更新后的DataFrame（如果需要）
df.to_csv('updated_dataset1_with_activity.csv', index=False)
