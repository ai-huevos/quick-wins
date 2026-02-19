import os
import glob
import shutil
import pandas as pd
from datetime import datetime
from typing import List, Tuple, Optional, Any

from ..config.settings import INPUT_DIR, ARCHIVE_DIR, SIG_P112, SIG_IDENTITY, SIG_BILLING
from ..core.logger import logger
from ..core.exceptions import DataProcessingError
from .xml_parser import XmlParser

class FileService:
    @staticmethod
    def read_file(filepath: str) -> Optional[pd.DataFrame]:
        """Reads CSV, Excel, or XML file into a DataFrame."""
        ext = os.path.splitext(filepath)[1].lower()
        filename = os.path.basename(filepath)
        
        try:
            if ext == '.xml':
                # XML Parsing based on filename pattern
                if 'folio_details' in filename.lower():
                    return XmlParser.parse_folio_details(filepath)
                elif 'departure_all' in filename.lower():
                    return XmlParser.parse_departure_all(filepath)
                else:
                    logger.warning(f"Unknown XML file type: {filename}")
                    return None
                    
            elif ext in ['.xlsx', '.xls']:
                # Read Excel
                return pd.read_excel(filepath) 
                
            elif ext == '.csv':
                try:
                    # Try utf-8-sig first to handle BOM
                    return pd.read_csv(filepath, encoding='utf-8-sig', sep=None, engine='python', on_bad_lines='skip')
                except (UnicodeDecodeError, pd.errors.ParserError):
                    column_check = pd.read_csv(filepath, encoding='latin1', sep=None, engine='python', on_bad_lines='skip', nrows=1)
                    return pd.read_csv(filepath, encoding='latin1', sep=None, engine='python', on_bad_lines='skip')
            else:
                logger.warning(f"Unsupported file type: {ext} for {filepath}")
                return None
        except Exception as e:
            logger.error(f"Error reading {filepath}: {e}")
            return None

    @staticmethod
    def detect_and_load_files(search_dir: str = str(INPUT_DIR)) -> Tuple[Optional[pd.DataFrame], pd.DataFrame, Optional[pd.DataFrame], Optional[str]]:
        """
        Scans directory and identifies files based on name/content.
        Returns: (df_p112, df_identity, df_billing, template_path)
        """
        logger.info(f"Scanning input files in {search_dir}...")
        
        all_files = glob.glob(os.path.join(search_dir, "*"))
        
        # Explicit Ignore List (including the junk P112.xlsx)
        IGNORED_PATTERNS = ['enero(2)', 'lv enero', 'lvdic', '110ener'] 
        IGNORED_FILES = ['p112.xlsx'] # Add P112.xlsx here as it appears to be junk

        valid_files = []
        for f in all_files:
            if not os.path.isfile(f): continue
            basename_lower = os.path.basename(f).lower()
            
            if basename_lower.startswith('~$'): continue
            
            # Check specific ignored files
            if basename_lower in IGNORED_FILES:
                 logger.info(f"Ignoring known junk file: {os.path.basename(f)}")
                 continue

            is_ignored = False
            for ign in IGNORED_PATTERNS:
                if ign in basename_lower:
                    is_ignored = True
                    break
            if is_ignored:
                logger.info(f"Ignoring file: {os.path.basename(f)}")
                continue
                
            if basename_lower.endswith(('.csv', '.xlsx', '.xls', '.xml')):
                valid_files.append(f)
        
        logger.info(f"Found {len(valid_files)} potential input files")
        
        df_p112 = None
        df_billing = None # D110
        df_identity_list = []
        df_siat = None # LibroVentas
        template_path = None
        
        # 1. Targeted Search for Priority Files
        for f in valid_files:
            filename = os.path.basename(f)
            
            # Excel D110 (Prioritize Excel for Billing) -> MOVED TO FALLBACK
            # if filename.lower() == 'd110.xls' or filename.lower() == 'd110.xlsx':
            #      logger.info(f"  -> Detected {filename} as D110 (Billing Source) [EXCEL]")
            #      df_billing = FileService.read_file(f)

            # CSV P112 (Prioritize CSV because XLSX is often junk/corrupted)
            if filename == 'P112.csv':
                logger.info(f"  -> Detected {filename} as P112 (Base Report) [CSV]")
                df_p112 = FileService.read_file(f)
                
            # CSV D110 (Prioritize CSV because XLS might be P112 copy)
            if filename == 'D110.csv':
                logger.info(f"  -> Detected {filename} as D110 (Billing Source) [CSV]")
                df_billing = FileService.read_file(f)
                
                # Check if repair is needed (if headers are missing or wrong)
                # If BillNo/FiscalBillNo/TrxDate are in columns (normalized?), it's good.
                # read_file returns raw columns.
                # Standard D110 has specific columns. e.g. BillNo.
                # If parsed with headers, we expect 'BillNo' or similar.
                # If raw columns satisfy SIG_BILLING or Contain 'BillNo', we trust it.
                cols = set(str(c).upper() for c in df_billing.columns)
                if 'BILLNO' not in cols and 'FISCAL_BILL_NO' not in cols:
                     logger.info("D110 columns look suspicious, attempting repair...")
                     df_billing = FileService._repair_d110(df_billing)
                else:
                     logger.info("D110 headers detected correctly.")

            # CSV AD154 (Identity Source)
            if filename == 'AD154.csv':
                 logger.info(f"  -> Detected {filename} as AD154 (Identity Source) [CSV]")
                 raw_ad154 = FileService.read_file(f)
                 df_identity_list.append(FileService._repair_ad154(raw_ad154))
                 
            # Excel Fallbacks (Only if not found yet)
            # ... kept as fallback in loop below or specific check
            if filename.lower() in ['d110.xls', 'd110.xlsx'] and df_billing is None:
                 logger.info(f"  -> Detected {filename} as D110 (Billing Source) [EXCEL] - Warning: Check content!")
                 df_billing = FileService.read_file(f)
                 
        # 2. General Loop (Filling gaps)
    @staticmethod
    def detect_and_load_files(search_dir: str = str(INPUT_DIR)) -> Tuple[Optional[pd.DataFrame], pd.DataFrame, Optional[pd.DataFrame], Optional[pd.DataFrame], Optional[str]]:
        """
        Scans directory and identifies files based on name/content.
        Returns: (df_p112, df_identity, df_billing, df_siat, template_path)
        """
        logger.info(f"Scanning input files in {search_dir}...")
        
        all_files = glob.glob(os.path.join(search_dir, "*"))
        
        # Explicit Ignore List
        IGNORED_PATTERNS = ['enero(2)', 'lv enero', 'lvdic', '110ener'] 
        IGNORED_FILES = ['p112.xlsx']

        valid_files = []
        for f in all_files:
            if not os.path.isfile(f): continue
            basename_lower = os.path.basename(f).lower()
            
            if basename_lower.startswith('~$'): continue
            
            # Check specific ignored files
            if basename_lower in IGNORED_FILES:
                 logger.info(f"Ignoring known junk file: {os.path.basename(f)}")
                 continue

            is_ignored = False
            for ign in IGNORED_PATTERNS:
                if ign in basename_lower:
                    is_ignored = True
                    break
            if is_ignored:
                logger.info(f"Ignoring file: {os.path.basename(f)}")
                continue
            
            if basename_lower.endswith(('.csv', '.xlsx', '.xls', '.xml')):
                valid_files.append(f)
        
        logger.info(f"Found {len(valid_files)} potential input files")
        
        df_p112 = None
        df_billing = None # D110
        df_identity_list = []
        df_siat = None # LibroVentas
        template_path = None
        
        # 1. Targeted Search for Priority Files
        for f in valid_files:
            filename = os.path.basename(f)
            file_lower = filename.lower()
            
            # Excel D110 (Prioritize Excel for Billing) -> MOVED TO FALLBACK
            # if filename.lower() == 'd110.xls' or filename.lower() == 'd110.xlsx':
            #      logger.info(f"  -> Detected {filename} as D110 (Billing Source) [EXCEL]")
            #      df_billing = FileService.read_file(f)

            # XML P112
            if 'departure_all' in file_lower and f.endswith('.xml'):
                logger.info(f"  -> Detected {filename} as P112 (Base Report) [XML]")
                if df_p112 is None: df_p112 = FileService.read_file(f)
                continue

            # XML D110
            if 'folio_details' in file_lower and f.endswith('.xml'):
                 logger.info(f"  -> Detected {filename} as D110 (Billing Source) [XML]")
                 if df_billing is None: df_billing = FileService.read_file(f)
                 continue

            # AD154 (Identity)
            if 'ad154' in file_lower and f.endswith('.csv'):
                 logger.info(f"  -> Detected {filename} as AD154 (Identity Source) [CSV]")
                 raw_ad154 = FileService.read_file(f)
                 df_identity_list.append(raw_ad154) # Standard CSV read should be fine, repair if needed downstream
                 continue

            # Sales Book (Libro de Ventas)
            if 'libro' in file_lower and 'ventas' in file_lower and f.endswith('.xlsx'):
                 logger.info(f"  -> Detected {filename} as SIAT Report (LibroVentas)")
                 df_siat = pd.read_excel(f, header=3) 
                 continue

            # Output Template
            if 'plantilla' in file_lower and f.endswith('.xlsx'):
                 logger.info(f"  -> Detected {filename} as Output Template")
                 template_path = f
                 continue

            # CSV P112 (Legacy)
            if filename == 'P112.csv':
                logger.info(f"  -> Detected {filename} as P112 (Base Report) [CSV]")
                df_p112 = FileService.read_file(f)
                continue
                
            # CSV D110 (Legacy)
            if filename == 'D110.csv':
                logger.info(f"  -> Detected {filename} as D110 (Billing Source) [CSV]")
                df_billing = FileService.read_file(f)
                cols = set(str(c).upper() for c in df_billing.columns)
                if 'BILLNO' not in cols and 'FISCAL_BILL_NO' not in cols:
                     logger.info("D110 columns look suspicious, attempting repair...")
                     df_billing = FileService._repair_d110(df_billing)
                continue

        # 2. General Loop (Filling gaps)
        for f in valid_files:
            filename = os.path.basename(f)
            file_lower = filename.lower()
            
            # Skip if we already found the priority files or handled explicitly
            if ('ad154' in file_lower or 'departure_all' in file_lower or 
                'folio_details' in file_lower or 'plantilla' in file_lower or 
                ('libro' in file_lower and 'ventas' in file_lower)): continue
            
            if filename in ['P112.csv', 'D110.csv']: continue

            logger.debug(f"Inspecting unidentified file: {filename}...")
            
            # Contents Check
            data = FileService.read_file(f)
            if isinstance(data, pd.DataFrame) and not data.empty:
                 cols_upper = set([str(c).strip().upper() for c in data.columns])
                 cols_str_upper = ' '.join(cols_upper)
                 
                 if SIG_P112.intersection(cols_upper) and df_p112 is None:
                     logger.info(f"  -> Detected {filename} as P112 (Base Report) [Signature]")
                     df_p112 = data
                     continue

                 if SIG_BILLING.intersection(cols_upper) and df_billing is None:
                     logger.info(f"  -> Detected {filename} as Billing Source [Signature]")
                     df_billing = data
                     continue

                 if (SIG_IDENTITY.intersection(cols_upper) or 
                    ('FIRST_NAME' in cols_upper and 'LAST_NAME' in cols_upper) or
                    ('NOMBRE' in cols_str_upper and 'PASAPORTE' in cols_str_upper)):
                     logger.info(f"  -> Detected {filename} as Identity/Passport Source")
                     df_identity_list.append(data)

        if df_identity_list:
            df_identity = pd.concat(df_identity_list, ignore_index=True)
            df_identity.drop_duplicates(inplace=True)
            logger.info(f"Loaded Identity Data (Combined): {len(df_identity)} rows")
        else:
            df_identity = pd.DataFrame()

        if df_p112 is None:
            logger.error("Required P112 (Base) file missing.")
        
        if df_billing is None:
            logger.warning("No Billing (D110) file found.")
            df_billing = pd.DataFrame()

        if df_siat is None:
            logger.warning("No Libro de Ventas (Sales Book) found. Fiscal enrichment will not be possible.")

        return df_p112, df_identity, df_billing, df_siat, template_path

    @staticmethod
    def _repair_d110(df: pd.DataFrame) -> pd.DataFrame:
        """Assigns headers to D110 CSV which lacks them."""
        # Estimated schema based on inspection
        # 0:?, 1:TrxDate, 2:?, 3:Room, 4:GuestName, 5:Debit, 6:Credit, 7:FiscalBill, 8:?, 9:?, 10:?, 11:?, 12:Desc
        needed_cols = 13
        if len(df.columns) < needed_cols:
             logger.warning(f"D110 has fewer columns than expected ({len(df.columns)} vs {needed_cols}). Padding...")
        
        # We construct a map for key columns
        # Taking a safer approach: Rename by index
        logger.info(f"Repairing D110. Columns before: {list(df.columns)}")
        mapper = {
            1: 'TrxDate',
            3: 'Room',
            4: 'GuestName', # Not used for identity but good for debug
            7: 'FiscalBillNo',
            12: 'TransactionDescription',
            13: 'BillNo', # Sometimes BillNo is col 13? inspection needed. 
                     # Inspecting sample: 1745 (col 0) looks like BillNo?
                     # Let's map col 0 to BillNo
            0: 'BillNo' 
        }
        
        df = df.rename(columns=mapper)
        logger.info("Repaired D110 columns.")
        return df

    @staticmethod
    def _repair_ad154(df: pd.DataFrame) -> pd.DataFrame:
        """Fixes shifted headers in AD154 CSV."""
        # Found mapping:
        # IsSharedYn (3) -> Room
        # Arrival (6) -> Nationality
        # ResvStatus (10) -> IdentificationNumber (Actually index 8 in sample? let's look at sample again)
        # Sample: ...Bolivia(6),,1(8?),4013656(9?),Nancy(10?)
        # Wait, sample from tool output:
        # 0:Key, 1:Departure, 2:Resort1, 3:IsSharedYn(Room-0256), 4:?, 5:?, 6:Arrival(Bolivia-Nat), 
        # 7:?, 8:Balance(1-Adults?), 9:ResvStatus(4013656-ID?), 10:DepartureTime(Nancy-First), 11:Computed(Calani-Last)
        
        mapper = {
            'IsSharedYn': 'Room',
            'Arrival': 'Nationality',
            'ResvStatus': 'IdentificationNumber',
            'DepartureTime': 'FirstName',
            'ComputedResvStatus': 'LastName'
        }
        
        df = df.rename(columns=mapper)
        logger.info("Repaired AD154 columns (Shifted Headers).")
        return df

    @staticmethod
    def archive_processed_files():
        """Moves processed files to archive directory with timestamp."""
        logger.info("Archiving processed files...")
        timestamp = datetime.now().strftime('%Y/%m/%Y-%m-%d_Run_%H-%M-%S')
        run_archive_dir = ARCHIVE_DIR / timestamp
        run_archive_dir.mkdir(parents=True, exist_ok=True)
        files_to_move = glob.glob(str(INPUT_DIR / "*"))
        count = 0
        for f in files_to_move:
             if os.path.isfile(f) and not os.path.basename(f).startswith('~$'):
                try:
                    shutil.move(f, str(run_archive_dir))
                    count += 1
                except Exception as e:
                    logger.error(f"Error archiving {f}: {e}")
        logger.info(f"Archived {count} files to {run_archive_dir}")
