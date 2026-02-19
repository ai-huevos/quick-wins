
import pandas as pd
from src.comversa_automation.services.data_processor import DataProcessor
from src.comversa_automation.config.settings import INPUT_DIR, FUZZ_THRESHOLD
import os
from thefuzz import fuzz

def debug():
    print("--- Analyzing Unmatched Records ---")
    p112_path = os.path.join(INPUT_DIR, "P112.csv")
    ad154_path = os.path.join(INPUT_DIR, "AD154.xlsx")
    
    try: df_p112 = pd.read_csv(p112_path, encoding='latin1')
    except: df_p112 = pd.read_csv(p112_path)
    df_identity = pd.read_excel(ad154_path)

    df_p112 = DataProcessor.normalize_columns(df_p112)
    df_identity = DataProcessor.normalize_columns(df_identity)
    df_p112 = DataProcessor.clean_room_column(df_p112)
    df_identity = DataProcessor.clean_room_column(df_identity)
    
    if 'GuestName' not in df_identity.columns:
        df_identity['GuestName'] = df_identity['LastName'].fillna('') + ", " + df_identity['FirstName'].fillna('')
    df_p112 = DataProcessor.clean_guest_name(df_p112)
    df_identity = DataProcessor.clean_guest_name(df_identity)

    df_p112 = DataProcessor.parse_dates(df_p112, ['Arrival', 'Departure'])
    df_identity = DataProcessor.parse_dates(df_identity, ['Arrival', 'Departure'])
    
    # Run the Merge Logic exactly as implemented
    # Copying explicitly the logic from data_processor.py roughly
    
    df_p112 = df_p112.reset_index(drop=True)
    merged_temp = pd.merge(df_p112.reset_index(), df_identity, on='Room', how='left', suffixes=('', '_id'))
    
    def calculate_match_score(row):
        if pd.isna(row.get('GuestName_id')): return 0
        score = 0
        start_p = row.get('Arrival')
        end_p = row.get('Departure')
        start_i = row.get('Arrival_id')
        end_i = row.get('Departure_id')
        
        far_future = pd.Timestamp.max
        eff_end_p = end_p if pd.notna(end_p) else far_future
        eff_end_i = end_i if pd.notna(end_i) else far_future
        
        if pd.notna(start_p) and pd.notna(start_i):
            if (start_p <= eff_end_i) and (eff_end_p >= start_i):
                score += 50
        
        name_p112 = str(row.get('GuestName', '')).lower()
        name_id = str(row.get('GuestName_id', '')).lower()
        if name_p112 and name_id:
            if name_p112 == name_id: score += 100
            else:
                fuzz_score = fuzz.token_set_ratio(name_p112, name_id)
                if fuzz_score > FUZZ_THRESHOLD: score += fuzz_score
        return score

    print("Scoring...")
    merged_temp['match_score'] = merged_temp.apply(calculate_match_score, axis=1)
    
    valid_matches = merged_temp[merged_temp['match_score'] >= 50].copy()
    valid_matches = valid_matches.sort_values(by=['index', 'match_score'], ascending=[True, False])
    valid_matches = valid_matches.drop_duplicates(subset=['index'])
    
    matched_indices = valid_matches['index'].unique()
    unmatched_mask = ~df_p112.index.isin(matched_indices)
    unmatched_rows = df_p112[unmatched_mask].copy()
    
    print(f"Total P112: {len(df_p112)}")
    print(f"Matched: {len(valid_matches)}")
    print(f"Unmatched: {len(unmatched_rows)}")
    
    print("\n--- Unmatched Analysis ---")
    if len(unmatched_rows) > 0:
        # Date Distribution
        print("Unmatched Arrival Month Distribution:")
        print(unmatched_rows['Arrival'].dt.to_period('M').value_counts().sort_index())
        
        print("\nLast 5 Unmatched Rows:")
        print(unmatched_rows[['Room', 'GuestName', 'Arrival', 'Departure']].tail().to_string())
        
        # Check if they exist in Identity at all (under different room?)
        sample_unmatched = unmatched_rows.head(10)
        found_anywhere = 0
        for _, row in sample_unmatched.iterrows():
            name = row['GuestName']
            # direct check
            if name in df_identity['GuestName'].values:
                found_anywhere += 1
                
        print(f"\nOf 10 sample unmatched names, {found_anywhere} exist somewhere in Identity table.")
        
if __name__ == '__main__':
    debug()
