import pandas as pd

# Load the dataset
file_path = 'path_to_save_modified_file.csv'  # Replace with the path to your dataset
df = pd.read_csv(file_path)

# Print the column names to verify they exist
print("Columns in the dataset:", df.columns)

# Ensure that 'rat_arrival_number' and 'food_availability' are in the dataset
if 'rat_arrival_number' in df.columns and 'food_availability' in df.columns:
    # Filter out rows where 'rat_arrival_number' is 0
    df = df[df['rat_arrival_number'] != 0]

    # Calculate the ratio and create a new column
    df['ratio: food_availability to rat_arrival_number'] = df['food_availability'] / df['rat_arrival_number']

    # Save the modified dataset to a new file
    output_file_path = 'ratio_of_food_rat.csv'  # Replace with the desired save path
    df.to_csv(output_file_path, index=False)

    # Print the first few rows of the modified dataset
    print("Modified Dataset:")
    print(df.head())
else:
    print("Columns 'rat_arrival_number' and 'food_availability' not found in the dataset.")
