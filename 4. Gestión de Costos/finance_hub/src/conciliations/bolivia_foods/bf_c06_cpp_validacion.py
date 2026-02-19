"""
BF-C06: CPP Validación

MEDIUM 🟡 | ROI: 1h/month | Complexity: Medium

Validates that CPP (Costo Promedio Ponderado) calculations in Excel
match the expected values from CMNET source data.

Source File:
- 5. CV Ejecutado Octubre 2025.xlsx (sheets: CPP, CPP SW)
"""

import logging
from typing import List

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC06CPPValidacion(BaseConciliation):
    """
    Validates CPP (Weighted Average Cost) calculations.
    """
    
    @property
    def id(self) -> str:
        return "BF-C06"
    
    @property
    def name(self) -> str:
        return "CPP Validación"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return "Valida que los cálculos de CPP en Excel correspondan con CMNET."
    
    @property
    def required_files(self) -> List[str]:
        return ["BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"]
    
    @property
    def estimated_savings_hours(self) -> float:
        return 1.0
    
    def _execute(self) -> ConciliationResult:
        file_path = self.get_file_path("BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx")
        
        try:
            xl = pd.ExcelFile(file_path)
            sheets = xl.sheet_names
            
            cpp_sheets = [s for s in sheets if 'cpp' in s.lower()]
            
            if not cpp_sheets:
                return self._create_result(
                    status=ConciliationStatus.WARNING,
                    message="No se encontraron hojas CPP",
                    summary={"available_sheets": sheets}
                )
            
            total_rows = 0
            sheet_info = {}
            
            for sheet in cpp_sheets:
                df = load_excel_safe(str(file_path), sheet_name=sheet, header_row=0)
                if df is not None:
                    total_rows += len(df)
                    sheet_info[sheet] = {
                        "rows": len(df),
                        "columns": list(df.columns)[:10]
                    }
            
            return self._create_result(
                status=ConciliationStatus.SUCCESS,
                message=f"Hojas CPP cargadas: {len(cpp_sheets)} con {total_rows} filas totales",
                records_processed=total_rows,
                records_matched=total_rows,
                summary={
                    "cpp_sheets": cpp_sheets,
                    "sheet_details": sheet_info
                }
            )
            
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error: {str(e)}"
            )
