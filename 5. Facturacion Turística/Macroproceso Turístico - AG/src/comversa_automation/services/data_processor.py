import pandas as pd
from thefuzz import fuzz
from datetime import datetime
from ..config.settings import FUZZ_THRESHOLD
from ..core.logger import logger

class DataProcessor:
    @staticmethod
    def normalize_columns(df: pd.DataFrame) -> pd.DataFrame:
        """Standardizes column names to TitleCase."""
        if df.empty: return df
        
        # Strip spaces
        df.columns = [str(c).strip() for c in df.columns]
        
        mapper = {
            'ROOM': 'Room', 'ROOM_NO': 'Room', 'RoomNo': 'Room', 'Nro. Hab.': 'Room', 
            'NRO. DE ROOM': 'Room', 'NRO DE ROOM': 'Room',
            'NO_OF_ROOMS': 'NoOfRooms',  # Keep separate from Room to avoid duplicates
            'GUEST_NAME': 'GuestName', 'Guest Name': 'GuestName', 'NOMBRE DEL HUESPED': 'GuestName', 
            'DISPLAY_NAME': 'GuestName', # Added for CSV support
            'FIRST_NAME': 'FirstName', 'LAST_NAME': 'LastName',
            'IDENTIFICATION_NUMBER': 'IdentificationNumber', 'IDENTIFICATIONNUMBER': 'IdentificationNumber',
            'CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED': 'IdentificationNumber',
            'PASAPORTE': 'IdentificationNumber', 'DOCUMENTO': 'IdentificationNumber',
            'NIT / CI CLIENTE': 'IdentificationNumber', 'NIT': 'IdentificationNumber',
            'NATIONALITY': 'Nationality', 'NACIONALIDAD': 'Nationality',
            'FISCAL_BILL_NO': 'FiscalBillNo', 'FISCALBILLNO': 'FiscalBillNo',
            'CUF O NRO DE AUTORIZACION': 'FiscalBillNo', 'CUF': 'FiscalBillNo', 'CODIGO DE AUTORIZACIÓN': 'FiscalBillNo',
            'FT_DEBIT': 'FtDebit', 'FT_CREDIT': 'FtCredit',
            'BILL_NO': 'BillNo', 'NUMERO DE FACTURA': 'BillNo', 'Nº DE LA FACTURA': 'BillNo',
            'TRANSACTION_DESCRIPTION': 'TransactionDescription',
            'ARRIVAL': 'Arrival', 'FECHA DE INGRESO': 'Arrival', 'ArrivalDate': 'Arrival',
            'DEPARTURE': 'Departure', 'FECHA DE SALIDA': 'Departure', 'DepartureDate': 'Departure',
            'ADULTS': 'Adults', 'CHILDREN': 'Children',
            'RESV_STATUS': 'ResvStatus',
            'TRX_DATE': 'TrxDate', 'FECHA DE LA FACTURA': 'TrxDate',
            'COMPANY_NAME': 'CompanyName', 'COMPAÑÍA': 'CompanyName',
            'GROUP_NAME': 'GroupName', 'GRUPO': 'GroupName',
            'NOMBRE O RAZON SOCIAL': 'FiscalName'
        }
        
        new_cols = {}
        seen_targets = set()
        
        for c in df.columns:
            c_upper = str(c).strip().upper()
            target_name = None
            if c_upper in mapper:
                target_name = mapper[c_upper]
            elif c in mapper:
                target_name = mapper[c]
            else:
                for key, value in mapper.items():
                    if key in c_upper or c_upper in key:
                        target_name = value
                        break
            
            if target_name and target_name not in seen_targets:
                new_cols[c] = target_name
                seen_targets.add(target_name)
            elif target_name:
                pass # Already used
                 
        df.rename(columns=new_cols, inplace=True)
        return df

    @staticmethod
    def clean_room_column(df: pd.DataFrame) -> pd.DataFrame:
        if df.empty or 'Room' not in df.columns:
            return df
        # Strict cleaning: remove spaces
        df['Room'] = df['Room'].fillna('').astype(str).str.strip()
        
        # Handle float artifacts (e.g., "364.0" -> "364")
        df['Room'] = df['Room'].apply(lambda x: x[:-2] if x.endswith('.0') else x)
        
        # Remove leading zeros (0125 -> 125)
        # Keep '0' if it's the only digit
        df['Room'] = df['Room'].apply(lambda x: x.lstrip('0') if x != '0' and x.isdigit() else x)
        
        df['Room'] = df['Room'].replace('', pd.NA)
        return df

    @staticmethod
    def clean_guest_name(df: pd.DataFrame) -> pd.DataFrame:
        """Standardizes guest names by removing noise characters and suffixes."""
        if df.empty or 'GuestName' not in df.columns:
            return df
            
        def _clean(name):
            if not isinstance(name, str): return name
            n = name.upper().strip()
            # Remove trailing asterisk common in P112
            n = n.replace('*', '')
            # Remove common suffixes
            for suffix in [' MRS', ' MR', ' MISS', ' MS']:
                if n.endswith(suffix):
                    n = n[:-len(suffix)]
            # Remove excess commas or spaces
            n = n.replace(',', ' ').strip()
            return " ".join(n.split()) # Normalize whitespace

        df['GuestName'] = df['GuestName'].apply(_clean)
        return df

    @staticmethod
    def parse_dates(df: pd.DataFrame, date_cols: list) -> pd.DataFrame:
        """Parses date columns using mixed formats."""
        for col in date_cols:
            if col in df.columns:
                # Pre-clean verbose formats like "Tue Feb 03 ... GMT+0000 ..."
                # Only apply if column is object/string type
                if df[col].dtype == 'object':
                    # Safe apply that handles non-string values gracefully
                    df[col] = df[col].astype(str).apply(lambda x: x.split(' GMT')[0] if ' GMT' in x else x)

                # Parse
                # 1. Try default parsing (ISO, common formats)
                df[col] = pd.to_datetime(df[col], errors='coerce')
                
                # Force naive datetime to avoid comparison errors
                if pd.api.types.is_datetime64_any_dtype(df[col]):
                     try:
                        df[col] = df[col].dt.tz_localize(None)
                     except AttributeError:
                        pass # Already naive or not accessible via dt??
                     except Exception as e:
                        logger.warning(f"Could not remove TZ from {col}: {e}")
        return df

    @staticmethod
    def filter_by_period(df: pd.DataFrame, date_col: str, target_month: str) -> pd.DataFrame:
        """
        Filters DataFrame where date_col is within the target_month (YYYY-MM).
        If date_col is None (e.g. for P112 range check), logic handles it separately? 
        Actually, for P112 we check overlapping range.
        For Billing, we check strict date.
        """
        if df.empty or not target_month: return df
        
        try:
            # Parse target month
            target_date = datetime.strptime(target_month, "%Y-%m")
            start_date = target_date.replace(day=1)
            # End date = Start of next month
            if start_date.month == 12:
                end_date = start_date.replace(year=start_date.year + 1, month=1, day=1)
            else:
                end_date = start_date.replace(month=start_date.month + 1, day=1)
            
            # Allow NaT? usually filtering means we want strict match.
            
            # If checking a single column (Billing TrxDate)
            if date_col in df.columns:
                 mask = (df[date_col] >= start_date) & (df[date_col] < end_date)
                 return df[mask].copy()
            
            return df
        except Exception as e:
            logger.warning(f"Date filtering failed for {target_month}: {e}")
            return df

    @staticmethod
    def filter_stays_by_period(df: pd.DataFrame, target_month: str) -> pd.DataFrame:
        """Filters stays (P112) that overlap with the target month."""
        if df.empty or not target_month: return df
        
        try:
            target_date = datetime.strptime(target_month, "%Y-%m")
            month_start = target_date.replace(day=1)
            if month_start.month == 12:
                month_end = month_start.replace(year=month_start.year + 1, month=1, day=1)
            else:
                month_end = month_start.replace(month=month_start.month + 1, day=1)
            
            # Stays Overlap: Start < MonthEnd AND End >= MonthStart
            # Treat NaT Dep as Future
            far_future = pd.Timestamp.max
            
            arr = df['Arrival']
            dep = df['Departure'].fillna(far_future)
            
            mask = (arr < month_end) & (dep >= month_start)
            
            filtered = df[mask].copy()
            logger.info(f"Filtered Stays for {target_month}: {len(df)} -> {len(filtered)}")
            return filtered
            
        except Exception as e:
            logger.error(f"Stay filtering failed: {e}")
            return df

    @staticmethod
    def prepare_dataframes(df_p112, df_identity, df_billing, df_siat=None, target_period=None):
        """
        Cleans, standardizes, and performs fiscal enrichment of reports.
        1. Normalize columns for all inputs.
        2. Clean Rooms/Names.
        3. Parse Dates.
        4. Enrich Billing with Sales Book (SIAT) if available (Fiscal Data Priority).
        5. Filter by Period.
        """
        logger.info("Cleaning and preparing dataframes...")
        
        # Normalize Headers
        df_p112 = DataProcessor.normalize_columns(df_p112)
        df_identity = DataProcessor.normalize_columns(df_identity)
        df_billing = DataProcessor.normalize_columns(df_billing)
        
        # Clean Keys (Room)
        df_p112 = DataProcessor.clean_room_column(df_p112)
        df_identity = DataProcessor.clean_room_column(df_identity)
        df_billing = DataProcessor.clean_room_column(df_billing)
        
        # Clean Keys (Name)
        df_p112 = DataProcessor.clean_guest_name(df_p112)
        
        # Parse Dates
        df_p112 = DataProcessor.parse_dates(df_p112, ['Arrival', 'Departure'])
        df_billing = DataProcessor.parse_dates(df_billing, ['TrxDate'])
        df_identity = DataProcessor.parse_dates(df_identity, ['Arrival', 'Departure'])
        
        # ---- FISCAL ENRICHMENT (SIAT) ----
        if df_siat is not None and not df_siat.empty:
            logger.info("Performing Fiscal Enrichment (D110 + Libro de Ventas)...")
            df_siat = DataProcessor.normalize_columns(df_siat)
            
            # Key cleaning for SIAT
            if 'BillNo' in df_siat.columns:
                df_siat['BillNo'] = df_siat['BillNo'].astype(str).str.strip().str.replace('.0', '', regex=False)
                
                # Prep Billing for match
                df_billing['BillNo_Clean'] = df_billing['BillNo'].astype(str).str.strip().str.replace('.0', '', regex=False)
                
                # Drop duplicate BillNos in SIAT (take first)
                df_siat_dedup = df_siat.drop_duplicates(subset=['BillNo'])
                
                # Merge Fiscal Data
                # We want 'IdentificationNumber' (NIT) and 'FiscalBillNo' (Auth) from SIAT
                # We rename SIAT cols to avoid overwrite unless intended?
                # Actually, SIAT is the source of truth for 'FiscalBillNo' and 'NIT'
                fiscal_cols = ['BillNo', 'IdentificationNumber', 'FiscalBillNo', 'FiscalName', 'TrxDate'] 
                fiscal_cols = [c for c in fiscal_cols if c in df_siat_dedup.columns]
                
                df_siat_subset = df_siat_dedup[fiscal_cols].rename(columns={
                    'IdentificationNumber': 'FiscalNIT',
                    'FiscalBillNo': 'FiscalAuthCode',
                    'FiscalName': 'FiscalName',
                    'TrxDate': 'FiscalDate'
                })
                
                df_billing = pd.merge(df_billing, df_siat_subset, left_on='BillNo_Clean', right_on='BillNo', how='left', suffixes=('', '_siat'))
                
                # Apply Overrides (Fiscal Data Priority)
                # If FiscalNIT found, use it as IdentificationNumber
                if 'FiscalNIT' in df_billing.columns:
                    mask = df_billing['FiscalNIT'].notna() & (df_billing['FiscalNIT'].astype(str).str.strip() != '')
                    df_billing.loc[mask, 'IdentificationNumber'] = df_billing.loc[mask, 'FiscalNIT']
                    logger.info(f"Updated {mask.sum()} billing records with Fiscal NIT from Sales Book.")
                
                if 'FiscalAuthCode' in df_billing.columns:
                    mask = df_billing['FiscalAuthCode'].notna()
                    df_billing.loc[mask, 'FiscalBillNo'] = df_billing.loc[mask, 'FiscalAuthCode']
                
                # Clean up aux cols
                df_billing.drop(columns=['BillNo_Clean', 'BillNo_siat', 'FiscalNIT', 'FiscalAuthCode'], inplace=True, errors='ignore')
                
        # ---- DATE FILTERING ----
        if target_period:
            logger.info(f"Applying Target Period Filter: {target_period}")
            df_p112 = DataProcessor.filter_stays_by_period(df_p112, target_period)
            df_billing = DataProcessor.filter_by_period(df_billing, 'TrxDate', target_period)
        
        # ---- Filter P112 (Guests) ----
        if not df_p112.empty and 'NoOfRooms' in df_p112.columns:
             logger.info(f"Skipping P112 NoOfRooms filter. Total rows: {len(df_p112)}")
        
        # ---- Filter D110 (Billing) ----
        if not df_billing.empty and 'TransactionDescription' in df_billing.columns:
            valid_transactions = [
                'Manual - Visa Card',
                'Manuel - Visa Card', 
                'Deposit Transfer at C/I',
                'Pacas',
                'Deposito Bancario',
                'Room Charge(Manual)',
                'City Ledger - Cobranzas',
                'Manual - MasterCard / Euro Card',
                'American Express',
                'Master Card',
                'Visa Admin'
            ]
            
            mask = df_billing['TransactionDescription'].astype(str).str.strip().isin(valid_transactions)
            filtered_df = df_billing[mask].copy()
            logger.info(f"Filtered D110 transactions: {len(df_billing)} -> {len(filtered_df)} rows")
            df_billing = filtered_df
        
        # Cols P112
        cols_p112 = ['Room', 'GuestName', 'Arrival', 'Departure', 'ResvStatus', 'Adults', 'Children', 'CompanyName', 'GroupName']
        cols_p112 = [c for c in cols_p112 if c in df_p112.columns]
        df_p112 = df_p112[cols_p112].copy()
        
        # Filter P112 Guests (Remove Children/Cancelled)
        df_p112 = DataProcessor.filter_p112_guests(df_p112)
        
        # Cols Identity 
        cols_identity = ['Room', 'FirstName', 'LastName', 'IdentificationNumber', 'Nationality', 'Arrival', 'Departure', 'BillNo']
        if not df_identity.empty:
            cols_identity = [c for c in cols_identity if c in df_identity.columns]
            df_identity = df_identity[cols_identity].copy()
            # Rename BillNo/ID to avoid colliding with Fiscal Data if we merge later?
            # We want to PRESERVE Fiscal ID if present in Billing, else Fallback to this
            if 'BillNo' in df_identity.columns:
                df_identity.rename(columns={'BillNo': 'BillNo_identity'}, inplace=True)
            if 'IdentificationNumber' in df_identity.columns:
                df_identity.rename(columns={'IdentificationNumber': 'Passport_identity'}, inplace=True)
        
        cols_billing = ['Room', 'BillNo', 'FiscalBillNo', 'FiscalName', 'IdentificationNumber', 'FtDebit', 'FtCredit', 'TransactionDescription', 'TrxDate']
        if not df_billing.empty:
            cols_billing = [c for c in cols_billing if c in df_billing.columns]
            df_billing = df_billing[cols_billing].copy()
            
        return df_p112, df_identity, df_billing

    @staticmethod
    def filter_p112_guests(df: pd.DataFrame) -> pd.DataFrame:
        """Filters out children-only rows and cancelled reservations."""
        if df.empty: return df
        initial_count = len(df)
        
        # Filter 1: ResvStatus
        if 'ResvStatus' in df.columns:
            invalid_statuses = ['CANCELLED', 'NO SHOW', 'WAITLIST']
            df = df[~df['ResvStatus'].astype(str).str.upper().isin(invalid_statuses)].copy()
            
        # Filter 2: Adults > 0
        if 'Adults' in df.columns:
            df['Adults'] = pd.to_numeric(df['Adults'], errors='coerce').fillna(0)
            df = df[df['Adults'] > 0].copy()
            
        if len(df) < initial_count:
            logger.info(f"Filtered P112 Guests (Children/Cancelled): {initial_count} -> {len(df)}")
        return df

    @staticmethod
    def merge_datasets(df_p112, df_identity, df_billing):
        """Merges P112, Identity, and Billing using Room-Primary logic with Weighted Scoring."""
        logger.info("Merging datasets with Enhanced Scoring Logic...")
        
        # 1. Enrich P112 with Identity if available
        if not df_identity.empty:
            if 'GuestName' not in df_identity.columns and 'FirstName' in df_identity.columns and 'LastName' in df_identity.columns:
                df_identity['GuestName'] = df_identity['LastName'].fillna('') + ", " + df_identity['FirstName'].fillna('')
                df_identity = DataProcessor.clean_guest_name(df_identity)
            
            # Merge on Room first (Left Join)
            df_p112 = df_p112.reset_index(drop=True)
            merged_temp = pd.merge(df_p112.reset_index(), df_identity, on='Room', how='left', suffixes=('', '_id'))
            
            def calculate_match_score(row):
                # Returns a score: 0 = No Match, >=50 = Valid Match
                if pd.isna(row.get('GuestName_id')): return 0

                score = 0
                
                # --- 1. Date Overlap Check (Base Confidence: 50) ---
                start_p = row.get('Arrival')
                end_p = row.get('Departure')
                start_i = row.get('Arrival_id')
                end_i = row.get('Departure_id')
                
                date_match = False
                if pd.notna(start_p) and pd.notna(start_i):
                    # Handle NaT as "Future" (Open reservation)
                    # If end_p is NaT, we assume they are still there -> Match if StartA <= EndB (or EndB NaT)
                    # If end_i is NaT, identity is there indefinitely -> Match if EndA >= StartB
                    
                    # Effective Ends: Use a far future date for NaT
                    far_future = pd.Timestamp.max
                    eff_end_p = end_p if pd.notna(end_p) else far_future
                    eff_end_i = end_i if pd.notna(end_i) else far_future
                    
                    # Classic Overlap: StartA <= EndB AND EndA >= StartB
                    if (start_p <= eff_end_i) and (eff_end_p >= start_i):
                        date_match = True
                        score += 50
                
                # --- 2. Name Match Check (High Confidence: +100) ---
                name_p112 = str(row.get('GuestName', '')).lower()
                name_id = str(row.get('GuestName_id', '')).lower()
                
                if name_p112 and name_id:
                    if name_p112 == name_id:
                         score += 100
                    else:
                        fuzz_score = fuzz.token_set_ratio(name_p112, name_id)
                        if fuzz_score > FUZZ_THRESHOLD:
                             # Add fuzzy score directly? Or just fixed bonus?
                             # Let's add fuzzy score so better fuzzy matches win
                             score += fuzz_score
                
                return score

            merged_temp['match_score'] = merged_temp.apply(calculate_match_score, axis=1)
            
            # Filter to valid matches (Score >= 50 means either Dates Overlap OR Strong Name Match)
            # We require at least one strong signal.
            valid_matches = merged_temp[merged_temp['match_score'] >= 50].copy()
            
            # Deduplication Strategy
            # Sort by Score DESC so best match comes first
            valid_matches = valid_matches.sort_values(by=['index', 'match_score'], ascending=[True, False])
            
            # Keep only the FIRST (Best) match for each P112 row
            valid_matches = valid_matches.drop_duplicates(subset=['index'])
            
            # --- GENERATE MATCH TECHNIQUE & CONFIDENCE ---
            def get_technique(score):
                if score >= 150: return "Exact Match + Date"
                if score >= 130: return "Strong Fuzzy Match + Date"
                if score >= 100: return "Exact Name Match (No Date)"
                if score >= 80: return "Fuzzy Match (No Date)"
                if score == 50: return "Date Overlap Only (Check Name)"
                return "Weak Match"

            valid_matches['match_technique'] = valid_matches['match_score'].apply(get_technique)
            valid_matches = valid_matches.rename(columns={'match_score': 'match_confidence'})

            matched_indices = valid_matches['index'].unique()
            
            unmatched_mask = ~df_p112.index.isin(matched_indices)
            unmatched_rows = df_p112[unmatched_mask].copy()
            
            # Fix columns for unmatched
            cols_to_add_id = [c for c in df_identity.columns if c != 'Room']
            # Add new metadata columns to unmatched
            unmatched_rows['match_technique'] = 'No Match'
            unmatched_rows['match_confidence'] = 0
            
            for col in cols_to_add_id:
                if col not in unmatched_rows.columns:
                    unmatched_rows[col] = None
            
            # Clean up valid_matches columns
            # REMOVED match_score from drop list as it's renamed to match_confidence
            cols_to_drop = ['index', 'GuestName_id', 'Arrival_id', 'Departure_id']
            # Also drop _id suffixes if they conflict (except we want the data)
            
            valid_matches = valid_matches.drop(columns=[c for c in cols_to_drop if c in valid_matches.columns])
            
            # Combine back
            # Reset index to avoid overlap/duplication
            valid_matches = valid_matches.reset_index(drop=True)
            unmatched_rows = unmatched_rows.reset_index(drop=True)
            
            # Ensure no duplicate columns in valid_matches (Source of InvalidIndexError)
            valid_matches = valid_matches.loc[:, ~valid_matches.columns.duplicated()]
            
            # Align unmatched_rows columns to valid_matches
            # Any matching columns keep data, new columns get NaN, extra columns dropped
            unmatched_rows = unmatched_rows.reindex(columns=valid_matches.columns)
            
            merged_p112 = pd.concat([valid_matches, unmatched_rows], ignore_index=True)
            logger.info(f"Enhanced Identity Merge Stats: {len(valid_matches)} matched, {len(unmatched_rows)} unmatched.")
            
        else:
            merged_p112 = df_p112.copy()
            merged_p112['Passport_identity'] = None
            merged_p112['Nationality'] = None
            merged_p112['match_technique'] = 'No Identity Data'
            merged_p112['match_confidence'] = 0
        
        # 2. Merge P112 with Billing
        if df_billing.empty: 
            logger.warning("Billing DataFrame is empty! Returning P112 guests with empty billing columns.")
            for c in ['BillNo', 'FiscalBillNo', 'TransactionDescription', 'TrxDate']:
                merged_p112[c] = None
            return merged_p112
        
        merged_all = pd.merge(df_billing, merged_p112, on='Room', how='left')
        
        # 3. Filter by Date Range strictly
        # Match if TrxDate is between Arrival and Departure (handling NaT)
        
        # Helper for vectorised comparison with NaT
        far_future = pd.Timestamp.max
        
        # Create temp series for comparison
        trx = merged_all['TrxDate']
        arr = merged_all['Arrival']
        dep = merged_all['Departure'].fillna(far_future) # Treat NaT departure as open
        
        date_mask = (trx >= arr) & (trx <= dep)
        
        # Check if we are losing too many rows
        if date_mask.sum() == 0 and len(merged_all) > 0:
             logger.warning("All rows filtered out by date range! Check date parsing.")
        
        # Final DataFrame
        cleaned_df = merged_all[date_mask].copy()
        
        # Ensure BillNo exists (even if all NaN)
        if 'BillNo' not in cleaned_df.columns:
            cleaned_df['BillNo'] = None
            
        # --- Backfilling Logic ---
        # 1. BillNo Backfill
        if 'BillNo_identity' in cleaned_df.columns:
            missing_mask = cleaned_df['BillNo'].isna() | (cleaned_df['BillNo'].astype(str).str.strip() == '')
            filled_count = missing_mask.sum()
            cleaned_df.loc[missing_mask, 'BillNo'] = cleaned_df.loc[missing_mask, 'BillNo_identity']
            
            # Recalculate missing
            still_missing = (cleaned_df['BillNo'].isna() | (cleaned_df['BillNo'].astype(str).str.strip() == '')).sum()
            logger.info(f"Invoice Backfilling: Filled {filled_count - still_missing} rows using Identity data.")

        # 2. Identity Fallback (Fiscal > Personal)
        # Ensure IdentificationNumber exists
        if 'IdentificationNumber' not in cleaned_df.columns:
            cleaned_df['IdentificationNumber'] = None
            
        # If ID is missing, try Passport (from AD154)
        if 'Passport_identity' in cleaned_df.columns:
             missing_id_mask = cleaned_df['IdentificationNumber'].isna() | (cleaned_df['IdentificationNumber'].astype(str).str.strip() == '')
             cleaned_df.loc[missing_id_mask, 'IdentificationNumber'] = cleaned_df.loc[missing_id_mask, 'Passport_identity']
             logger.info(f"Identity Fallback: Filled {missing_id_mask.sum()} IDs using Personal Passport info.")

        # --- Company/Group Logic ---
        cleaned_df = DataProcessor._propagate_group_invoices(cleaned_df)
        
        logger.info(f"Merge & Date Filter: {len(merged_all)} -> {len(cleaned_df)} rows")
        
        return cleaned_df

    @staticmethod
    def _propagate_group_invoices(df: pd.DataFrame) -> pd.DataFrame:
        """
        For guests with missing bills, check if they belong to a Company/Group 
        that has a valid bill on another room.
        """
        # We need BillNo, CompanyName/GroupName
        # Check if columns exist
        if 'CompanyName' not in df.columns and 'GroupName' not in df.columns:
            return df
            
        initial_missing = (df['BillNo'].isna() | (df['BillNo'].astype(str).str.strip() == '')).sum()
        if initial_missing == 0: return df
        
        logger.info(f"Checking Group/Company propagation for {initial_missing} rows...")

        # 1. Build Map of Group/Company -> Bill Info
        # We assume if a Group has a bill, it's shared/master.
        # We exclude rows with no bill.
        valid_bills = df[df['BillNo'].notna() & (df['BillNo'].astype(str).str.strip() != '')]
        
        # Maps: Name -> {BillNo, Fiscal}
        group_map = {}
        company_map = {}
        
        for _, row in valid_bills.iterrows():
            b = row.get('BillNo')
            fb = row.get('FiscalBillNo')
            
            g = row.get('GroupName')
            if pd.notna(g) and str(g).strip():
                if g not in group_map: group_map[g] = {'b': b, 'f': fb}
                
            c = row.get('CompanyName')
            if pd.notna(c) and str(c).strip():
                if c not in company_map: company_map[c] = {'b': b, 'f': fb}

        # 2. Fill Missing
        def fill_row(row):
            # Only fill if missing
            if pd.notna(row['BillNo']) and str(row['BillNo']).strip():
                return row
            
            match = None
            g = row.get('GroupName')
            if pd.notna(g) and g in group_map:
                match = group_map[g]
            
            if not match:
                c = row.get('CompanyName')
                if pd.notna(c) and c in company_map:
                    match = company_map[c]
            
            if match:
                row['BillNo'] = match['b']
                row['FiscalBillNo'] = match['f']
                # Mark as propagated
                current_desc = str(row.get('TransactionDescription', ''))
                if current_desc == 'nan': current_desc = ''
                # Use g or c for description (need to capture which one matched)
                source_name = g if (g and g in group_map) else c
                row['TransactionDescription'] = f"{current_desc} (Group Match: {source_name})".strip()
            
            return row
            
        df = df.apply(fill_row, axis=1)
        
        final_missing = (df['BillNo'].isna() | (df['BillNo'].astype(str).str.strip() == '')).sum()
        if final_missing < initial_missing:
            logger.info(f"Group Propagation: Filled {initial_missing - final_missing} rows.")
            
        return df

    @staticmethod
    def _validate_name_match(row) -> bool:
        return True
