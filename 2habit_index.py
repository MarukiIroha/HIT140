import pandas as pd

# Load the dataset
df = pd.read_csv('dataset1.csv')  # The file name is dataset1.csv

# Create a mapping for the habit types
habit_mapping = {
    'pick': 3,
    'rat': 2,
    'fast': 1
}

# Create a new column 'habit_index' based on the 'habit' column
df['habit_index'] = df['habit'].map(habit_mapping).fillna(0).astype(int)

# Drop the original 'habit' column and rename the new column to 'habit'
df = df.drop(columns=['habit'])

# Save the updated DataFrame to a new CSV file
df.to_csv('updated_dataset1.csv', index=False)

print("Updated dataset saved as 'updated_dataset1.csv'")
