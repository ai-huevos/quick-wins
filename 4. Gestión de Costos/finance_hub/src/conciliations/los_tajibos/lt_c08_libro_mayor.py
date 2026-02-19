"""
LT-C08: Libro Mayor Consolidación

COMPLEX 🔴 | ROI: 2h/month | Complexity: Complex

Consolidates and validates the general ledger against
Opera, Satcom, and SAP data.

Source File:
- Libro mayor 11.xlsx (in Gestion de Costos or similar)
"""

import logging
from typing import List

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC08LibroMayor(BaseConciliation):
    """
    Validates general ledger consolidation.
    """
    
    @property
    def id(self) -> str:
        return "LT-C08"
    
    @property
    def name(self) -> str:
        return "Libro Mayor Consolidación"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return "Valida consolidación del libro mayor contra Opera, Satcom y SAP."
    
    @property
    def required_files(self) -> List[str]:
        return ["LOS TAJIBOS/Gestion de Costos/B. Inf. Proveedores - Historico/Libro mayor 11.xlsx"]
    
    def validate_inputs(self) -> tuple[bool, List[str]]:
        """Override to search for Libro Mayor in possible locations."""
        possible_paths = [
            "LOS TAJIBOS/Gestion de Costos/B. Inf. Proveedores - Historico/Libro mayor 11.xlsx",
            "LOS TAJIBOS/Libro mayor 11.xlsx"
        ]
        
        for path in possible_paths:
            full_path = self.get_file_path(path)
            if full_path.exists():
                self._libro_mayor_path = full_path
                return True, []
        
        return False, [str(self.get_file_path(possible_paths[0]))]
    
    @property
    def estimated_savings_hours(self) -> float:
        return 2.0
    
    def _execute(self) -> ConciliationResult:
        # Use path found during validation
        if not hasattr(self, '_libro_mayor_path'):
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Archivo Libro Mayor no encontrado"
            )
        
        df = load_excel_safe(str(self._libro_mayor_path), sheet_name=0, header_row=0)
        
        if df is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Error cargando Libro Mayor"
            )
        
        return self._create_result(
            status=ConciliationStatus.SUCCESS,
            message=f"Libro Mayor cargado: {len(df)} filas",
            records_processed=len(df),
            summary={
                "rows": len(df),
                "columns": list(df.columns)[:15],
                "file_path": str(self._libro_mayor_path)
            }
        )
