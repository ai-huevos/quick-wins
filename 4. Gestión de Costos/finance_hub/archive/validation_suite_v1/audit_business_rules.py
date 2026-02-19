import sys
import os
import pandas as pd
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from common.excel_utils import load_excel_safe

# Get the finance_hub directory (parent of archive)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COST_FILE = f"{BASE_DIR}/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"
SHEET = "CV BK 2025" # Confirmed valid sheet
HEADER_ROW = 2

def audit_cost_rule(threshold=0.40):
    print(f"⚖️  Auditing Cost Rule (Threshold: {threshold:.0%})...")
    
    df = load_excel_safe(COST_FILE, sheet_name=SHEET, header_row=HEADER_ROW)
    if df is None:
        return
        
    # The file is Pivot-style: Dates are columns.
    # We need to identify specific Month columns for "Ejecutado" (Actuals).
    # Based on inspection: Col 26='2025-11-01'. 
    # Let's verify columns again visually or just grab columns that look like dates.
    
    date_cols = [c for c in df.columns if str(c).startswith('202')]
    print(f"   Found {len(date_cols)} data columns (Months).")
    
    violations = 0
    total_checks = 0
    
    # We don't have explicit "Sales" vs "Cost" columns in this wide format?
    # Wait, the structure was: MARCA | GRUPO | ITEM | [Date1] | [Date2] ...
    # This looks like "Cost" ONLY? Or "Quantity"?
    # The file name is "CV Ejecutado" (Costo Venta Executed).
    # If this file only contains COSTS, we cannot validate "Cost < 40% Sales" without the SALES file.
    
    print("   ⚠️  WARNING: This file appears to contain only COSTS (CV).")
    print("   We need the corresponding SALES (Ventas) file to calculate the ratio.")
    print("   Check contents of '4. Costo de Venta por Sucursal...txt' or others?")
    
    # Let's dump a few rows to confirm unit/content
    print("\n   Sample Data:")
    print(df[['item'] + date_cols[-3:]].head().to_string())

if __name__ == "__main__":
    audit_cost_rule()
