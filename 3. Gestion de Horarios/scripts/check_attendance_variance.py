import pandas as pd
import sys
import os
from datetime import datetime, timedelta

def check_variance(file_path):
    print(f"--- Checking Attendance Variance: {os.path.basename(file_path)} ---")
    
    try:
        df = pd.read_excel(file_path, header=None)
        
        results = []
        
        # Determine the start column dynamically
        # Find the first column in the first data row (row 2) that parses as a date
        start_col = -1
        sample_row = df.iloc[2]
        for c in range(len(df.columns)):
            val = sample_row[c]
            # Try to parse
            is_date = False
            if isinstance(val, (datetime, pd.Timestamp)):
                is_date = True
            elif isinstance(val, str):
                try:
                    pd.to_datetime(val)
                    is_date = True
                except:
                    pass
            
            if is_date:
                print(f"Detected Start Column: {c} (Value: {val})")
                start_col = c
                break
        
        if start_col == -1:
            print("Could not detect start column for dates. Defaulting to 7.")
            start_col = 7

        # Iterate rows starting from 2
        for idx in range(2, len(df)):
            row = df.iloc[idx]
            
            # ID and Name are likely at indices 1 and 2, or 2 and 3?
            # Based on inspection: Col 2 is ID, Col 3 is Name?
            # Wait, inspection said: 
            # 2: 13016419 (ID)
            # 3: AVILA... (Name)
            # But header logic above (looking for date) will confirm date pos.
            # If date is at 8, then ID/Name are before.
            
            # Let's trust inspection for ID/Name for now but fail gracefully
            try:
                emp_id = row[1] 
                name = row[2] # Trying col 2 for Name based on "AVILA" pos in peek
                if "130" in str(name): # Name looks like ID?
                     name = row[3] # Shift
            except:
                name = "Unknown"
            
            if pd.isna(emp_id) and pd.isna(name):
                continue
            
            name = str(name).strip()
            # print(f"Processing: {name}")

            # Step is 8 (4 data cols + 4 empty cols)
            for col_idx in range(start_col, len(df.columns) - 3, 8):
                # Data block: SchedIn, ActIn, SchedOut, ActOut
                sched_in = row[col_idx]
                act_in = row[col_idx+1]
                sched_out = row[col_idx+2]
                act_out = row[col_idx+3]
                
                # Helper to parse time
                def parse_dt(val):
                    if pd.isna(val) or str(val).strip().upper() in ['F', 'FM', 'NAN']: return None
                    if isinstance(val, (datetime, pd.Timestamp)): return val
                    try:
                        return pd.to_datetime(val)
                    except:
                        return None

                s_in = parse_dt(sched_in)
                a_in = parse_dt(act_in)
                s_out = parse_dt(sched_out)
                a_out = parse_dt(act_out)
                
                if not s_in and not a_in and not s_out and not a_out:
                    continue
                
                # Infer date
                if s_in:
                    day_str = s_in.strftime('%Y-%m-%d')
                elif a_in:
                    day_str = a_in.strftime('%Y-%m-%d')
                else:
                    day_str = "Unknown"
                
                # Check In
                if s_in and a_in:
                    diff = (a_in - s_in).total_seconds() / 60
                    if diff > 15:
                        results.append({"Employee": name, "Date": day_str, "Type": "LATE ARRIVAL", "Scheduled": s_in.time(), "Actual": a_in.time(), "Variance": round(diff, 1)})
                elif s_in and not a_in:
                    results.append({"Employee": name, "Date": day_str, "Type": "MISSING PUNCH (IN)", "Scheduled": s_in.time(), "Actual": "MISSING", "Variance": "N/A"})
                
                # Check Out
                if s_out and a_out:
                    diff = (s_out - a_out).total_seconds() / 60
                    # Early Dep: s_out > a_out by > 15
                    if diff > 15:
                        results.append({"Employee": name, "Date": day_str, "Type": "EARLY DEPARTURE", "Scheduled": s_out.time(), "Actual": a_out.time(), "Variance": round(diff, 1)})
                elif s_out and not a_out:
                     results.append({"Employee": name, "Date": day_str, "Type": "MISSING PUNCH (OUT)", "Scheduled": s_out.time(), "Actual": "MISSING", "Variance": "N/A"})

        res_df = pd.DataFrame(results)
        if not res_df.empty:
            print("\n--- Variance Report ---")
            print(res_df.head(20).to_string(index=False))
            print(f"\nTotal Exceptions: {len(res_df)}")
            
            output_dir = "output"
            os.makedirs(output_dir, exist_ok=True)
            output_file = os.path.join(output_dir, "attendance_variance_report.csv")
            res_df.to_csv(output_file, index=False)
            print(f"\nSaved report to: {output_file}")
        else:
            print("No variances found.")

    except Exception as e:
        print(f"Error checking variance: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python check_attendance_variance.py <file_path>")
        sys.exit(1)
    
    check_variance(sys.argv[1])
