from datetime import datetime
from .core.logger import logger
# from .services.file_service import FileService # Replaced
from .finance.supabase_service import SupabaseService # New
from .services.data_processor import DataProcessor
from .services.report_service import ReportService
import os

def main():
    logger.info(f"--- Process Started (SUPABASE MODE): {datetime.now()} ---")
    
    try:
        # 1. Load Data from Supabase
        df_p112, df_identity, df_billing, df_siat, template_path = SupabaseService.load_from_supabase()
        
        if df_p112.empty:
            logger.warning("P112 Table is empty. Process might not produce expected results.")
        
        # 2. Prepare Data
        # Ensure DataProcessor can handle the DFs (column names should match if SQL was correct)
        df_p112_clean, df_identity_clean, df_billing_clean = DataProcessor.prepare_dataframes(
            df_p112, df_identity, df_billing
        )

        # 3. Merge Logic
        final_df = DataProcessor.merge_datasets(
            df_p112_clean, df_identity_clean, df_billing_clean
        )
        
        # 4. Generate Reports
        ReportService.generate_consolidated_report(final_df, template_path=template_path)
        ReportService.generate_missing_data_report(final_df)
        
        logger.info("--- Process Completed Successfully (Supabase) ---")

    except Exception as e:
        logger.error(f"An error occurred: {e}", exc_info=True)

if __name__ == "__main__":
    main()
