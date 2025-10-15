import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn import metrics

# Load the dataset
df = pd.read_csv("processed_dataset.csv")

# Convert 'sunset_time' to datetime and then to a numeric value (timestamp)
df['sunset_time'] = pd.to_datetime(df['sunset_time'], format='%Y-%m-%d %H:%M:%S')
df['sunset_time'] = df['sunset_time'].astype(np.int64)  # Convert to timestamp

# Define the explanatory variables (X) and the response variable (Y)
X = df[['sunset_time', 'habit_index', 'rat_minutes', 'food_availability',
        'hours_after_sunset', 'season', 'seconds_after_rat_arrival',
        'ratio: food_availability to rat_arrival_number']]
Y = df['bat_landing_to_food']  # Changed this line to 'bat_landing_to_food'

# Ensure 'season' is treated as binary (0 or 1)
X['season'] = X['season'].astype(int)

# Split dataset into training and test sets (60% train, 40% test)
X_train, X_test, Y_train, Y_test = train_test_split(X, Y, test_size=0.4, random_state=42)

# Build the multiple linear regression model
model = LinearRegression()

# Train the model
model.fit(X_train, Y_train)

# Make predictions on the test set
Y_pred = model.predict(X_test)

# Calculate performance metrics
mae = metrics.mean_absolute_error(Y_test, Y_pred)
mse = metrics.mean_squared_error(Y_test, Y_pred)
rmse = np.sqrt(mse)
r2 = metrics.r2_score(Y_test, Y_pred)

# Print the performance metrics
print("Model Performance:")
print(f"MAE: {mae}")
print(f"MSE: {mse}")
print(f"RMSE: {rmse}")
print(f"R^2: {r2}")

# Baseline Model: Predict using the mean of the training data
y_train_mean = np.mean(Y_train)
Y_pred_base = [y_train_mean] * len(Y_test)

# Calculate baseline metrics
mae_base = metrics.mean_absolute_error(Y_test, Y_pred_base)
mse_base = metrics.mean_squared_error(Y_test, Y_pred_base)
rmse_base = np.sqrt(mse_base)
r2_base = metrics.r2_score(Y_test, Y_pred_base)

# Print the baseline performance metrics
print("\nBaseline Performance:")
print(f"MAE: {mae_base}")
print(f"MSE: {mse_base}")
print(f"RMSE: {rmse_base}")
print(f"R^2: {r2_base}")

# Check if the model outperforms the baseline
if r2 > r2_base:
    print("\nThe model outperforms the baseline!")
else:
    print("\nThe model does not outperform the baseline.")
