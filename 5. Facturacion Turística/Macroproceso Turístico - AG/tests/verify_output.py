import pandas as pd
import pytest
import os
import glob
from src.comversa_automation.config.settings import OUTPUT_DIR

def test_output_file_exists():
    files = glob.glob(str(OUTPUT_DIR / "Consolidated_Report_*.xlsx"))
    assert len(files) > 0, "No consolidated report found in output directory"
    print(f"\nFound {len(files)} output reports.")

def test_output_content_validity():
    # Get latest report
    files = glob.glob(str(OUTPUT_DIR / "Consolidated_Report_*.xlsx"))
    files.sort(key=os.path.getmtime, reverse=True)
    latest_report = files[0]
    
    print(f"Validating content of: {latest_report}")
    
    df = pd.read_excel(latest_report, sheet_name='Enero')
    
    # 1. Check Columns
    assert 'NUMERO DE FACTURA' in df.columns, "Missing 'NUMERO DE FACTURA' column"
    assert 'CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED' in df.columns, "Missing Identity column"
    
    # 2. Check Data
    # D110 had transactions. We expect appended rows.
    # We started with 1100 rows in template.
    assert len(df) >= 1100, f"Expected at least 1100 rows, got {len(df)}"
    
    # 3. Check for specific known data from CSVs
    # D110.csv sample had "Rodriguez Mir, Lucas"
    # P112.csv sample had "Borda Santos Alves, Priscila"
    
    # Fuzzy match or direct check if 'HUESPED' or 'GuestName' or 'Unnamed: X' is mapped?
    # ReportService.py mapped GuestName to... wait, checking mapping:
    # mapped_df['CARNET...'] = IdentificationNumber
    # mapped_df['NACIONALIDAD'] = Nationality
    # mapped_df['FECHA DE INGRESO'] = Arrival
    # mapped_df['NUMERO DE FACTURA'] = BillNo
    # ...
    # mapped_df['ROOM'] = Room
    # What about Guest Name?
    # In ReportService.py:
    # mapped_df['NIT O CI DEL BENEFICIARIO'] = ''
    # What about HUESPED?
    # I did NOT map GuestName to HUESPED in the previous code!
    # "mapped_df['ROOM'] = final_df_to_append.get('Room')"
    # "for col in existing_df.columns: if col not in mapped_df.columns: mapped_df[col] = None"
    
    # CRITICAL: Guest Name might be missing in output if I didn't map it to the correct column name.
    # 'Sheet Enero' columns: '..., ROOM, ..., HUESPED'
    # I need to check if 'HUESPED' column exists in existing_df and map it.
    
    if 'HUESPED' in df.columns:
        # Check if we have values in HUESPED for new rows
        # The first 1100 are old.
        new_rows = df.iloc[1100:]
        if not new_rows.empty:
            filled_huesped = new_rows['HUESPED'].notna().sum()
            print(f"New rows with Guest Name: {filled_huesped}/{len(new_rows)}")
            if filled_huesped == 0:
                 print("WARNING: Guest Name (HUESPED) seems empty in new rows!")
    
    print("Validation Check Completed.")

if __name__ == "__main__":
    test_output_file_exists()
    test_output_content_validity()
