import pandas as pd
import math
import random
from typing import Dict, Any, List

class ScheduleGenerator:
    """
    Generates an optimized schedule based on Opera occupancy data and staff constraints.
    """
    
    TIME_PER_ROOM_DEPARTURE = 45 
    TIME_PER_ROOM_STAYOVER = 25 
    DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']

    def generate_schedule(self, opera_file: str, staff_file: str) -> Dict[str, Any]:
        """
        Generates schedule from file paths.
        """
        try:
            opera_df = pd.read_excel(opera_file)
            staff_df = pd.read_excel(staff_file)
            return self.generate_from_dataframes(opera_df, staff_df)
        except Exception as e:
            return {"error": str(e), "status": "ERROR"}

    def generate_from_dataframes(self, opera_df: pd.DataFrame, staff_df: pd.DataFrame) -> Dict[str, Any]:
        """
        Core logic to generate schedule.
        """
        # 1. Calculate Base Load
        vacant_dirty = 0
        occupied_dirty = 0
        for idx, row in opera_df.iterrows():
            hk_status = row.get('Housekeeping Status', '')
            fo_status = row.get('Front Office Status', '')
            if hk_status == 'Dirty':
                if fo_status == 'Vacant': vacant_dirty += 1
                elif fo_status == 'Occupied': occupied_dirty += 1
        
        base_hours_needed = ((vacant_dirty * self.TIME_PER_ROOM_DEPARTURE) + (occupied_dirty * self.TIME_PER_ROOM_STAYOVER)) / 60
        
        # 2. Initialize Schedule Grid
        schedule = []
        
        # Reset staff counters
        staff_df = staff_df.copy() # Avoid modifying original
        staff_df['Assigned_Hours'] = 0
        staff_df['Days_Worked'] = 0
        
        for day in self.DAYS:
            # Simulate daily fluctuation (+/- 20%)
            daily_hours = base_hours_needed * random.uniform(0.8, 1.2)
            staff_needed_count = math.ceil(daily_hours / 8.0)
            
            # Simple Greedy Assignment
            # Sort staff by least hours worked to balance load
            available_staff = staff_df[staff_df['Assigned_Hours'] < staff_df['Max_Hours']].sort_values('Assigned_Hours')
            
            assigned_today = []
            
            for index, staff in available_staff.iterrows():
                if len(assigned_today) >= staff_needed_count:
                    break
                
                # Check 6-day constraint (needs 1 day off)
                if staff['Days_Worked'] >= 6:
                    continue
                
                # Assign 8 hour shift
                assigned_today.append(staff['ID'])
                
                # Update counters in DF
                staff_df.at[index, 'Assigned_Hours'] += 8
                staff_df.at[index, 'Days_Worked'] += 1
                
            # Record assignments
            for _, staff in staff_df.iterrows():
                shift = "OFF"
                if staff['ID'] in assigned_today:
                    shift = "08:00 - 16:00"
                
                schedule.append({
                    "Employee": staff['Name'],
                    "Day": day,
                    "Shift": shift
                })
        
        # Create Pivot
        sched_df = pd.DataFrame(schedule)
        pivot_df = sched_df.pivot(index='Employee', columns='Day', values='Shift')
        
        # Summary stats
        stat_df = staff_df[['Name', 'Assigned_Hours', 'Days_Worked']]
        
        return {
            "schedule": pivot_df.reset_index().to_dict(orient='records'),
            "stats": stat_df.to_dict(orient='records'),
            "base_hours_needed": base_hours_needed
        }
