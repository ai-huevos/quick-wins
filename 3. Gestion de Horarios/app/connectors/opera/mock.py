import pandas as pd
import random
from datetime import datetime, timedelta

class MockOperaGenerator:
    """
    Generates mock Opera export data for testing.
    """
    
    @staticmethod
    def generate(num_rooms: int = 100) -> pd.DataFrame:
        room_types = ['Standard', 'Suite', 'Deluxe']
        hk_statuses = ['Clean', 'Dirty', 'Inspected']
        fo_statuses = ['Occupied', 'Vacant']
        
        data = []
        today = datetime.now().date()
        
        for i in range(1, num_rooms + 1):
            room_no = f"{100 + i}"
            r_type = random.choice(room_types)
            fo_status = random.choice(fo_statuses)
            
            if fo_status == 'Occupied':
                hk_status = random.choice(['Clean', 'Dirty'])
                arrival = today - timedelta(days=random.randint(0, 5))
                departure = today + timedelta(days=random.randint(1, 5))
            else:
                hk_status = random.choice(['Dirty', 'Inspected', 'Clean'])
                arrival = None
                departure = None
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
            
        return pd.DataFrame(data)
