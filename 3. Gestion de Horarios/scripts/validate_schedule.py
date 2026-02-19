import pandas as pd
import sys
import os

def find_header_row(df):
    """Finds the row index containing 'LUNES' or 'Monday'."""
    for idx, row in df.iterrows():
        # Check if any string value in the row contains "LUNES" (case insensitive)
        row_str = row.astype(str).str.upper()
        if row_str.str.contains('LUNES').any():
            return idx
    return -1

def validate_schedule(file_path):
    print(f"--- Validating Schedule: {os.path.basename(file_path)} ---")
    
    try:
        # Load excel, no header initially to find it manually
        df_raw = pd.read_excel(file_path, header=None)
        
        header_idx = find_header_row(df_raw)
        if header_idx == -1:
            print("ERROR: Could not find header row (looking for 'LUNES').")
            return

        # Reload with correct header
        # Actually, since the header might be messy with merged cells, let's just use the raw dataframe using the index
        
        # Helper to get value at row, col
        def get_val(r, c):
            return df_raw.iloc[r, c]

        # Identify column indices based on header row
        header_row = df_raw.iloc[header_idx]
        
        # Map: Day -> (Shift Column Index, Hours Column Index)
        # We look for "LUNES", "MARTES", etc.
        days = ['LUNES', 'MARTES', 'MIERCOLES', 'JUEVES', 'VIERNES', 'SABADO', 'DOMINGO']
        # Note: standardizing queries. The file had "miercoles" without accent usually?
        # The file peek showed: "miercoles", "martes" (lowercase). So be case insensitive.
        
        day_cols = {}
        processed_cols = set()
        
        # Simple heuristic: Find column with Day Name, then next column is likely Hours (Hs)
        for col_idx in range(len(header_row)):
            val = str(header_row[col_idx]).upper()
            
            # Normalize common spelling issues
            if "MIÉRCOLES" in val: val = "MIERCOLES"
            if "SÁBADO" in val: val = "SABADO"
            
            for day in days:
                if day in val and day not in day_cols:
                    day_cols[day] = {'shift_col': col_idx, 'hs_col': col_idx + 1}
                    break
        
        # Check if we found all days
        print(f"Found columns for: {list(day_cols.keys())}")
        
        # Find Name column (usually "Nombre" or "Colaborador")
        name_col = -1
        for col_idx in range(len(header_row)):
            val = str(header_row[col_idx]).upper()
            if "NOMBRE" in val or "COLABORADOR" in val:
                name_col = col_idx
                break
        
        if name_col == -1:
             # Fallback: assume column 2 if not found, based on inspection
             name_col = 2
             print("Warning: Name column not explicitly found, assuming Column 2.")

        print(f"Name Column Index: {name_col}")
        
        # Iterate data rows
        # Start 2 rows after header? Or just check if 'Hs' column is a number
        start_row = header_idx + 2 # Skip header and maybe empty line
        
        results = []
        
        for idx in range(start_row, len(df_raw)):
            row = df_raw.iloc[idx]
            
            # Stop if name is empty or row looks like footer
            name = str(row[name_col])
            if name == 'nan' or name.strip() == '' or "TOTAL" in name.upper():
                continue
                
            total_hours = 0
            days_off = 0
            
            # Detailed breakdown
            daily_stats = {}
            
            for day in days:
                if day in day_cols:
                    hs_col = day_cols[day]['hs_col']
                    shift_col = day_cols[day]['shift_col']
                    
                    try:
                        hours = float(row[hs_col])
                    except:
                        hours = 0.0
                    
                    shift_val = str(row[shift_col]).upper()
                    
                    total_hours += hours
                    
                    # Logic for Day Off: Either 'LIBRE' in shift text OR 0 hours (but 0 hours might just be missing data?)
                    # Briefing says "≥ 1 day off". Usually marked as "LIBRE".
                    if "LIBRE" in shift_val or hours == 0:
                         days_off += 1
            
            violations = []
            if total_hours > 48:
                violations.append(f"CRITICAL: Exceeds 48h ({total_hours}h)")
            elif total_hours > 40:
                violations.append(f"WARNING: Exceeds 40h ({total_hours}h) - Check if Female")
                
            if days_off < 1:
                violations.append("CRITICAL: No Day Off found")
                
            status = "PASS" if not violations else "FAIL"
            
            results.append({
                "Employee": name,
                "Total Hours": total_hours,
                "Days Off": days_off,
                "Status": status,
                "Violations": "; ".join(violations)
            })
            
        # Convert to DataFrame for display
        res_df = pd.DataFrame(results)
        if not res_df.empty:
            print("\n--- Validation Results ---")
            print(res_df.to_string(index=False))
            
            # Save to CSV for the user
            output_dir = "output"
            os.makedirs(output_dir, exist_ok=True)
            output_file = os.path.join(output_dir, f"validation_report_{os.path.basename(file_path)}.csv")
            res_df.to_csv(output_file, index=False)
            print(f"\nSaved report to: {output_file}")
        else:
            print("No valid staff rows found.")

    except Exception as e:
        print(f"Error validating file: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python validate_schedule.py <file_path>")
        sys.exit(1)
    
    validate_schedule(sys.argv[1])
