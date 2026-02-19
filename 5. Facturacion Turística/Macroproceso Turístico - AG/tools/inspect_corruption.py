import pandas as pd
import os

OUTPUT_FILE = "output/Consolidated_Report_2026-02-06_10-35-23.xlsx"

print(f"--- Inspecting {OUTPUT_FILE} ---")
if os.path.exists(OUTPUT_FILE):
    try:
        df = pd.read_excel(OUTPUT_FILE, engine='openpyxl')
        print("Success! File is readable.")
        print(df.head())
    except Exception as e:
        print(f"FAILURE: {e}")
else:
    print("File not found.")
