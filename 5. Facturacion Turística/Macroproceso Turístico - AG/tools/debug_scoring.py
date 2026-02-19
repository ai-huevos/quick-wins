
import pandas as pd
from src.comversa_automation.services.data_processor import DataProcessor
from src.comversa_automation.config.settings import INPUT_DIR, FUZZ_THRESHOLD
import os
from thefuzz import fuzz

def debug():
    # Load Real Data
    p112_path = os.path.join(INPUT_DIR, "P112.csv")
    ad154_path = os.path.join(INPUT_DIR, "AD154.xlsx")
    
    try: df_p112 = pd.read_csv(p112_path, encoding='latin1')
    except: df_p112 = pd.read_csv(p112_path)
    df_identity = pd.read_excel(ad154_path)

    # Manual Prep (Mirroring main.py)
    df_p112 = DataProcessor.normalize_columns(df_p112)
    df_identity = DataProcessor.normalize_columns(df_identity)
    
    df_p112 = DataProcessor.clean_room_column(df_p112)
    df_identity = DataProcessor.clean_room_column(df_identity)
    
    df_p112 = DataProcessor.clean_guest_name(df_p112)
    # Mirroring merge_datasets enrichment
    if 'GuestName' not in df_identity.columns:
        df_identity['GuestName'] = df_identity['LastName'].fillna('') + ", " + df_identity['FirstName'].fillna('')
    df_identity = DataProcessor.clean_guest_name(df_identity)

    df_p112 = DataProcessor.parse_dates(df_p112, ['Arrival', 'Departure'])
    df_identity = DataProcessor.parse_dates(df_identity, ['Arrival', 'Departure'])

    # Pick a room that failed
    target_room = '129' # From previous logs
    
    print(f"--- Debugging Room {target_room} ---")
    p_rows = df_p112[df_p112['Room'] == target_room].copy()
    i_rows = df_identity[df_identity['Room'] == target_room].copy()
    
    print(f"P112 Rows: {len(p_rows)}")
    print(f"Identity Rows: {len(i_rows)}")
    
    if len(p_rows) == 0 or len(i_rows) == 0:
        print("Empty rows for target room. Picking another...")
        counts = df_p112['Room'].value_counts()
        target_room = counts.index[0]
        p_rows = df_p112[df_p112['Room'] == target_room].copy()
        i_rows = df_identity[df_identity['Room'] == target_room].copy()
        print(f"New Target: {target_room} (P={len(p_rows)}, I={len(i_rows)})")

    # Simulate Merge
    merged = pd.merge(p_rows.reset_index(), i_rows, on='Room', how='left', suffixes=('', '_id'))
    print(f"Cartesian Product Size: {len(merged)}")
    
    # Run Scoring
    def calculate_match_score(row):
        score = 0
        log = []
        
        # Date
        start_p = row.get('Arrival')
        end_p = row.get('Departure')
        start_i = row.get('Arrival_id')
        end_i = row.get('Departure_id')
        
        far_future = pd.Timestamp.max
        eff_end_p = end_p if pd.notna(end_p) else far_future
        eff_end_i = end_i if pd.notna(end_i) else far_future
        
        date_match = False
        if pd.notna(start_p) and pd.notna(start_i):
            if (start_p <= eff_end_i) and (eff_end_p >= start_i):
                date_match = True
                score += 50
                log.append(f"Date Match (P:{start_p.date()}-{str(end_p)[:10]} I:{start_i.date()}-{str(end_i)[:10]})")
            else:
                log.append(f"Date FAIL (P:{start_p.date()}-{str(end_p)[:10]} I:{start_i.date()}-{str(end_i)[:10]})")
        else:
            log.append("Date Missing")

        # Name
        name_p112 = str(row.get('GuestName', '')).lower()
        name_id = str(row.get('GuestName_id', '')).lower()
        
        if name_p112 and name_id:
            if name_p112 == name_id:
                score += 100
                log.append("Name Exact")
            else:
                fuzz_score = fuzz.token_set_ratio(name_p112, name_id)
                log.append(f"Fuzz: {fuzz_score}")
                if fuzz_score > FUZZ_THRESHOLD:
                    score += fuzz_score
        
        return score, "; ".join(log)

    print("\n--- Scoring Results ---")
    for idx, row in merged.head(20).iterrows():
        score, log = calculate_match_score(row)
        print(f"Row {idx} Score: {score} | {log} | P: {row.get('GuestName')} vs I: {row.get('GuestName_id')}")

if __name__ == '__main__':
    debug()
