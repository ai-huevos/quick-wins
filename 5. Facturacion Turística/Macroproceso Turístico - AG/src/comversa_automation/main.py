import argparse
from datetime import datetime
from .core.logger import logger
from .services.file_service import FileService
from .services.data_processor import DataProcessor
from .services.report_service import ReportService

def main():
    parser = argparse.ArgumentParser(description="Comversa Billing Automation")
    parser.add_argument("--month", type=str, help="Target month in YYYY-MM format")
    args = parser.parse_args()
    
    logger.info(f"--- Process Started: {datetime.now()} ---")
    target_period = args.month
    if target_period:
        logger.info(f"Target Conciliation Period: {target_period}")
    else:
        logger.info("No target period specified. Processing all data.")
    
    # 1. Load Data
    # Updated signature: returns p112, identity, billing, siat, template_path
    df_p112, df_identity, df_billing, df_siat, template_path = FileService.detect_and_load_files()
    
    if df_p112 is None:
        logger.error("Critical dependency missing: P112 file. Aborting.")
        return

    # 2. Prepare Data
    df_p112_clean, df_identity_clean, df_billing_clean = DataProcessor.prepare_dataframes(
        df_p112, df_identity, df_billing, df_siat=df_siat, target_period=target_period
    )

    # 3. Merge Logic
    final_df = DataProcessor.merge_datasets(
        df_p112_clean, df_identity_clean, df_billing_clean
    )
    
    # 4. Generate Reports
    # Pass template_path if found
    ReportService.generate_consolidated_report(final_df, template_path=template_path)
    ReportService.generate_missing_data_report(final_df)
    
    # 5. Archive
    # FileService.archive_processed_files() # Commented out for testing persistence
    
    logger.info("--- Process Completed Successfully ---")

if __name__ == "__main__":
    main()
