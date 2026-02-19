import logging
import os
from typing import Dict, List, Optional
from ..utils.excel_parser import load_excel_safe

# Get logger
logger = logging.getLogger(__name__)

class FileValidator:
    """
    Validates the existence and structure of manual Excel files.
    """
    
    def __init__(self, base_path: str):
        self.base_path = base_path
        # Define Schema (Migrated from validate_structure.py)
        self.schema = {
            "BF_KARDEX": {
                "path_suffix": "finance_hub/data/raw/bolivia_foods/BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx",
                "sheet": "kardex MOV",
                "header_row": 0,
                "required_columns": ["codartigo", "datamov", "qtdemov"]
            },
            "BF_COST": {
                "path_suffix": "finance_hub/data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx",
                "sheet": "CV BK 2025",
                "header_row": 2,
                "required_columns": ["marca", "grupo", "item"]
            }
        }

    def validate_all(self) -> bool:
        """
        Runs validation on all configured files.
        Returns True if all valid, False otherwise.
        """
        logger.info("Starting Full Validation Protocol")
        all_valid = True
        
        for key, config in self.schema.items():
            if not self._validate_file(key, config):
                all_valid = False
                
        logger.info(f"Validation Complete. Status: {'✅ SUCCESS' if all_valid else '❌ FAILURE'}")
        return all_valid

    def _validate_file(self, key: str, config: Dict) -> bool:
        full_path = os.path.join(self.base_path, config['path_suffix'])
        logger.debug(f"Validating {key} at {full_path}")
        
        if not os.path.exists(full_path):
            logger.error(f"[{key}] File Missing: {full_path}")
            return False
            
        df = load_excel_safe(full_path, sheet_name=config['sheet'], header_row=config['header_row'])
        if df is None:
            logger.error(f"[{key}] Failed to load content")
            return False
            
        # Check Columns
        missing = [c for c in config['required_columns'] if c not in df.columns]
        if missing:
            logger.warning(f"[{key}] Missing Columns: {missing}")
            logger.debug(f"[{key}] Found: {list(df.columns)[:5]}...")
            return False
            
        logger.info(f"[{key}] Structure Valid ({len(df)} rows)")
        return True
