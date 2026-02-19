import sys
import os
import pandas as pd
from common.excel_utils import load_excel_safe

# Get the finance_hub directory (parent of archive)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FILES = [
    f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx",
    f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"
]

def list_sheets():
    for f in FILES:
        if os.path.exists(f):
            xl = pd.ExcelFile(f)
            print(f"📄 {os.path.basename(f)} Sheets: {xl.sheet_names}")

if __name__ == "__main__":
    list_sheets()
