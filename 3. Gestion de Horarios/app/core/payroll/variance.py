import pandas as pd
from datetime import datetime
from typing import List, Dict, Any, Optional

class AttendanceVarianceChecker:
    """
    Checks for attendance variances compared to the schedule.
    - Late Arrival > 15 mins
    - Early Departure > 15 mins
    - Missing Punches
    """

    def check_file(self, file_path: str) -> List[Dict[str, Any]]:
        try:
            df = pd.read_excel(file_path, header=None)
            return self.check_dataframe(df)
        except Exception as e:
            return [{"error": str(e), "status": "ERROR"}]

    def check_dataframe(self, df: pd.DataFrame) -> List[Dict[str, Any]]:
        results = []
        
        # Determine the start column dynamically
        start_col = self._detect_start_column(df)
        if start_col == -1:
            return [{"error": "Could not detect start column for dates.", "status": "ERROR"}]

        # Iterate rows starting from 2
        for idx in range(2, len(df)):
            row = df.iloc[idx]
            
            # Simple heuristic for Name logic
            try:
                emp_id = row[1] 
                name = row[2] 
                if "130" in str(name): 
                     name = row[3] 
            except:
                name = "Unknown"
            
            if pd.isna(emp_id) and pd.isna(name):
                continue
            
            name = str(name).strip()

            # Iterate through day blocks
            for col_idx in range(start_col, len(df.columns) - 3, 8):
                # Data block: SchedIn, ActIn, SchedOut, ActOut
                if col_idx + 3 >= len(df.columns): break

                sched_in = row[col_idx]
                act_in = row[col_idx+1]
                sched_out = row[col_idx+2]
                act_out = row[col_idx+3]
                
                s_in = self._parse_dt(sched_in)
                a_in = self._parse_dt(act_in)
                s_out = self._parse_dt(sched_out)
                a_out = self._parse_dt(act_out)
                
                # Check if all values are None/NaT
                if not s_in and not a_in and not s_out and not a_out:
                    continue
                
                # Infer date - check for NaT explicitly
                if s_in and not pd.isna(s_in):
                    day_str = s_in.strftime('%Y-%m-%d')
                elif a_in and not pd.isna(a_in):
                    day_str = a_in.strftime('%Y-%m-%d')
                else:
                    day_str = "Unknown"
                
                # Check In
                if s_in and not pd.isna(s_in) and a_in and not pd.isna(a_in):
                    diff = (a_in - s_in).total_seconds() / 60
                    if diff > 15:
                        results.append({
                            "Employee": name, "Date": day_str, "Type": "LATE ARRIVAL", 
                            "Scheduled": str(s_in.time()), "Actual": str(a_in.time()), 
                            "Variance": round(diff, 1)
                        })
                elif s_in and not pd.isna(s_in) and (not a_in or pd.isna(a_in)):
                    results.append({
                        "Employee": name, "Date": day_str, "Type": "MISSING PUNCH (IN)", 
                        "Scheduled": str(s_in.time()), "Actual": "MISSING", "Variance": "N/A"
                    })
                
                # Check Out
                if s_out and not pd.isna(s_out) and a_out and not pd.isna(a_out):
                    diff = (s_out - a_out).total_seconds() / 60
                    # Early Dep: s_out > a_out by > 15
                    if diff > 15:
                         results.append({
                            "Employee": name, "Date": day_str, "Type": "EARLY DEPARTURE", 
                            "Scheduled": str(s_out.time()), "Actual": str(a_out.time()), 
                            "Variance": round(diff, 1)
                        })
                elif s_out and not pd.isna(s_out) and (not a_out or pd.isna(a_out)):
                     results.append({
                        "Employee": name, "Date": day_str, "Type": "MISSING PUNCH (OUT)", 
                        "Scheduled": str(s_out.time()), "Actual": "MISSING", "Variance": "N/A"
                    })

        return results

    def _detect_start_column(self, df: pd.DataFrame) -> int:
        if len(df) < 3: return 7
        sample_row = df.iloc[2]
        for c in range(len(df.columns)):
            val = sample_row[c]
            is_date = False
            if isinstance(val, (datetime, pd.Timestamp)):
                # Check it's not NaT
                if not pd.isna(val):
                    is_date = True
            elif isinstance(val, str) and val.strip():
                # Only check non-empty strings
                try:
                    parsed = pd.to_datetime(val)
                    if not pd.isna(parsed):
                        is_date = True
                except:
                    pass
            
            if is_date:
                return c
        return 7 # Default

    def _parse_dt(self, val: Any) -> Optional[datetime]:
        if pd.isna(val) or str(val).strip().upper() in ['F', 'FM', 'NAN', 'LIBRE']: return None
        if isinstance(val, (datetime, pd.Timestamp)): return val
        try:
            return pd.to_datetime(val)
        except:
            return None
