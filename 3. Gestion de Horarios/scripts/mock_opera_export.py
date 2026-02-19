import pandas as pd
import random
from datetime import datetime, timedelta
import os

def generate_mock_opera_data(output_file="mock_opera_daily_report.xlsx", num_rooms=100):
    print(f"--- Generating Mock Opera Data: {output_file} ---")
    
    room_types = ['Standard', 'Suite', 'Deluxe']
    hk_statuses = ['Clean', 'Dirty', 'Inspected']
    fo_statuses = ['Occupied', 'Vacant']
    
    data = []
    
    today = datetime.now().date()
    
    for i in range(1, num_rooms + 1):
        room_no = f"{100 + i}"
        r_type = random.choice(room_types)
        
        # Logic to make data realistic
        fo_status = random.choice(fo_statuses)
        
        # If Occupied, likely Dirty or Clean ( Service needed)
        # If Vacant, could be Dirty (Departure) or Inspected (Ready)
        
        if fo_status == 'Occupied':
            hk_status = random.choice(['Clean', 'Dirty']) # Clean means already serviced today? Or just not dirty yet? 
            # Let's say Dirty means needs service.
            arrival = today - timedelta(days=random.randint(0, 5))
            departure = today + timedelta(days=random.randint(1, 5))
        else:
            hk_status = random.choice(['Dirty', 'Inspected', 'Clean'])
            arrival = None
            departure = None # Or past departure
            
            # If Vacant Dirty, it was a departure today
            if hk_status == 'Dirty':
                departure = today
            
        data.append({
            "Room": room_no,
            "Room Type": r_type,
            "Housekeeping Status": hk_status,
            "Front Office Status": fo_status,
            "Arrival": arrival,
            "Departure": departure
        })
        
    df = pd.DataFrame(data)
    
    # Save
    df.to_excel(output_file, index=False)
    print(f"Generated {num_rooms} rooms in {output_file}")
    
    # Show sample
    print("\nSample Data:")
    print(df.head().to_string())

if __name__ == "__main__":
    import sys
    filename = "mock_opera_daily_report.xlsx"
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    generate_mock_opera_data(filename)
