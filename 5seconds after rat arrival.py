import pandas as pd

# Load the dataset
file_path = 'merged_dataset.csv'  # Replace with the path to your dataset
df = pd.read_csv(file_path)

# Explicitly define the datetime format to avoid warnings
date_format = "%d/%m/%Y %H:%M"

# Convert 'rat_period_start' and 'rat_period_end' columns to datetime
df['rat_period_start'] = pd.to_datetime(df['rat_period_start'], format=date_format)
df['rat_period_end'] = pd.to_datetime(df['rat_period_end'], format=date_format)

# Calculate the difference in seconds between 'rat_period_end' and 'rat_period_start'
df['seconds_after_rat_arrival'] = (df['rat_period_end'] - df['rat_period_start']).dt.total_seconds()

# Drop the original 'rat_period_start' and 'rat_period_end' columns
df.drop(['rat_period_start', 'rat_period_end'], axis=1, inplace=True)

# Save the modified dataset to a new file
output_file_path = 'path_to_save_modified_file.csv'  # Replace with the desired save path
df.to_csv(output_file_path, index=False)

# Print the shape (number of rows and columns) to check the dataset's size
print("Dataset shape:", df.shape)

# Print the first few rows of the modified dataset
print(df.head())

# Optionally print more rows
print("Last few rows of the modified dataset:")
print(df.tail())  # Print the last 5 rows for better visibility of changes
