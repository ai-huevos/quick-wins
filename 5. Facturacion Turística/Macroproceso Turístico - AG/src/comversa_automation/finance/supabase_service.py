import pandas as pd
from sqlalchemy import create_engine
import os
from ..core.logger import logger
from .models import FinanceBillD110, FinanceDepartureP112, FinancePoliceReportAD154

class SupabaseService:
    @staticmethod
    def get_engine():
        conn_str = os.getenv("SUPABASE_CONNECTION_STRING")
        if not conn_str:
            raise ValueError("SUPABASE_CONNECTION_STRING not found in .env")
        return create_engine(conn_str)

    @staticmethod
    def load_from_supabase():
        """
        Loads data from Supabase tables and returns DataFrames matching the structure
        expected by DataProcessor.
        Returns: df_p112, df_identity, df_billing, df_siat (None), template_path (None)
        """
        engine = SupabaseService.get_engine()
        
        logger.info("Loading data from Supabase...")

        # 1. Load P112
        # DataProcessor expects columns like: 'ResvStatus', 'Departure', 'Room', 'GuestName'
        # Our model has these exact names.
        query_p112 = f"SELECT * FROM {FinanceDepartureP112.__tablename__}"
        df_p112 = pd.read_sql(query_p112, engine)
        logger.info(f"Loaded P112: {len(df_p112)} rows")

        # 2. Load Identity (AD154)
        # DataProcessor expects: 'IdentificationNumber', 'Nationality', etc.
        query_ad154 = f"SELECT * FROM {FinancePoliceReportAD154.__tablename__}"
        df_identity = pd.read_sql(query_ad154, engine)
        logger.info(f"Loaded Identity: {len(df_identity)} rows")

        # 3. Load Billing (D110)
        # DataProcessor expects: 'BillNo', 'FiscalBillNo', 'FtDebit', etc.
        query_d110 = f"SELECT * FROM {FinanceBillD110.__tablename__}"
        df_billing = pd.read_sql(query_d110, engine)
        logger.info(f"Loaded Billing: {len(df_billing)} rows")

        # 4. SIAT - Not in current scope, returning None or Empty DF
        df_siat = pd.DataFrame() 
        
        # 5. Template Path - Assuming standard
        template_path = None # Logic in ReportService handles None (creates new or uses default?)
        # If needed, we can construct the path:
        # template_path = os.path.join(settings.INPUT_DIR, "Plantilla.xlsx")

        return df_p112, df_identity, df_billing, df_siat, template_path
