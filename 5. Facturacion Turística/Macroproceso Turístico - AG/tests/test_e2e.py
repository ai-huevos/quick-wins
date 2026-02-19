import unittest
import pandas as pd
import os
import shutil
import sys
import tempfile

# Add src to path for imports
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src_path = os.path.join(project_root, 'src')
if src_path not in sys.path:
    sys.path.insert(0, src_path)

# Import from the actual codebase
from comversa_automation.services.file_service import FileService
from comversa_automation.services.data_processor import DataProcessor

class TestFileDetection(unittest.TestCase):
    def setUp(self):
        self.test_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        shutil.rmtree(self.test_dir)

    def test_content_based_detection(self):
        """
        Verifies that files are loaded based on CONTENT (columns), 
        not filenames.
        """
        print("\n--- Testing Content-Based File Detection ---")
        
        # 1. Create a "P112" file but name it "wrong_name.csv"
        # Sig: ADULTS, CHILDREN, ARRIVAL
        p112_content = "ADULTS,CHILDREN,ARRIVAL,Room,GuestName\n1,0,01/01/26,101,TestGuest"
        with open(os.path.join(self.test_dir, "my_random_list.csv"), "w") as f:
            f.write(p112_content)

        # 2. Create a "Billing" file but name it "Reporte D110.csv" (The common error)
        # Sig: FISCAL_BILL_NO
        billing_content = "FiscalBillNo,FtDebit,Room\n12345,100,101"
        with open(os.path.join(self.test_dir, "Reporte D110.csv"), "w") as f:
            f.write(billing_content)

        # 3. Create a real Identity file
        # Sig: NATIONALITY
        identity_content = "Nationality,IdentificationNumber,Room\nUSA,123,101"
        with open(os.path.join(self.test_dir, "passport_data.csv"), "w") as f:
            f.write(identity_content)

        # Run loading using FileService
        # Updated to unpack 5 values: df_p112, df_identity, df_billing, df_siat, template_path
        df_p112, df_identity, df_billing, _, _ = FileService.detect_and_load_files(search_dir=self.test_dir)

        # Assertions
        self.assertIsNotNone(df_p112, "Failed to detect P112 in 'my_random_list.csv'")
        self.assertIsNotNone(df_billing, "Failed to detect Billing in 'Reporte D110.csv'")
        self.assertIsNotNone(df_identity, "Failed to detect Identity in 'passport_data.csv'")
        self.assertFalse(df_identity.empty, "Identity dataframe should not be empty")
        
        # Double check data
        self.assertEqual(len(df_p112), 1)
        self.assertEqual(len(df_billing), 1)
        print("Success: Files identified correctly by signatures.")

class TestAutomationLogic(unittest.TestCase):
    
    def setUp(self):
        # Create dummy dataframes for testing
        pass

    def test_room_reuse_conflict(self):
        """
        CRITICAL TEST: Verifies what happens when Room 101 is used by 
        Guest A (Days 1-5) and Guest B (Days 6-10).
        """
        print("\n--- Testing Room Reuse Conflict ---")
        
        # P112: In-House Guests (Two different people in Room 101)
        data_p112 = {
            'Room': ['101', '101'],
            'GuestName': ['Smith, John', 'Doe, Jane'],
            'Arrival': ['01/01/26', '06/01/26'],
            'Departure': ['05/01/26', '10/01/26'],
            'ResvStatus': ['CHECKED OUT', 'CHECKED OUT'],
            'Adults': [1, 1], 'Children': [0, 0]
        }
        df_p112 = pd.DataFrame(data_p112)

        # D110: Passports (Only John Smith provided passport in this batch)
        # Note: If D110 doesn't have dates, we don't know WHICH 'Room 101' this is.
        data_d110 = {
            'Room': ['101'], 
            'FirstName': ['John'], 
            'LastName': ['Smith'],
            'IdentificationNumber': ['PASS123'],
            'IdentificationType': ['P'],
            'Nationality': ['USA'],
            'DateOfBirth': ['1980-01-01']
        }
        df_d110 = pd.DataFrame(data_d110)

        # AD154: Billing (Bills for both)
        # Updated TransactionDescription to use a VALID one from DataProcessor whitelist
        data_ad154 = {
            'Room': ['101', '101'], 
            'BillNo': ['B1', 'B2'],
            'FiscalBillNo': ['F1', 'F2'],
            'FtDebit': [100, 200], 'FtCredit': [0, 0],
            'TransactionDescription': ['Room Charge(Manual)', 'Room Charge(Manual)'],
            'TrxDate': ['02/01/26', '07/01/26'] # Added TrxDate as it's now critical for merging
        }
        df_ad154 = pd.DataFrame(data_ad154)

        # Execute Logic using DataProcessor
        df_p112_c, df_d110_c, df_ad154_c = DataProcessor.prepare_dataframes(df_p112, df_d110, df_ad154)
        result = DataProcessor.merge_datasets(df_p112_c, df_d110_c, df_ad154_c)

        print("Merger Result:")
        print(result[['Room', 'GuestName', 'IdentificationNumber', 'FiscalBillNo']].to_string())

        # Assertion:
        # We expect Jane Doe NOT to have John Smith's passport.
        # The fuzzy matching should prevent invalid assignment.
        
        jane_record = result[result['GuestName'] == 'Doe, Jane']
        
        # This assertion verifies if the FLAW exists. 
        # If Jane has PASS123, the logic is FLAWED.
        # We want to expose this, so we assert that she DOES NOT have it, and expect failure.
        
        if not jane_record.empty:
            assigned_passport = jane_record.iloc[0]['IdentificationNumber']
            # CORRECTION: We now EXPECT that Jane does NOT have the passport.
            if pd.isna(assigned_passport) or assigned_passport != 'PASS123':
                 print(f"SUCCESS: Guest 'Doe, Jane' was correctly protected from invalid passport assignment.")
            else:
                 print(f"FAILURE: Guest 'Doe, Jane' WAS INCORRECTLY assigned Passport '{assigned_passport}'.")
                 self.fail("Logic Flaw Persists: Fuzzy matching failed to prevent invalid merge.")
        else:
            print("Warning: Jane record not found in result.")
            self.fail("Jane record not found in result")

if __name__ == '__main__':
    unittest.main()
