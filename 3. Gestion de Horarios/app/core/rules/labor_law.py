from typing import List, Dict, Any, Tuple
import pandas as pd
import os

class LaborLawValidator:
    """
    Validates adherence to Bolivian Labor Law:
    - Max 48 hours for men
    - Max 40 hours for women (Warning)
    - At least 1 day off (Domingo preferred, but any day counts as 'LIBRE')
    """

    DAYS = ['LUNES', 'MARTES', 'MIERCOLES', 'JUEVES', 'VIERNES', 'SABADO', 'DOMINGO']

    def validate_file(self, file_path: str) -> List[Dict[str, Any]]:
        """
        Validates an Excel schedule file.
        Returns a list of dictionaries with validation results per employee.
        """
        try:
            # Load excel, no header initially to find it manually
            df_raw = pd.read_excel(file_path, header=None)
            
            header_idx = self._find_header_row(df_raw)
            if header_idx == -1:
                return [{"error": "Could not find header row (looking for 'LUNES').", "status": "ERROR"}]

            day_cols = self._map_columns(df_raw.iloc[header_idx])
            name_col = self._find_name_column(df_raw.iloc[header_idx])
            
            # Iterate data rows
            start_row = header_idx + 2 
            results = []
            
            for idx in range(start_row, len(df_raw)):
                row = df_raw.iloc[idx]
                
                # Stop if name is empty or row looks like footer
                name = str(row[name_col])
                if name == 'nan' or name.strip() == '' or "TOTAL" in name.upper():
                    continue
                    
                stats = self._calculate_hours_and_days_off(row, day_cols)
                violations = self._check_violations(stats['total_hours'], stats['days_off'])
                
                status = "PASS" if not violations else "FAIL"
                
                results.append({
                    "Employee": name,
                    "Total Hours": stats['total_hours'],
                    "Days Off": stats['days_off'],
                    "Status": status,
                    "Violations": "; ".join(violations)
                })
                
            return results

        except Exception as e:
            return [{"error": f"Error validating file: {str(e)}", "status": "ERROR"}]

    def _find_header_row(self, df: pd.DataFrame) -> int:
        for idx, row in df.iterrows():
            row_str = row.astype(str).str.upper()
            if row_str.str.contains('LUNES').any():
                return idx
        return -1

    def _map_columns(self, header_row: pd.Series) -> Dict[str, Dict[str, int]]:
        day_cols = {}
        for col_idx in range(len(header_row)):
            val = str(header_row[col_idx]).upper()
            
            # Normalize common spelling issues
            if "MIÉRCOLES" in val: val = "MIERCOLES"
            if "SÁBADO" in val: val = "SABADO"
            
            for day in self.DAYS:
                if day in val and day not in day_cols:
                    day_cols[day] = {'shift_col': col_idx, 'hs_col': col_idx + 1}
                    break
        return day_cols

    def _find_name_column(self, header_row: pd.Series) -> int:
        for col_idx in range(len(header_row)):
            val = str(header_row[col_idx]).upper()
            if "NOMBRE" in val or "COLABORADOR" in val:
                return col_idx
        # Fallback based on inspection
        return 2

    def _calculate_hours_and_days_off(self, row: pd.Series, day_cols: Dict[str, Dict[str, int]]) -> Dict[str, Any]:
        total_hours = 0.0
        days_off = 0
        
        for day in day_cols:
            hs_col = day_cols[day]['hs_col']
            shift_col = day_cols[day]['shift_col']
            
            try:
                hours = float(row[hs_col])
            except:
                hours = 0.0
            
            shift_val = str(row[shift_col]).upper()
            
            total_hours += hours
            
            if "LIBRE" in shift_val or hours == 0:
                 days_off += 1
                 
        return {"total_hours": total_hours, "days_off": days_off}

    def _check_violations(self, total_hours: float, days_off: int) -> List[str]:
        violations = []
        if total_hours > 48:
            violations.append(f"CRITICAL: Exceeds 48h ({total_hours}h)")
        elif total_hours > 40:
            violations.append(f"WARNING: Exceeds 40h ({total_hours}h) - Check if Female")
            
        if days_off < 1:
            violations.append("CRITICAL: No Day Off found")
            
        return violations
