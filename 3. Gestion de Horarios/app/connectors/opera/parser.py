import pandas as pd
from typing import Dict, Any, List, Optional

class OperaParser:
    """
    Parses Opera Property Management System Export files.
    """
    
    REQUIRED_COLUMNS = ['Room', 'Housekeeping Status', 'Front Office Status']
    
    def parse_file(self, file_path: str) -> pd.DataFrame:
        """
        Parses an Excel file and validates essential Opera columns.
        """
        try:
            df = pd.read_excel(file_path)
            self.validate_schema(df)
            return df
        except Exception as e:
            raise ValueError(f"Failed to parse Opera file: {e}")

    def validate_schema(self, df: pd.DataFrame):
        missing = [col for col in self.REQUIRED_COLUMNS if col not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
