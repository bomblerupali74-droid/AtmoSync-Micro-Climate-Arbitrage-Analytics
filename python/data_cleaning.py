
import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/03.weather_data.csv.xls")

print("Original Dataset Shape:", df.shape)

# Convert date_time
df["date_time"] = pd.to_datetime(df["date_time"], errors="coerce")

# Handle holiday missing values
df["is_holiday"] = df["is_holiday"].fillna("No Holiday")

# Check duplicate rows
print("Duplicate Rows:", df.duplicated().sum())

# Remove duplicate rows
df = df.drop_duplicates()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check data information
print("\nDataset Information:")
print(df.info())

# Final dataset shape
print("\nFinal Dataset Shape:", df.shape)

# Create cleaned data folder
os.makedirs("data/processed", exist_ok=True)

# Save cleaned dataset
df.to_csv("data/processed/weather_cleaned.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
