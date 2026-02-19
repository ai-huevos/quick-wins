import pandas as pd
import shutil
import os
from datetime import datetime
from openpyxl import load_workbook
from ..config.settings import OUTPUT_DIR, INPUT_DIR
from ..core.logger import logger

class ReportService:
    @staticmethod
    def generate_consolidated_report(final_df: pd.DataFrame, template_path: str = None):
        """Exports the main consolidated report, appending to the template if provided."""
        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        
        # DEBUG: Inspect incoming final_df
        logger.info(f"Report Generation - Final DF Columns: {list(final_df.columns)}")
        if 'Nationality' in final_df.columns:
            nat_count = final_df['Nationality'].notna().sum()
            logger.info(f"Report Generation - Nationality populated count: {nat_count} / {len(final_df)}")
        else:
            logger.warning("Report Generation - Nationality column MISSING in final_df!")

        if template_path and os.path.exists(template_path):
            output_file = OUTPUT_DIR / f"Consolidated_Report_{timestamp}.xlsx"
            
            # Copy template to output
            try:
                shutil.copy(template_path, output_file)
                logger.info(f"Created output file from template: {output_file}")
                
                # Check for existing data in 'Enero' to avoid duplicates
                try:
                    existing_df = pd.read_excel(output_file, sheet_name='Enero')
                    existing_bills = set(existing_df['NUMERO DE FACTURA'].dropna().astype(str).str.strip())
                    logger.info(f"Found {len(existing_bills)} existing bills in template.")
                except Exception as e:
                    logger.warning(f"Could not read existing bills: {e}")
                    existing_bills = set()
                
                # Filter final_df
                if 'BillNo' in final_df.columns:
                    final_df['BillNo'] = final_df['BillNo'].astype(str).str.strip()
                    mask_new = ~final_df['BillNo'].isin(existing_bills)
                    count_before = len(final_df)
                    final_df_to_append = final_df[mask_new].copy()
                    logger.info(f"Crossing Result: {count_before} -> {len(final_df_to_append)} rows to append (missing from template).")
                else:
                    final_df_to_append = final_df.copy()

                if final_df_to_append.empty:
                    logger.info("No new data to append.")
                    return output_file

                # Helper to get column robustly
                def get_col(df, col_name):
                    # Check for x/y variants if main missing
                    if col_name not in df.columns:
                        if f"{col_name}_x" in df.columns:
                             logger.warning(f"Column {col_name} not found, using {col_name}_x")
                             return df[f"{col_name}_x"]
                        if f"{col_name}_y" in df.columns:
                             logger.warning(f"Column {col_name} not found, using {col_name}_y")
                             return df[f"{col_name}_y"]
                    
                    val = df.get(col_name)
                    if isinstance(val, pd.DataFrame):
                        logger.warning(f"Duplicate column found for {col_name}, using first occurrence.")
                        return val.iloc[:, 0]
                    return val

                # Map columns to Template Schema
                mapped_df = pd.DataFrame()
                
                # CARNET: Prefer Passport (Personal ID), fallback to IdentificationNumber if Passport missing
                passport_col = get_col(final_df_to_append, 'Passport_identity')
                # If checking entire series is empty/all-null is tricky with get_col return type variance
                # but pandas assignment handles NaNs well.
                mapped_df['CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED'] = passport_col
                
                mapped_df['NACIONALIDAD'] = get_col(final_df_to_append, 'Nationality')
                mapped_df['FECHA DE INGRESO'] = get_col(final_df_to_append, 'Arrival')
                mapped_df['FECHA DE SALIDA'] = get_col(final_df_to_append, 'Departure')
                mapped_df['NUMERO DE FACTURA'] = get_col(final_df_to_append, 'BillNo')
                mapped_df['CUF O NRO DE AUTORIZACION'] = get_col(final_df_to_append, 'FiscalBillNo')
                mapped_df['OBSERVACION'] = get_col(final_df_to_append, 'TransactionDescription') 
                mapped_df['JUSTIFICACION'] = ''
                
                # NIT/CI Beneficiario: Use the primary IdentificationNumber (which has Fiscal Override)
                mapped_df['NIT O CI DEL BENEFICIARIO'] = get_col(final_df_to_append, 'IdentificationNumber')
                
                mapped_df['ROOM'] = get_col(final_df_to_append, 'Room')
                mapped_df['HUESPED'] = get_col(final_df_to_append, 'GuestName') 
                
                # New Validation Columns
                mapped_df['TECNICA_OBTENCION'] = get_col(final_df_to_append, 'match_technique')
                mapped_df['NIVEL_CONFIANZA'] = get_col(final_df_to_append, 'match_confidence')
                
                # Ensure existing columns logic + Allow new columns
                # We want to respect the template order, then add our new columns at the end
                final_columns = list(existing_df.columns)
                new_cols_to_add = ['TECNICA_OBTENCION', 'NIVEL_CONFIANZA']
                
                for nc in new_cols_to_add:
                    if nc not in final_columns:
                        final_columns.append(nc)
                
                # Ensure mapped_df has all columns from existing (fill None)
                for col in final_columns:
                    if col not in mapped_df.columns:
                        mapped_df[col] = None 
                
                # Reorder
                mapped_df = mapped_df[final_columns]
                
                # Concat
                full_df = pd.concat([existing_df, mapped_df], ignore_index=True)
                
                # Write back
                with pd.ExcelWriter(output_file, engine='openpyxl', mode='a', if_sheet_exists='replace') as writer:
                    full_df.to_excel(writer, sheet_name='Enero', index=False)
                    
                logger.info(f"Successfully updated 'Enero' sheet with {len(mapped_df)} new rows.")
                return output_file
                
            except Exception as e:
                logger.error(f"Failed to update template: {e}")
        
        # Standard Export
        output_file = OUTPUT_DIR / f"Consolidated_Report_{timestamp}.xlsx"
        logger.info(f"Exporting standard consolidated report to {output_file}...")
        final_df.to_excel(output_file, index=False)
        return output_file

    @staticmethod
    def generate_missing_data_report(final_df: pd.DataFrame):
        """Exports a report of guests missing passport info."""
        if 'IdentificationNumber' not in final_df.columns:
            logger.warning("Cannot generate missing data report: IdentificationNumber column missing.")
            return

        missing_df = final_df[final_df['IdentificationNumber'].isna()].copy()
        
        if missing_df.empty:
            logger.info("Great news! No missing passport data found.")
            return

        timestamp = datetime.now().strftime('%Y-%m-%d_%H-%M-%S')
        output_file = OUTPUT_DIR / f"Missing_Data_Report_{timestamp}.xlsx"
        
        cols_missing = ['Room', 'GuestName', 'Arrival', 'Departure', 'ResvStatus', 'FiscalBillNo']
        cols_missing = [c for c in cols_missing if c in missing_df.columns]
        
        missing_df = missing_df[cols_missing].drop_duplicates()
        
        try:
            logger.info(f"Exporting missing data report to {output_file} ({len(missing_df)} records)...")
            missing_df.to_excel(output_file, index=False)
        except Exception as e:
             logger.error(f"Failed to generate missing data report: {e}")
