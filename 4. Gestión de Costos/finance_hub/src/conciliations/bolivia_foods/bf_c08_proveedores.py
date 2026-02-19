"""
BF-C08: Proveedores ↔ Kardex

MEDIUM 🟡 | ROI: 1h/month | Complexity: Medium

Cross-references provider purchases with Kardex entries to validate
that all purchased items are properly recorded.

Source Files:
- PROVEEDORES Y DETALLE HISTORICO DE PRODUCTOS COMPRADOS GESTIÓN 2024 - 2025.xlsx
- 2. Kardex Octubre 2025.xlsx
"""

import logging
from typing import List

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC08Proveedores(BaseConciliation):
    """
    Validates provider purchases match Kardex entries.
    """
    
    @property
    def id(self) -> str:
        return "BF-C08"
    
    @property
    def name(self) -> str:
        return "Proveedores ↔ Kardex"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return "Cruza compras de proveedores con entradas en Kardex."
    
    @property
    def required_files(self) -> List[str]:
        return [
            "BOLIVIAN FOODS/PROVEEDORES Y DETALLE HISTORICO DE PRODUCTOS COMPRADOS GESTIÓN 2024 - 2025.xlsx",
            "BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx"
        ]
    
    @property
    def estimated_savings_hours(self) -> float:
        return 1.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute Proveedores-Kardex reconciliation.
        
        Files:
        - Proveedores: header row 1, columns: Código, Nombre de Producto, Cantidad
        - Kardex: sheet 'kardex MOV', columns: CODARTIGO, DESCPROD, ENTRADA
        
        Logic:
        1. Load Proveedores with purchases by product code
        2. Load Kardex MOV entries by product code
        3. Match on product code (Código ↔ CODARTIGO)
        4. Flag: Purchased but not in Kardex, In Kardex but not purchased
        """
        prov_path = self.get_file_path("BOLIVIAN FOODS/PROVEEDORES Y DETALLE HISTORICO DE PRODUCTOS COMPRADOS GESTIÓN 2024 - 2025.xlsx")
        kardex_path = self.get_file_path("BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx")
        
        # 1. Load Proveedores with header on row 1
        try:
            df_prov = pd.read_excel(str(prov_path), header=1)
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error cargando Proveedores: {e}"
            )
        
        # 2. Load Kardex MOV
        df_kardex = load_excel_safe(str(kardex_path), sheet_name='kardex MOV', header_row=0)
        if df_kardex is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Error cargando Kardex MOV"
            )
        
        logger.info(f"[{self.id}] Proveedores: {len(df_prov)} rows, Kardex: {len(df_kardex)} rows")
        
        # 3. Normalize Proveedores
        df_prov['codigo'] = df_prov['Código'].astype(str).str.strip().str.upper()
        df_prov['qty'] = pd.to_numeric(df_prov['Cantidad en unidades'], errors='coerce').fillna(0)
        
        # Aggregate purchases by product code
        prov_totals = df_prov.groupby('codigo').agg({
            'qty': 'sum',
            'Nombre de Producto': 'first',
            'Nombre Proveedor': lambda x: ', '.join(x.dropna().unique()[:3])
        }).reset_index()
        prov_totals.columns = ['codigo', 'qty_comprado', 'producto', 'proveedores']
        
        # 4. Normalize Kardex
        df_kardex['codigo'] = df_kardex['codartigo'].astype(str).str.strip().str.upper()
        df_kardex['entrada'] = pd.to_numeric(df_kardex['entrada'], errors='coerce').fillna(0)
        
        # Aggregate Kardex entries by product code
        kardex_totals = df_kardex.groupby('codigo').agg({
            'entrada': 'sum',
            'descprod': 'first'
        }).reset_index()
        kardex_totals.columns = ['codigo', 'qty_kardex', 'descripcion']
        
        # 5. Merge on product code
        merged = pd.merge(
            prov_totals,
            kardex_totals,
            on='codigo',
            how='outer',
            indicator=True
        )
        
        # 6. Analyze discrepancies
        only_in_prov = merged[merged['_merge'] == 'left_only']
        only_in_kardex = merged[merged['_merge'] == 'right_only']
        matched = merged[merged['_merge'] == 'both']
        
        # Quantity mismatches (>10% difference)
        matched['qty_diff'] = (matched['qty_comprado'] - matched['qty_kardex']).abs()
        matched['diff_pct'] = matched['qty_diff'] / matched[['qty_comprado', 'qty_kardex']].max(axis=1).replace(0, 1)
        qty_mismatch = matched[matched['diff_pct'] > 0.10]
        
        # 7. Build alerts
        alerts = []
        
        for _, row in only_in_prov.head(20).iterrows():
            alerts.append({
                "type": "PURCHASED_NOT_IN_KARDEX",
                "codigo": row['codigo'],
                "producto": row['producto'],
                "qty_comprado": row['qty_comprado'],
                "proveedores": row['proveedores']
            })
        
        for _, row in only_in_kardex.head(10).iterrows():
            alerts.append({
                "type": "IN_KARDEX_NOT_PURCHASED",
                "codigo": row['codigo'],
                "descripcion": row['descripcion'],
                "qty_kardex": row['qty_kardex']
            })
        
        for _, row in qty_mismatch.head(10).iterrows():
            alerts.append({
                "type": "QUANTITY_MISMATCH",
                "codigo": row['codigo'],
                "producto": row['producto'],
                "comprado": row['qty_comprado'],
                "kardex": row['qty_kardex'],
                "diff_pct": f"{row['diff_pct']*100:.1f}%"
            })
        
        # 8. Summary and status
        records_flagged = len(only_in_prov) + len(only_in_kardex) + len(qty_mismatch)
        records_matched = len(matched) - len(qty_mismatch)
        records_processed = len(prov_totals) + len(kardex_totals)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"✅ Conciliación Proveedores-Kardex perfecta: {records_matched} productos verificados."
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ Se detectaron {records_flagged} diferencias entre Proveedores y Kardex"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "proveedores_productos": len(prov_totals),
                "kardex_productos": len(kardex_totals),
                "matched": len(matched),
                "purchased_not_in_kardex": len(only_in_prov),
                "in_kardex_not_purchased": len(only_in_kardex),
                "qty_mismatches": len(qty_mismatch),
                "total_comprado": float(prov_totals['qty_comprado'].sum()),
                "total_kardex": float(kardex_totals['qty_kardex'].sum())
            }
        )
