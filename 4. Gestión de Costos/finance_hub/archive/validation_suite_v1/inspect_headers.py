import sys
import os
import pandas as pd
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from common.excel_utils import load_excel_safe

# Get the finance_hub directory (parent of archive)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FILES_TO_INSPECT = [
    f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx",
    f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"
]

def inspect():
    print("🔍 Inspecting Raw File Heads...\n")
    for f in FILES_TO_INSPECT:
        print(f"📄 Reading {os.path.basename(f)}...")
        if not os.path.exists(f):
             print("   ❌ Missing")
             continue
             
        # Read without header
        try:
            df = pd.read_excel(f, header=None, nrows=15)
            print(df.to_string())
            print("-" * 50)
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    inspect()
