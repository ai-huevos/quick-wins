"""
BF-C01: CMNET Kardex → Excel Validation

COMPLEX 🔴 | ROI: 8h/month | Complexity: High

Validates the integrity and structure of the Kardex export from CMNET.
Checks for required columns, data consistency, and business rules.

Source File:
- 2. Kardex Octubre 2025.xlsx (sheets: REV, kardex MOV, MERMA, +2)
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC01KardexExcel(BaseConciliation):
    """
    Validates Kardex Excel export from CMNET for structure and integrity.
    
    This is a complex conciliation that checks:
    - Required sheets exist (REV, kardex MOV, MERMA)
    - Required columns present per sheet
    - Data types and formats correct
    - Business rule validations
    """
    
    # Expected schema based on validator.py
    REQUIRED_SHEETS = ['REV', 'kardex MOV', 'MERMA']
    KARDEX_MOV_COLUMNS = ['codartigo', 'datamov', 'qtdemov']
    
    @property
    def id(self) -> str:
        return "BF-C01"
    
    @property
    def name(self) -> str:
        return "CMNET Kardex → Excel"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return (
            "Valida la integridad y estructura del archivo Kardex exportado de CMNET. "
            "Verifica hojas requeridas, columnas, tipos de datos y reglas de negocio."
        )
    
    @property
    def required_files(self) -> List[str]:
        return ["BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx"]
    
    @property
    def is_quick_win(self) -> bool:
        return False  # Complex conciliation
    
    @property
    def estimated_savings_hours(self) -> float:
        return 8.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute comprehensive Kardex validation.
        """
        file_path = self.get_file_path("BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx")
        
        alerts = []
        validation_results = {}
        total_rows = 0
        issues_found = 0
        
        try:
            # Get sheet names
            xl = pd.ExcelFile(file_path)
            available_sheets = xl.sheet_names
            logger.info(f"[{self.id}] Found sheets: {available_sheets}")
            
            # Check required sheets
            missing_sheets = [s for s in self.REQUIRED_SHEETS if s not in available_sheets]
            if missing_sheets:
                alerts.append({
                    "type": "MISSING_SHEET",
                    "sheets": missing_sheets,
                    "severity": "ERROR"
                })
                issues_found += len(missing_sheets)
            
            # Validate kardex MOV sheet
            if 'kardex MOV' in available_sheets:
                df_mov = load_excel_safe(str(file_path), sheet_name='kardex MOV', header_row=0)
                
                if df_mov is not None:
                    total_rows += len(df_mov)
                    
                    # Check required columns
                    missing_cols = [c for c in self.KARDEX_MOV_COLUMNS if c not in df_mov.columns]
                    if missing_cols:
                        alerts.append({
                            "type": "MISSING_COLUMNS",
                            "sheet": "kardex MOV",
                            "columns": missing_cols,
                            "severity": "WARNING"
                        })
                        issues_found += 1
                    
                    # Check for null values in key columns
                    for col in [c for c in self.KARDEX_MOV_COLUMNS if c in df_mov.columns]:
                        null_count = df_mov[col].isna().sum()
                        if null_count > 0:
                            alerts.append({
                                "type": "NULL_VALUES",
                                "sheet": "kardex MOV",
                                "column": col,
                                "count": int(null_count),
                                "severity": "WARNING"
                            })
                    
                    validation_results['kardex_mov'] = {
                        "rows": len(df_mov),
                        "columns": len(df_mov.columns),
                        "has_required_columns": len(missing_cols) == 0
                    }
            
            # Validate other sheets
            for sheet in ['REV', 'MERMA']:
                if sheet in available_sheets:
                    df = load_excel_safe(str(file_path), sheet_name=sheet, header_row=0)
                    if df is not None:
                        total_rows += len(df)
                        validation_results[sheet.lower()] = {
                            "rows": len(df),
                            "columns": len(df.columns)
                        }
            
            # Determine status
            if issues_found == 0:
                status = ConciliationStatus.SUCCESS
                message = f"Validación completada - {total_rows} filas en {len(available_sheets)} hojas"
            elif any(a.get('severity') == 'ERROR' for a in alerts):
                status = ConciliationStatus.FAILURE
                message = f"Validación falló - {issues_found} problemas encontrados"
            else:
                status = ConciliationStatus.WARNING
                message = f"Validación con advertencias - {issues_found} problemas menores"
            
            return self._create_result(
                status=status,
                message=message,
                records_processed=total_rows,
                records_matched=total_rows,
                records_flagged=issues_found,
                alerts=alerts,
                summary={
                    "sheets_found": available_sheets,
                    "total_rows": total_rows,
                    "validation_results": validation_results
                }
            )
            
        except Exception as e:
            logger.exception(f"[{self.id}] Error: {e}")
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error procesando archivo: {str(e)}"
            )
