import pandas as pd
import sys

def inspect_file(file_path):
    print(f"--- Inspecting: {file_path} ---")
    try:
        # Load the excel file
        xl = pd.ExcelFile(file_path)
        print(f"Sheet names: {xl.sheet_names}")
        
        # Read the first sheet
        df = xl.parse(xl.sheet_names[0])
        print("\nColumns:")
        print(df.columns.tolist())
        
        print("\nFirst 3 rows:")
        print(df.head(3).to_string())
        
        print("\nData Types:")
        print(df.dtypes)
        print("\n------------------------------\n")
            
    except Exception as e:
        print(f"Error inspecting file: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python inspect_excel.py <file1> <file2> ...")
        sys.exit(1)
    
    for file_path in sys.argv[1:]:
        inspect_file(file_path)
