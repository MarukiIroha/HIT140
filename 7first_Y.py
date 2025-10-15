import pandas as pd

# 读取数据集
file_path = 'ratio_of_food_rat.csv'  # 替换为您的数据集文件路径
df = pd.read_csv(file_path)

# 打印列名以确认 'risk' 列是否存在
print("数据集的列名:", df.columns)

# 确保 'start_time' 列为 datetime 类型（如果不是已经是 datetime 格式）
df['start_time'] = pd.to_datetime(df['start_time'], format='%d/%m/%Y %H:%M')

# 确保 'risk' 列为数值类型，只包含 0 和 1
df['risk'] = pd.to_numeric(df['risk'], errors='coerce')  # 将非数值转换为 NaN
df['risk'].fillna(0, inplace=True)  # 如果有 NaN 值，将其填充为 0

# 计算每个时间段的承担风险百分比
def calculate_percentage_of_risk(row, df):
    # 获取当前行的时间
    time = row['start_time']

    # 获取同一时间段的所有数据
    same_time_rows = df[df['start_time'] == time]

    # 计算 risk 为 1 的行占总行数的百分比
    total_rows = len(same_time_rows)
    risk_count = same_time_rows['risk'].sum()
    percentage_risk = (risk_count / total_rows) * 100
    return percentage_risk


# 使用 apply 方法逐行计算 'percentage_of_taking_risk'
df['percentage_of_taking_risk'] = df.apply(lambda row: calculate_percentage_of_risk(row, df), axis=1)

# 确保 'rat_minutes' 列没有丢失
if 'rat_minutes' in df.columns:
    df['rat_minutes'] = df['rat_minutes']  # 保持原有的 rat_minutes 列

# 将处理后的数据保存为新的文件
output_file_path = 'processed_dataset.csv'  # 替换为您希望保存的路径
df.to_csv(output_file_path, index=False)

print("处理后的数据已保存为 'processed_dataset.csv'")
