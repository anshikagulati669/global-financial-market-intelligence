import os
import pandas as pd

# Folder paths
RAW_FOLDER = "data/raw"
CLEAN_FOLDER = "data/cleaned"

# Create cleaned folder if it doesn't exist
os.makedirs(CLEAN_FOLDER, exist_ok=True)

print("=" * 60)
print("STARTING DATA CLEANING")
print("=" * 60)

# Read every CSV file
for file in os.listdir(RAW_FOLDER):

    if file.endswith(".csv"):

        print(f"\nCleaning {file}")

        file_path = os.path.join(RAW_FOLDER, file)

        try:

            # Read CSV
            df = pd.read_csv(file_path)

            # Remove first two unwanted rows
            df = df.iloc[2:].reset_index(drop=True)

            # Rename first column
            df.rename(columns={df.columns[0]: "Date"}, inplace=True)

            # Convert Date column
            df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

            # Remove missing dates
            df = df.dropna(subset=["Date"])

            # Remove duplicate rows
            df = df.drop_duplicates()

            # Convert numeric columns
            for col in df.columns[1:]:

                df[col] = pd.to_numeric(df[col], errors="coerce")

            # Remove rows with all missing values
            df = df.dropna(how="all")

            # Sort by Date
            df = df.sort_values("Date")

            # Save cleaned data
            output_path = os.path.join(CLEAN_FOLDER, file)

            df.to_csv(output_path, index=False)

            print(f"✓ {file} cleaned successfully")

        except Exception as e:

            print(f"Error in {file}")

            print(e)

print("\nAll datasets cleaned successfully!")