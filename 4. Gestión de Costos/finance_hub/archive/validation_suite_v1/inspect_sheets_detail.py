import sys
import os
import pandas as pd
from common.excel_utils import load_excel_safe

# Get the finance_hub directory (parent of archive)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def inspect_specific():
    # 1. Kardex MOV
    f1 = f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx"
    print(f"📄 Checking {os.path.basename(f1)} [kardex MOV]...")
    try:
        df = pd.read_excel(f1, sheet_name="kardex MOV", header=None, nrows=10)
        print(df.to_string())
    except Exception as e:
        print(e)
    
    print("-" * 50)

    # 2. CV BK 2025
    f2 = f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"
    print(f"📄 Checking {os.path.basename(f2)} [CV BK 2025]...")
    try:
        df = pd.read_excel(f2, sheet_name="CV BK 2025", header=None, nrows=10)
        print(df.to_string())
    except Exception as e:
        print(e)

if __name__ == "__main__":
    inspect_specific()
