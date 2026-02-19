import pandas as pd
import math
from typing import Dict, Any

class HousekeepingOptimizer:
    """
    Calculates staffing needs based on room status (Opera Export).
    """

    def __init__(self, time_departure: int = 45, time_stayover: int = 25, shift_hours: int = 8):
        self.time_departure = time_departure
        self.time_stayover = time_stayover
        self.shift_hours = shift_hours

    def calculate_from_file(self, file_path: str) -> Dict[str, Any]:
        """
        Reads an Excel export from Opera and calculates staffing needs.
        """
        try:
            df = pd.read_excel(file_path)
            return self.calculate_from_dataframe(df)
        except Exception as e:
            return {"error": str(e), "status": "ERROR"}

    def calculate_from_dataframe(self, df: pd.DataFrame) -> Dict[str, Any]:
        """
        Calculates staffing needs from a DataFrame with 'Housekeeping Status' and 'Front Office Status'.
        """
        vacant_dirty = 0
        occupied_dirty = 0
        
        # Ensure columns exist
        if 'Housekeeping Status' not in df.columns or 'Front Office Status' not in df.columns:
             return {"error": "Missing required columns: 'Housekeeping Status', 'Front Office Status'", "status": "ERROR"}

        for idx, row in df.iterrows():
            hk_status = row.get('Housekeeping Status', '')
            fo_status = row.get('Front Office Status', '')
            
            if hk_status == 'Dirty':
                if fo_status == 'Vacant':
                    vacant_dirty += 1
                elif fo_status == 'Occupied':
                    occupied_dirty += 1
        
        # Calculate Total Minutes
        total_mins = (vacant_dirty * self.time_departure) + (occupied_dirty * self.time_stayover)
        total_hours = total_mins / 60
        
        # Calculate Staff Needed
        staff_needed = total_hours / self.shift_hours
        staff_needed_rounded = math.ceil(staff_needed)
        
        total_rooms = vacant_dirty + occupied_dirty
        avg_rooms_per_staff = total_rooms / staff_needed_rounded if staff_needed_rounded > 0 else 0

        return {
            "vacant_dirty": vacant_dirty,
            "occupied_dirty": occupied_dirty,
            "total_service_hours_needed": round(total_hours, 2),
            "staff_needed_count": staff_needed_rounded,
            "avg_rooms_per_staff": round(avg_rooms_per_staff, 1),
            "parameters": {
                "mins_per_departure": self.time_departure,
                "mins_per_stayover": self.time_stayover
            }
        }
