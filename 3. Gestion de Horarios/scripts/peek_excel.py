import pandas as pd
import sys

def peek_file(file_path, start_row, end_row):
    print(f"--- Peeking: {file_path} ---")
    try:
        # Load the excel file with no header to see raw positions
        df = pd.read_excel(file_path, header=None)
        
        print(f"Rows {start_row} to {end_row}:")
        print(df.iloc[start_row:end_row].to_string())
        print("\n------------------------------\n")
            
    except Exception as e:
        print(f"Error peeking file: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python peek_excel.py <file> <start_row> <end_row>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    start = int(sys.argv[2])
    end = int(sys.argv[3])
    peek_file(file_path, start, end)
