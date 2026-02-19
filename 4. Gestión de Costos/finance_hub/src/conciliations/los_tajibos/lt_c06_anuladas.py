"""
LT-C06: Facturas Anuladas Audit

QUICK WIN 🟢 | ROI: 1.5h/month | Complexity: Simple

Cross-references voided invoices between Satcom and SIAT to ensure
all cancellations are properly synchronized.

Source Files:
- xls8. Reporte facturas Anuladas.xlsx
- xls10. Conciliacion de Anuladas.xlsx
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC06Anuladas(BaseConciliation):
    """
    Audits voided invoice consistency across systems.
    
    This Quick Win conciliation ensures that voided invoices
    in Satcom are properly reflected in SIAT for fiscal compliance.
    """
    
    @property
    def id(self) -> str:
        return "LT-C06"
    
    @property
    def name(self) -> str:
        return "Facturas Anuladas Audit"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return (
            "Cruza facturas anuladas entre Satcom y SIAT para verificar "
            "que todas las anulaciones estén sincronizadas correctamente."
        )
    
    @property
    def required_files(self) -> List[str]:
        return [
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls8. Reporte facturas Anuladas.xlsx",
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls10. Conciliacion de Anuladas.xlsx"
        ]
    
    @property
    def is_quick_win(self) -> bool:
        return True
    
    @property
    def estimated_savings_hours(self) -> float:
        return 1.5
    
    def _execute(self) -> ConciliationResult:
        """
        Execute voided invoice audit.
        
        Both files have header on row 2 (0-indexed) with columns:
        - Fecha
        - Nro.Habitacion PM
        - Nombre Huesped /Nombre Evento/ Cliente
        - Nro. Factura a Anular  <- This is the key for matching
        - Razon Social/Nombre
        - NIT
        - Importe Bs
        - Motivo Anulacion
        """
        anuladas_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls8. Reporte facturas Anuladas.xlsx"
        )
        conciliacion_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls10. Conciliacion de Anuladas.xlsx"
        )
        
        # Load Reporte Anuladas with header on row 2
        df_anuladas = load_excel_safe(str(anuladas_path), sheet_name=0, header_row=2)
        if df_anuladas is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar xls8 Reporte facturas Anuladas"
            )
        
        # Load Conciliación - sheet 'Consolidado anuladas' with header on row 2
        df_conciliacion = load_excel_safe(str(conciliacion_path), sheet_name="Consolidado anuladas", header_row=2)
        if df_conciliacion is None:
            # Try first sheet if named sheet doesn't exist
            df_conciliacion = load_excel_safe(str(conciliacion_path), sheet_name=0, header_row=2)
        
        if df_conciliacion is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar xls10 Conciliacion de Anuladas"
            )
        
        logger.info(f"[{self.id}] Anuladas: {len(df_anuladas)} rows, Conciliación: {len(df_conciliacion)} rows")
        
        # Normalize column names
        df_anuladas.columns = [str(c).strip().lower() for c in df_anuladas.columns]
        df_conciliacion.columns = [str(c).strip().lower() for c in df_conciliacion.columns]
        
        logger.debug(f"[{self.id}] Anuladas columns: {list(df_anuladas.columns)}")
        logger.debug(f"[{self.id}] Conciliación columns: {list(df_conciliacion.columns)}")
        
        alerts = []
        
        # Find the invoice number column (Nro. Factura a Anular)
        anuladas_id_col = None
        for col in df_anuladas.columns:
            if 'factura' in col and ('anular' in col or 'nro' in col):
                anuladas_id_col = col
                break
            if 'nro' in col and 'factura' in col:
                anuladas_id_col = col
                break
        
        conciliacion_id_col = None
        for col in df_conciliacion.columns:
            if 'factura' in col and ('anular' in col or 'nro' in col):
                conciliacion_id_col = col
                break
            if 'nro' in col and 'factura' in col:
                conciliacion_id_col = col
                break
        
        # If can't find numbered columns, try to use any matching 'nro' column
        if not anuladas_id_col:
            nro_cols = [c for c in df_anuladas.columns if 'nro' in c.lower()]
            if nro_cols:
                anuladas_id_col = nro_cols[0]
        
        if not conciliacion_id_col:
            nro_cols = [c for c in df_conciliacion.columns if 'nro' in c.lower()]
            if nro_cols:
                conciliacion_id_col = nro_cols[0]
        
        if not anuladas_id_col or not conciliacion_id_col:
            # Fallback: compare by row count and importe
            return self._create_result(
                status=ConciliationStatus.WARNING,
                message="Columnas de factura no identificadas, comparando por resumen",
                records_processed=len(df_anuladas) + len(df_conciliacion),
                summary={
                    "anuladas_rows": len(df_anuladas),
                    "conciliacion_rows": len(df_conciliacion),
                    "difference": abs(len(df_anuladas) - len(df_conciliacion)),
                    "anuladas_columns": list(df_anuladas.columns),
                    "conciliacion_columns": list(df_conciliacion.columns)
                }
            )
        
        # Get unique invoice IDs from each (convert to string for comparison)
        anuladas_ids = set(df_anuladas[anuladas_id_col].dropna().astype(str).str.strip().unique())
        conciliacion_ids = set(df_conciliacion[conciliacion_id_col].dropna().astype(str).str.strip().unique())
        
        # Find discrepancies
        only_in_anuladas = anuladas_ids - conciliacion_ids
        only_in_conciliacion = conciliacion_ids - anuladas_ids
        matched = anuladas_ids & conciliacion_ids
        
        # Build alerts
        for inv_id in list(only_in_anuladas)[:20]:  # Limit to 20
            alerts.append({
                "type": "MISSING_IN_CONCILIACION",
                "invoice_id": inv_id,
                "source": "xls8 Anuladas",
                "action": "Verificar si fue conciliada correctamente"
            })
        
        for inv_id in list(only_in_conciliacion)[:20]:
            alerts.append({
                "type": "MISSING_IN_ANULADAS",
                "invoice_id": inv_id,
                "source": "xls10 Conciliación",
                "action": "Verificar si fue anulada correctamente"
            })
        
        records_processed = len(anuladas_ids) + len(conciliacion_ids)
        records_matched = len(matched)
        records_flagged = len(only_in_anuladas) + len(only_in_conciliacion)
        
        # Determine status
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"✅ Todas las {records_matched} facturas anuladas coinciden"
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ {records_flagged} facturas con discrepancias"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "total_in_anuladas": len(anuladas_ids),
                "total_in_conciliacion": len(conciliacion_ids),
                "matched": records_matched,
                "only_in_anuladas": len(only_in_anuladas),
                "only_in_conciliacion": len(only_in_conciliacion),
                "id_column_anuladas": anuladas_id_col,
                "id_column_conciliacion": conciliacion_id_col
            }
        )
