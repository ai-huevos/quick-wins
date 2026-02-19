import pandas as pd
import os

def load_excel_safe(filepath, sheet_name=0, header_row=0):
    """
    Loads an Excel file safely, handling common errors.
    Returns DataFrame or None if failed.
    """
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return None
    
    try:
        df = pd.read_excel(filepath, sheet_name=sheet_name, header=header_row)
        # Normalize headers: strip text, lower case
        df.columns = [str(c).strip().lower() for c in df.columns]
        return df
    except Exception as e:
        print(f"❌ Error reading {filepath}: {e}")
        return None

def normalize_date_column(df, col_name):
    """
    Tries to convert a column to datetime objects.
    """
    if col_name in df.columns:
        df[col_name] = pd.to_datetime(df[col_name], errors='coerce')
    return df
