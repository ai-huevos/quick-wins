
import pandas as pd
from src.comversa_automation.services.data_processor import DataProcessor
from src.comversa_automation.services.file_service import FileService
from src.comversa_automation.config.settings import INPUT_DIR
import os

def debug():
    print("--- Debugging Matching Logic - Room Timeline Check ---")
    
    p112_path = os.path.join(INPUT_DIR, "P112.csv")
    ad154_path = os.path.join(INPUT_DIR, "AD154.xlsx")
    
    df_p112 = pd.read_csv(p112_path, encoding='latin1')
    df_identity = pd.read_excel(ad154_path)
    
    # Prep
    df_p112 = DataProcessor.normalize_columns(df_p112)
    df_identity = DataProcessor.normalize_columns(df_identity)
    
    df_p112 = DataProcessor.clean_room_column(df_p112)
    df_identity = DataProcessor.clean_room_column(df_identity)
    
    df_p112 = DataProcessor.clean_guest_name(df_p112)
    # Manually construction GuestName for ID
    if 'GuestName' not in df_identity.columns:
         df_identity['GuestName'] = df_identity['LastName'].fillna('') + ", " + df_identity['FirstName'].fillna('')
    df_identity = DataProcessor.clean_guest_name(df_identity)

    df_p112 = DataProcessor.parse_dates(df_p112, ['Arrival', 'Departure'])
    df_identity = DataProcessor.parse_dates(df_identity, ['Arrival', 'Departure'])

    # Find a room with multiple entries in both
    counts_p = df_p112['Room'].value_counts()
    counts_i = df_identity['Room'].value_counts()
    
    common_rooms = list(set(counts_p[counts_p > 5].index).intersection(set(counts_i[counts_i > 5].index)))
    
    if not common_rooms:
        print("No rooms with >5 entries in both. checking any intersection.")
        common_rooms = list(set(df_p112['Room'].unique()).intersection(set(df_identity['Room'].unique())))
    
    target_room = common_rooms[0] if common_rooms else None
    
    if not target_room:
        print("CRITICAL: No common rooms found.")
        return

    print(f"Inspecting Room: {target_room}")
    
    print("\n--- P112 Timeline ---")
    p_rows = df_p112[df_p112['Room'] == target_room].sort_values('Arrival')
    print(p_rows[['GuestName', 'Arrival', 'Departure']].to_string())
    
    print("\n--- Identity Timeline ---")
    i_rows = df_identity[df_identity['Room'] == target_room].sort_values('Arrival')
    print(i_rows[['GuestName', 'Arrival', 'Departure']].to_string())
    
    print("\n--- Checking Overlaps ---")
    # Manual cartesian check
    for idx_p, row_p in p_rows.iterrows():
        matched = False
        for idx_i, row_i in i_rows.iterrows():
            # (StartA <= EndB) and (EndA >= StartB)
            overlap = (row_p['Arrival'] <= row_i['Departure']) and (row_p['Departure'] >= row_i['Arrival'])
            if overlap:
                print(f"[MATCH] P: {row_p['GuestName']} ({row_p['Arrival'].date()}-{row_p['Departure'].date()}) <--> I: {row_i['GuestName']} ({row_i['Arrival'].date()}-{row_i['Departure'].date()})")
                matched = True
        if not matched:
            print(f"[FAIL ] P: {row_p['GuestName']} ({row_p['Arrival'].date()}-{row_p['Departure'].date()}) has NO overlapping ID record.")

if __name__ == "__main__":
    debug()
