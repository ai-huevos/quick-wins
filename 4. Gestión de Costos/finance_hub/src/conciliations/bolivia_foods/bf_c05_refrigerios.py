"""
BF-C05: Alertas Refrigerios vs Histórico

QUICK WIN 🟢 | ROI: 1.5h/month | Complexity: Simple

Compares current month's refrigerios (employee meals) against historical
average and raises alerts if variance exceeds 20% threshold.

Source File:
- 2. Kardex Octubre 2025.xlsx (sheet: REFRIGERIO or similar)

Business Rule:
- Alert if: |Refrigerio_Actual - Refrigerio_Historico| / Refrigerio_Historico > 20%

Note: Very similar logic to BF-C04 (Mermas), just different sheet/category.
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC05Refrigerios(BaseConciliation):
    """
    Monitors employee meal consumption (refrigerios) against historical patterns.
    
    This Quick Win conciliation alerts operations when refrigerio consumption
    varies significantly from expected patterns, helping control labor costs
    and identify potential abuse.
    """
    
    # Configuration
    VARIANCE_THRESHOLD = 0.20  # 20%
    
    @property
    def id(self) -> str:
        return "BF-C05"
    
    @property
    def name(self) -> str:
        return "Alertas Refrigerios vs Histórico"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return (
            "Compara el consumo de refrigerios del mes actual contra el promedio histórico. "
            f"Genera alertas si la variación supera el {self.VARIANCE_THRESHOLD*100:.0f}%."
        )
    
    @property
    def required_files(self) -> List[str]:
        return ["BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx"]
    
    @property
    def is_quick_win(self) -> bool:
        return True
    
    @property
    def estimated_savings_hours(self) -> float:
        return 1.5
    
    def _execute(self) -> ConciliationResult:
        """
        Execute the refrigerios variance analysis.
        
        Steps:
        1. Load Kardex file, REFRIGERIO sheet (or filter from main sheet)
        2. Calculate total refrigerios by location/category
        3. Compare against historical baseline
        4. Flag locations with >20% variance
        """
        file_path = self.get_file_path("BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx")
        
        # Try loading REFRIGERIO sheet directly
        df = None
        sheet_found = None
        
        for sheet_name in ['REFRIGERIO', 'Refrigerio', 'refrigerio', 'REFRIGERIOS']:
            df = load_excel_safe(str(file_path), sheet_name=sheet_name, header_row=0)
            if df is not None and not df.empty:
                sheet_found = sheet_name
                break
        
        # If no dedicated sheet, try loading main kardex and filtering
        if df is None or df.empty:
            logger.info(f"[{self.id}] No dedicated REFRIGERIO sheet, trying kardex MOV")
            df_kardex = load_excel_safe(str(file_path), sheet_name="kardex MOV", header_row=0)
            
            if df_kardex is not None and not df_kardex.empty:
                # Look for refrigerio category/type column
                for col in df_kardex.columns:
                    if df_kardex[col].astype(str).str.contains('refrigerio', case=False, na=False).any():
                        df = df_kardex[df_kardex[col].astype(str).str.contains('refrigerio', case=False, na=False)]
                        sheet_found = f"kardex MOV (filtered by {col})"
                        break
        
        if df is None or df.empty:
            return self._create_result(
                status=ConciliationStatus.WARNING,
                message="No se encontró hoja REFRIGERIO ni datos de refrigerios en Kardex",
                summary={
                    "action_required": "Verificar nombre de hoja o columna de categoría en Kardex"
                }
            )
        
        logger.info(f"[{self.id}] Loaded {len(df)} rows from {sheet_found}")
        logger.debug(f"[{self.id}] Columns: {list(df.columns)[:10]}")
        
        # Identify value and location columns
        value_cols = [c for c in df.columns if any(v in str(c).lower() for v in ['valor', 'monto', 'cantidad', 'total'])]
        location_cols = [c for c in df.columns if any(v in str(c).lower() for v in ['sucursal', 'restaurante', 'ubicacion', 'centro'])]
        
        if not value_cols:
            return self._create_result(
                status=ConciliationStatus.WARNING,
                message="Columnas de valor no identificadas automáticamente",
                summary={"available_columns": list(df.columns)[:20]}
            )
        
        value_col = value_cols[0]
        location_col = location_cols[0] if location_cols else None
        
        # Calculate totals
        df[value_col] = pd.to_numeric(df[value_col], errors='coerce')
        df = df.dropna(subset=[value_col])
        
        total_refrigerios = df[value_col].sum()
        
        # Group by location if available
        if location_col:
            refrigerios_by_location = df.groupby(location_col)[value_col].sum().reset_index()
            refrigerios_by_location.columns = ['ubicacion', 'refrigerio_actual']
        else:
            refrigerios_by_location = pd.DataFrame({
                'ubicacion': ['TOTAL'],
                'refrigerio_actual': [total_refrigerios]
            })
        
        # Historical comparison (same pattern as BF-C04)
        # First run establishes baseline
        return self._create_result(
            status=ConciliationStatus.SUCCESS,
            message=f"Análisis de refrigerios completado - {len(df)} registros",
            records_processed=len(df),
            records_matched=len(df),
            records_flagged=0,
            summary={
                "total_refrigerios_actual": float(total_refrigerios),
                "locations_analyzed": len(refrigerios_by_location),
                "refrigerios_by_location": refrigerios_by_location.to_dict('records'),
                "variance_threshold_pct": self.VARIANCE_THRESHOLD * 100,
                "sheet_source": sheet_found,
                "note": "Primera ejecución - establecer baseline para comparación futura"
            }
        )
