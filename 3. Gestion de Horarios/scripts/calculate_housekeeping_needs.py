import pandas as pd
import sys
import os
import math

# Productivity Metrics (Minutes per Room)
# Source: PM Briefing says "14 rooms/day" is target.
# If 8 hours (480 mins) / 14 rooms = ~34 mins/room.
# Let's parameterize this.
TIME_PER_ROOM_DEPARTURE = 45 # Deep clean for new guest
TIME_PER_ROOM_STAYOVER = 25  # Light clean for existing guest
TIME_PER_ROOM_TOUCHUP = 15   # Inspected/Vacant but needs dust? (Usually 0)

# Staffing Constraints
HOURS_PER_SHIFT = 8
MAX_HOURS_PER_WEEK = 40 # Female staff mostly

def calculate_needs(file_path):
    print(f"--- Calculating Housekeeping Needs: {os.path.basename(file_path)} ---")
    
    try:
        df = pd.read_excel(file_path)
        
        # We need to count by status
        # Vacant Dirty -> Departure Clean (Needs Deep Clean)
        # Occupied Dirty -> Stayover Clean (Needs Light Clean)
        # Occupied Clean -> No service (or Turndown? Assuming no for now)
        # Vacant Clean -> No service
        # Inspected -> Ready
        
        vacant_dirty = 0
        occupied_dirty = 0
        
        for idx, row in df.iterrows():
            hk_status = row['Housekeeping Status']
            fo_status = row['Front Office Status']
            
            if hk_status == 'Dirty':
                if fo_status == 'Vacant':
                    vacant_dirty += 1
                elif fo_status == 'Occupied':
                    occupied_dirty += 1
        
        print(f"Vacant Dirty (Departures): {vacant_dirty}")
        print(f"Occupied Dirty (Stayovers): {occupied_dirty}")
        
        # Calculate Total Minutes
        total_mins = (vacant_dirty * TIME_PER_ROOM_DEPARTURE) + (occupied_dirty * TIME_PER_ROOM_STAYOVER)
        total_hours = total_mins / 60
        
        # Calculate Staff Needed
        staff_needed = total_hours / HOURS_PER_SHIFT
        staff_needed_rounded = math.ceil(staff_needed)
        
        print("\n--- Staffing Recommendation ---")
        print(f"Total Service Hours Needed: {total_hours:.1f} hours")
        print(f"Staff Required ({HOURS_PER_SHIFT}h shifts): {staff_needed_rounded} people")
        
        # Target Rooms per person check
        total_rooms = vacant_dirty + occupied_dirty
        if staff_needed_rounded > 0:
            avg_rooms = total_rooms / staff_needed_rounded
            print(f"Average Rooms per Staff: {avg_rooms:.1f}")
            
    except Exception as e:
        print(f"Error calculating needs: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python calculate_housekeeping_needs.py <file_path>")
        sys.exit(1)
    
    calculate_needs(sys.argv[1])
