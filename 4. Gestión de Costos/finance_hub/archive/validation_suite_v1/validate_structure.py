import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from common.excel_utils import load_excel_safe

# Configuration: Expected Files & Columns
# Get the finance_hub directory (parent of archive)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SCHEMA = {
    "BF_KARDEX": {
        "path": f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx",
        "sheet": "kardex MOV",
        "header_row": 0,
        "required_columns": ["codartigo", "datamov", "qtdemov"]
    },
    "BF_COST": {
        "path": f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx",
        "sheet": "CV BK 2025",
        "header_row": 2,
        "required_columns": ["marca", "grupo", "item"]
    },
    # Note: Paths for LT need to be verified with specific filenames found in subdirs
}

def validate_schema():
    print("🚀 Starting Schema Validation...\n")
    
    for key, config in SCHEMA.items():
        print(f"📄 Checking {key}...")
        path = config['path']
        
        if not os.path.exists(path):
            print(f"   ❌ FILE MISSING: {path}")
            continue
            
        df = load_excel_safe(path, sheet_name=config['sheet'], header_row=config.get('header_row', 0))
        if df is None:
            print("   ❌ FAILED TO LOAD")
            continue
            
        # Check columns
        found_cols = df.columns
        missing = [c for c in config['required_columns'] if c not in found_cols]
        
        if missing:
            print(f"   ⚠️  MISSING COLUMNS: {missing}")
            print(f"      (Found: {list(found_cols)[:5]}...)")
        else:
            print("   ✅ Structure OK")
            print(f"      Row Count: {len(df)}")
            
    print("\n🏁 Validation Complete.")

if __name__ == "__main__":
    validate_schema()
