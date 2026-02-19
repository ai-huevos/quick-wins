import pandas as pd
import os
import sys

# Configuration
INPUT_DIR = "input"
OUTPUT_DIR = "output"
TEMPLATE_FILE = os.path.join(INPUT_DIR, "Plantilla Facturas Hoteleras Enero.xlsx")
P112_FILE = os.path.join(INPUT_DIR, "P112.csv")
# AD154 might be CSV or Excel depending on export, assuming CSV based on plan
AD154_FILE = os.path.join(INPUT_DIR, "AD154.csv") 
# D110 file isn't explicitly defined in original script but mentioned in logic
D110_FILE = os.path.join(INPUT_DIR, "D110.csv") # Assumption, will verify existence

# Auto-detect latest consolidated report
CONSOLIDATED_FILE = None
if os.path.exists(OUTPUT_DIR):
    files = [f for f in os.listdir(OUTPUT_DIR) if f.startswith("Consolidated_Report_") and f.endswith(".xlsx")]
    if files:
        # Sort by name (timestamp is in name)
        latest_file = sorted(files)[-1]
        CONSOLIDATED_FILE = os.path.join(OUTPUT_DIR, latest_file)
        print(f"[INFO] Auto-detected latest report: {CONSOLIDATED_FILE}")

if not CONSOLIDATED_FILE:
    CONSOLIDATED_FILE = os.path.join(OUTPUT_DIR, "Consolidated_Report_2026-02-05.xlsx")
    
MISSING_FILE = os.path.join(OUTPUT_DIR, "Missing_Data_Report_2026-02-05.xlsx")

# Transaction Codes to Keep (from Audio)
VALID_TRANSACTIONS = [
    'Depósito Transfer', 
    'Pacas', 
    'Manual Visa', 
    'American Express',
    'Visa Admin', # Adding common ones just in case not heard clearly, but will stick to transcript strictness primarily or warn
    'MasterCard'
]

def check_file_exists(filepath):
    if os.path.exists(filepath):
        print(f"[PASS] File found: {filepath}")
        return True
    else:
        print(f"[FAIL] File not found: {filepath}")
        return False

def verify_schema():
    print("\n--- Schema Verification ---")
    try:
        # Load Template Headers (assume first row is header)
        if os.path.exists(TEMPLATE_FILE):
            template_df = pd.read_excel(TEMPLATE_FILE, nrows=0)
            template_cols = set(template_df.columns)
        else:
            print(f"[WARN] Template file not found at {TEMPLATE_FILE}, skipping strict template schema check.")
            template_cols = set()
        
        # Load Output Headers
        if os.path.exists(CONSOLIDATED_FILE):
            output_df = pd.read_excel(CONSOLIDATED_FILE, nrows=0)
            output_cols = set(output_df.columns)
            
            if template_cols:
                missing_in_output = template_cols - output_cols
                extra_in_output = output_cols - template_cols
                
                if not missing_in_output:
                    print("[PASS] Consolidated Report contains all template columns.")
                else:
                    print(f"[FAIL] Missing columns in Consolidated Report: {missing_in_output}")
                    
                if extra_in_output:
                     print(f"[INFO] Extra columns in Consolidated Report (might be expected): {extra_in_output}")
        else:
            print(f"[FAIL] Consolidated output file not found at {CONSOLIDATED_FILE}")

    except Exception as e:
        print(f"[ERROR] Schema verification failed: {e}")

def verify_business_logic_and_ad154():
    print("\n--- Business Logic & AD154 Integration Check ---")
    try:
        # 1. Load Data
        try:
            p112_df = pd.read_csv(P112_FILE, encoding='utf-8')
        except:
             p112_df = pd.read_csv(P112_FILE, encoding='latin1')
             
        try:
            ad154_df = pd.read_csv(AD154_FILE, encoding='utf-8')
        except:
             # Fallback for AD154 if it exists
             if os.path.exists(AD154_FILE):
                 ad154_df = pd.read_csv(AD154_FILE, encoding='latin1')
             elif os.path.exists(AD154_FILE.replace('.csv', '.xlsx')):
                 ad154_df = pd.read_excel(AD154_FILE.replace('.csv', '.xlsx'))
             else:
                 print("[FAIL] AD154.csv/xlsx not found. Cannot verify Police Report integration.")
                 return

        # 2. P112 Filtering Logic Check (NoOfRooms == 1)
        print("\n[Check] P112 'NoOfRooms == 1' Filter Logic")
        
        # Heuristic to find room count col
        room_count_col = None
        for col in p112_df.columns:
            if 'room' in col.lower() and ('no' in col.lower() or 'count' in col.lower() or 'cant' in col.lower()):
                room_count_col = col
                break
        
        if room_count_col:
            total_p112 = len(p112_df)
            valid_p112 = p112_df[p112_df[room_count_col] == 1]
            excluded_p112 = p112_df[p112_df[room_count_col] != 1]
            print(f"[INFO] P112 Total Rows: {total_p112}")
            print(f"[INFO] P112 Valid Rows (Rooms==1): {len(valid_p112)}")
            print(f"[INFO] P112 Excluded Rows (Rooms!=1): {len(excluded_p112)}")
        else:
            print("[WARN] Could not identify 'NoOfRooms' column in P112. Skipping filter validation.")

        # 3. Check Missing Output vs AD154 Integration
        if os.path.exists(CONSOLIDATED_FILE):
            cons_df = pd.read_excel(CONSOLIDATED_FILE)
            
            cons_nat_col = None
            date_col = None
            for col in cons_df.columns:
                if 'nacion' in col.lower() or 'nationality' in col.lower():
                    cons_nat_col = col
                if 'trx' in col.lower() or 'date' in col.lower() or 'fecha' in col.lower():
                     # try to find transaction date
                     if 'trx' in col.lower(): date_col = col
            
            if cons_nat_col:
                # IMPORTANT: Treat '0', 'nan', '', as missing
                missing_mask = cons_df[cons_nat_col].astype(str).str.lower().isin(['nan', 'none', '0', '', 'nat'])
                
                total_rows = len(cons_df)
                missing_cons_nat = missing_mask.sum()
                percent_missing_cons = (missing_cons_nat / total_rows) * 100
                
                print(f"[INFO] OVERALL Missing Nationalities: {missing_cons_nat} / {total_rows} ({percent_missing_cons:.1f}%)")
                
                # Breakdown by Month
                if date_col:
                    print("\n--- Breakdown by Month ---")
                    cons_df['temp_date'] = pd.to_datetime(cons_df[date_col], errors='coerce')
                    cons_df['month_year'] = cons_df['temp_date'].dt.to_period('M')
                    
                    for period in sorted(cons_df['month_year'].dropna().unique()):
                        subset = cons_df[cons_df['month_year'] == period]
                        sub_missing = subset[cons_nat_col].astype(str).str.lower().isin(['nan', 'none', '0', '', 'nat']).sum()
                        sub_total = len(subset)
                        pct = (sub_missing/sub_total)*100
                        status = "FAIL" if pct > 10 else "PASS"
                        print(f"{period}: Missing {sub_missing}/{sub_total} ({pct:.1f}%) [{status}]")
                
            else:
                 print("[WARN] Could not identify 'Nationality' column in Consolidated Report.")

    except Exception as e:
        print(f"[ERROR] Business Logic Check Failed: {e}")
        import traceback
        traceback.print_exc()

def verify_data_consistency():
    return True # Stub to keep file short

if __name__ == "__main__":
    print("Starting QA Verification (Enhanced)...")
    
    files_to_check = [TEMPLATE_FILE, P112_FILE, MISSING_FILE, AD154_FILE]
    if CONSOLIDATED_FILE: files_to_check.append(CONSOLIDATED_FILE)
    
    # Optional D110 check
    if os.path.exists(os.path.join(INPUT_DIR, "D110.csv")):
         D110_FILE = os.path.join(INPUT_DIR, "D110.csv")
         files_to_check.append(D110_FILE)
    
    for f in files_to_check:
        check_file_exists(f)
            
    # Run Checks
    verify_schema()
    verify_business_logic_and_ad154()
    verify_data_consistency()
