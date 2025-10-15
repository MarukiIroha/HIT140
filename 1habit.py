import pandas as pd

# Load the dataset
df = pd.read_csv('dataset1.csv')  # Replace with the actual file path

# Get the habit types and their counts
habit_types = df['habit'].value_counts()

# Convert to a dictionary
habit_dict = habit_types.to_dict()

# Print the dictionary
print(habit_dict)
