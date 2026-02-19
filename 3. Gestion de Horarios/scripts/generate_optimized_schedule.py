import pandas as pd
import sys
import os
import math
import random
from datetime import datetime, timedelta

# Re-use productivity logic
TIME_PER_ROOM_DEPARTURE = 45 
TIME_PER_ROOM_STAYOVER = 25 

def generate_schedule(opera_file, staff_file):
    print(f"--- Generating Optimized Schedule ---")
    print(f"Inputs: {os.path.basename(opera_file)}, {os.path.basename(staff_file)}")
    
    try:
        # Load Inputs
        opera_df = pd.read_excel(opera_file)
        staff_df = pd.read_excel(staff_file)
        
        # 1. Calculate Daily Load (assuming the Opera report is for TODAY)
        # In a real scenario, we'd need a forecast for the whole week.
        # For this prototype, we will simulate a 7-day week by applying "random noise" 
        # to the standard load calculated from the single day report.
        
        vacant_dirty = 0
        occupied_dirty = 0
        for idx, row in opera_df.iterrows():
            hk_status = row['Housekeeping Status']
            fo_status = row['Front Office Status']
            if hk_status == 'Dirty':
                if fo_status == 'Vacant': vacant_dirty += 1
                elif fo_status == 'Occupied': occupied_dirty += 1
        
        base_hours_needed = ((vacant_dirty * TIME_PER_ROOM_DEPARTURE) + (occupied_dirty * TIME_PER_ROOM_STAYOVER)) / 60
        print(f"Base Daily Load: {base_hours_needed:.1f} hours")
        
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        
        # 2. Initialize Schedule Grid
        schedule = []
        
        # Reset staff counters
        staff_df['Assigned_Hours'] = 0
        staff_df['Days_Worked'] = 0
        
        for day in days:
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
                # If worked 6 days already, skip? 
                # (Simpler: if remaining days in week < required days off... but let's stick to simple logic first)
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
        
        # Create Pivot for better view
        sched_df = pd.DataFrame(schedule)
        pivot_df = sched_df.pivot(index='Employee', columns='Day', values='Shift')
        
        # Add summary stats
        stat_df = staff_df[['Name', 'Assigned_Hours', 'Days_Worked']]
        
        print("\n--- Optimized Schedule (Preview) ---")
        print(pivot_df.head().to_string())
        
        # Save
        output_dir = "output"
        os.makedirs(output_dir, exist_ok=True)
        output_file = os.path.join(output_dir, "optimized_weekly_schedule.xlsx")
        with pd.ExcelWriter(output_file) as writer:
            pivot_df.to_excel(writer, sheet_name="Schedule")
            stat_df.to_excel(writer, sheet_name="Stats")
            
        print(f"\nSaved schedule to: {output_file}")
            
    except Exception as e:
        print(f"Error generating schedule: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python generate_optimized_schedule.py <opera_file> <staff_file>")
        sys.exit(1)
    
    generate_schedule(sys.argv[1], sys.argv[2])
