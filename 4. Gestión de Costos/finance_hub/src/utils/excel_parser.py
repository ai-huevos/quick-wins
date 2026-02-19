import pandas as pd
import os
import logging
from typing import Optional

# Get logger
logger = logging.getLogger(__name__)

def load_excel_safe(filepath: str, sheet_name=0, header_row=0) -> Optional[pd.DataFrame]:
    """
    Loads an Excel file safely, handling common errors.
    Returns DataFrame or None if failed.
    """
    if not os.path.exists(filepath):
        logger.error(f"File not found: {filepath}")
        return None
    
    try:
        logger.debug(f"Loading {filepath} (Sheet: {sheet_name}, Header: {header_row})")
        df = pd.read_excel(filepath, sheet_name=sheet_name, header=header_row)
        
        # Normalize headers: strip text, lower case
        if not df.empty:
            df.columns = [str(c).strip().lower() for c in df.columns]
            
        logger.info(f"Successfully loaded {filepath} ({len(df)} rows)")
        return df
    except Exception as e:
        logger.error(f"Error reading {filepath}: {e}")
        return None

def normalize_date_column(df: pd.DataFrame, col_name: str) -> pd.DataFrame:
    """
    Tries to convert a column to datetime objects.
    """
    if col_name in df.columns:
        df[col_name] = pd.to_datetime(df[col_name], errors='coerce')
    return df
