"""
BF-C02: Kardex ↔ Inventario Físico

COMPLEX 🔴 | ROI: 6h/month | Complexity: High

Compares Kardex system quantities against physical inventory counts.
Flags items with variance > 2%.

Source Files:
- 2. Kardex Octubre 2025.xlsx
- Inventario Finale Octubre 2025 (Ballivian).xlsx
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC02KardexFisico(BaseConciliation):
    """
    Reconciles system inventory (Kardex) with physical counts.
    
    This is a critical conciliation that identifies:
    - Missing items in either system
    - Quantity variances exceeding threshold
    - Potential shrinkage or theft
    """
    
    VARIANCE_THRESHOLD = 0.02  # 2% acceptable variance
    
    @property
    def id(self) -> str:
        return "BF-C02"
    
    @property
    def name(self) -> str:
        return "Kardex ↔ Inventario Físico"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return (
            "Compara las cantidades del sistema Kardex contra el inventario físico. "
            f"Marca items con varianza > {self.VARIANCE_THRESHOLD*100}%."
        )
    
    @property
    def required_files(self) -> List[str]:
        return [
            "BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx",
            "BOLIVIAN FOODS/Inventario Finale Octubre 2025 (Ballivian).xlsx"
        ]
    
    @property
    def is_quick_win(self) -> bool:
        return False
    
    @property
    def estimated_savings_hours(self) -> float:
        return 6.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute inventory reconciliation.
        """
        kardex_path = self.get_file_path("BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx")
        fisico_path = self.get_file_path("BOLIVIAN FOODS/Inventario Finale Octubre 2025 (Ballivian).xlsx")
        
        # Load Kardex
        df_kardex = load_excel_safe(str(kardex_path), sheet_name='kardex MOV', header_row=0)
        if df_kardex is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar archivo Kardex"
            )
        
        # Load Physical Inventory
        df_fisico = load_excel_safe(str(fisico_path), sheet_name=0, header_row=0)
        if df_fisico is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar archivo Inventario Físico"
            )
        
        logger.info(f"[{self.id}] Kardex: {len(df_kardex)} rows, Físico: {len(df_fisico)} rows")
        
        # Identify key columns
        # Kardex: codartigo, qtdemov
        # Físico: probably item code and quantity
        
        alerts = []
        
        # Find matching columns in Kardex
        kardex_item_col = None
        kardex_qty_col = None
        for col in df_kardex.columns:
            if 'codartigo' in str(col).lower() or 'codigo' in str(col).lower():
                kardex_item_col = col
            if 'qtdemov' in str(col).lower() or 'cantidad' in str(col).lower():
                kardex_qty_col = col
        
        # Find matching columns in Físico
        fisico_item_col = None
        fisico_qty_col = None
        for col in df_fisico.columns:
            if any(v in str(col).lower() for v in ['item', 'codigo', 'producto']):
                fisico_item_col = col
            if any(v in str(col).lower() for v in ['cantidad', 'qty', 'stock', 'fisico']):
                fisico_qty_col = col
        
        if not all([kardex_item_col, kardex_qty_col, fisico_item_col, fisico_qty_col]):
            return self._create_result(
                status=ConciliationStatus.WARNING,
                message="No se pudieron identificar columnas para cruce automático",
                summary={
                    "kardex_columns": list(df_kardex.columns)[:10],
                    "fisico_columns": list(df_fisico.columns)[:10],
                    "mapped": {
                        "kardex_item": kardex_item_col,
                        "kardex_qty": kardex_qty_col,
                        "fisico_item": fisico_item_col,
                        "fisico_qty": fisico_qty_col
                    }
                }
            )
        
        # Aggregate Kardex by item
        df_kardex[kardex_qty_col] = pd.to_numeric(df_kardex[kardex_qty_col], errors='coerce')
        kardex_totals = df_kardex.groupby(kardex_item_col)[kardex_qty_col].sum().reset_index()
        kardex_totals.columns = ['item', 'qty_sistema']
        
        # Prepare physical inventory
        df_fisico[fisico_qty_col] = pd.to_numeric(df_fisico[fisico_qty_col], errors='coerce')
        df_fisico = df_fisico.rename(columns={fisico_item_col: 'item', fisico_qty_col: 'qty_fisico'})
        
        # Merge
        merged = kardex_totals.merge(df_fisico[['item', 'qty_fisico']], on='item', how='outer')
        merged = merged.fillna(0)
        
        # Calculate variance
        merged['diferencia'] = merged['qty_sistema'] - merged['qty_fisico']
        merged['varianza_pct'] = abs(merged['diferencia']) / merged[['qty_sistema', 'qty_fisico']].max(axis=1).replace(0, 1)
        
        # Flag items exceeding threshold
        flagged = merged[merged['varianza_pct'] > self.VARIANCE_THRESHOLD]
        
        for _, row in flagged.iterrows():
            alerts.append({
                "type": "INVENTORY_VARIANCE",
                "item": str(row['item']),
                "qty_sistema": float(row['qty_sistema']),
                "qty_fisico": float(row['qty_fisico']),
                "diferencia": float(row['diferencia']),
                "varianza_pct": round(float(row['varianza_pct']) * 100, 2)
            })
        
        records_processed = len(merged)
        records_flagged = len(flagged)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"Inventario reconciliado - {records_processed} items dentro del {self.VARIANCE_THRESHOLD*100}%"
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ {records_flagged} items con varianza > {self.VARIANCE_THRESHOLD*100}%"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_processed - records_flagged,
            records_flagged=records_flagged,
            alerts=alerts[:50],
            summary={
                "threshold_pct": self.VARIANCE_THRESHOLD * 100,
                "items_matched": records_processed - records_flagged,
                "items_flagged": records_flagged,
                "total_diferencia": float(merged['diferencia'].abs().sum())
            }
        )
