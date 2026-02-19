import pandas as pd
import os

print("--- INSPECTION START ---")

import sys

print("--- INSPECTION START ---")

if len(sys.argv) < 2:
    print("Usage: python inspect_excel.py <filepath>")
    sys.exit(1)

target_file = sys.argv[1]

if os.path.exists(target_file):
    print(f"\n--- Inspecting {target_file} ---")
    try:
        if target_file.endswith('.csv'):
             df = pd.read_csv(target_file, nrows=5, encoding='latin1', on_bad_lines='skip')
        else:
             df = pd.read_excel(target_file, nrows=5)
             
        print("Columns found:")
        print(df.columns.tolist())
        print("Sample Data (Head 3):")
        print(df.head(3))
        
        # Check likely date columns
        for c in df.columns:
            if 'date' in str(c).lower() or 'trx' in str(c).lower() or 'arrival' in str(c).lower():
                print(f"Sample {c} (Dtype: {df[c].dtype}): {df[c].head(3).tolist()}")
                
    except Exception as e:
        print(f"Error reading {target_file}: {e}")
else:
    print(f"{target_file} not found.")

# P112.csv
P112_CSV = "input/P112.csv"
if os.path.exists(P112_CSV):
    print(f"\n--- Inspecting {P112_CSV} ---")
    try:
        # P112 is CSV
        df = pd.read_csv(P112_CSV, nrows=5)
        print("Columns found:")
        print(df.columns.tolist())
        print("Sample Data (Head 3):")
        print(df.head(3))
        
         # Check likely date columns
        for c in df.columns:
            if 'arrival' in str(c).lower() or 'departure' in str(c).lower():
                print(f"Sample {c} (Dtype: {df[c].dtype}): {df[c].head(3).tolist()}")
                
    except Exception as e:
        print(f"Error reading P112: {e}")
else:
    print(f"{P112_CSV} not found.")

print("\n--- INSPECTION END ---")
