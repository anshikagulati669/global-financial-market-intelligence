import os
import pandas as pd
from sqlalchemy import create_engine

# -----------------------------
# MySQL Configuration
# -----------------------------
from sqlalchemy import create_engine
from urllib.parse import quote_plus

USERNAME = "root"
PASSWORD = quote_plus("Ayush@669")   # Put your real password here
HOST = "localhost"
DATABASE = "FinancialMarketDB"

engine = create_engine(
    f"mysql+pymysql://{USERNAME}:{PASSWORD}@{HOST}:3306/{DATABASE}"
)
# Folder containing cleaned CSV files
DATA_FOLDER = "data/cleaned"

print("=" * 60)
print("IMPORTING DATA INTO MYSQL")
print("=" * 60)

for file in os.listdir(DATA_FOLDER):

    if file.endswith(".csv"):

        table_name = file.replace(".csv", "").lower()

        file_path = os.path.join(DATA_FOLDER, file)

        print(f"Importing {table_name}...")

        df = pd.read_csv(file_path)

        # Store data in MySQL
        df.to_sql(
            name=table_name,
            con=engine,
            if_exists="replace",
            index=False
        )

        print(f"✅ {table_name} imported successfully")

print("\n🎉 All datasets imported successfully!")