"""
LT-C02: Satcom ↔ SIAT

HIGH ROI ⭐ | ROI: 33h/month | Complexity: Complex

Validates every Satcom invoice exists in SIAT with matching CUF code.
Critical for fiscal compliance in Bolivia.

Source Files:
- xls7. Revision Satcom Vs. SIAT.xlsx

Key Validation:
- CUF (Código Único de Factura) matching
- Amount matching
- Flag invoices in one but not the other
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC02SatcomSiat(BaseConciliation):
    """
    Validates Satcom invoices exist in SIAT fiscal system.
    
    This is a critical fiscal compliance conciliation. Every invoice
    in Satcom must be validated by SIAT within 24-48 hours.
    """
    
    @property
    def id(self) -> str:
        return "LT-C02"
    
    @property
    def name(self) -> str:
        return "Satcom ↔ SIAT"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return (
            "Valida que cada factura en Satcom exista en SIAT con "
            "código CUF coincidente. Crítico para compliance fiscal."
        )
    
    @property
    def required_files(self) -> List[str]:
        return [
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls7. Revision Satcom Vs. SIAT.xlsx"
        ]
    
    @property
    def is_quick_win(self) -> bool:
        return False
    
    @property
    def estimated_savings_hours(self) -> float:
        return 33.0  # 1.5h/day × 22 days
    
    def _execute(self) -> ConciliationResult:
        """
        Execute Satcom-SIAT reconciliation using raw source files.
        
        Files:
        - Satcom: xls2. Reporte RB003 - Satcom.xlsx
        - SIAT: xls6. Reporte de Ventas SIAT.xlsx
        
        Logic:
        1. Load both files with correct headers
        2. Clean and normalize CUF and Invoice numbers
        3. Match by CUF (primary) or Invoice (secondary)
        4. Validate amounts
        5. Flag discrepancies
        """
        satcom_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls2. Reporte RB003 - Satcom.xlsx"
        )
        siat_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls6. Reporte de Ventas SIAT.xlsx"
        )
        
        # 1. Load Satcom data (xls2)
        df_satcom = load_excel_safe(str(satcom_path), sheet_name=0, header_row=0)
        if df_satcom is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar reporte Satcom (xls2)"
            )
        
        # 2. Load SIAT data (xls6)
        df_siat = load_excel_safe(str(siat_path), sheet_name=0, header_row=0)
        if df_siat is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar reporte SIAT (xls6)"
            )
        
        logger.info(f"[{self.id}] Satcom: {len(df_satcom)} rows, SIAT: {len(df_siat)} rows")
        
        # 3. Normalize data
        # Satcom columns: NUMERO_FACTURA, TOTAL_VENTA, CUF, FECHA_EMISION
        # SIAT columns: Nº DE LA FACTURA, CODIGO DE AUTORIZACIÓN, IMPORTE TOTAL DE LA VENTA, FECHA DE LA FACTURA
        
        # Satcom cleanup
        df_satcom['cuf'] = df_satcom['cuf'].astype(str).str.strip()
        df_satcom['numero_factura'] = df_satcom['numero_factura'].astype(str).str.strip()
        df_satcom['total_venta'] = pd.to_numeric(df_satcom['total_venta'], errors='coerce').fillna(0)
        
        # SIAT cleanup (using internal pandas normalization from load_excel_safe)
        # load_excel_safe returns lowercase/stripped column names
        siat_cuf_col = 'codigo de autorización'
        siat_nro_col = 'nº de la factura'
        siat_amt_col = 'importe total de la venta'
        
        df_siat[siat_cuf_col] = df_siat[siat_cuf_col].astype(str).str.strip()
        df_siat[siat_nro_col] = df_siat[siat_nro_col].astype(str).str.strip()
        df_siat[siat_amt_col] = pd.to_numeric(df_siat[siat_amt_col], errors='coerce').fillna(0)
        
        # 4. Perform Match
        # We'll do an outer join to find missing in either side
        # Key: CUF (since it's unique and specific)
        
        # Prepare data for merge
        s_match = df_satcom[['cuf', 'numero_factura', 'total_venta', 'sucursal', 'punto']].copy()
        i_match = df_siat[[siat_cuf_col, siat_nro_col, siat_amt_col, 'estado']].copy()
        
        # Merge on CUF
        merged = pd.merge(
            s_match, i_match, 
            left_on='cuf', right_on=siat_cuf_col, 
            how='outer', indicator=True
        )
        
        # 5. Analyze results
        only_in_satcom = merged[merged['_merge'] == 'left_only']
        only_in_siat = merged[merged['_merge'] == 'right_only']
        matched = merged[merged['_merge'] == 'both']
        
        # Further analyze matched for amount discrepancies
        amount_mismatch = matched[
            (matched['total_venta'] - matched[siat_amt_col]).abs() > 0.01
        ]
        
        # 6. Build alerts
        alerts = []
        
        # Alertas: Solo en Satcom (Faltan en SIAT)
        for _, row in only_in_satcom.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_SIAT",
                "factura": row['numero_factura'],
                "cuf": row['cuf'],
                "monto": row['total_venta'],
                "sucursal": row['sucursal']
            })
            
        # Alertas: Solo en SIAT (¿Duplicadas or Facturas manuales?)
        for _, row in only_in_siat.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_SATCOM",
                "factura": row[siat_nro_col],
                "cuf": row[siat_cuf_col],
                "monto": row[siat_amt_col],
                "estado_siat": row['estado']
            })
            
        # Alertas: Diferencia de montos
        for _, row in amount_mismatch.head(20).iterrows():
            alerts.append({
                "type": "AMOUNT_MISMATCH",
                "factura": row['numero_factura'],
                "satcom_monto": row['total_venta'],
                "siat_monto": row[siat_amt_col],
                "diff": row['total_venta'] - row[siat_amt_col]
            })
            
        # 7. Summary and Status
        records_flagged = len(only_in_satcom) + len(only_in_siat) + len(amount_mismatch)
        records_processed = len(df_satcom) + len(df_siat)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = "✅ Conciliación Satcom-SIAT perfecta. Todos los registros coinciden."
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ Se detectaron {records_flagged} discrepancias entre Satcom y SIAT"
            
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=len(matched) - len(amount_mismatch),
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "satcom_total_rows": len(df_satcom),
                "siat_total_rows": len(df_siat),
                "matched_rows": len(matched),
                "only_in_satcom_count": len(only_in_satcom),
                "only_in_siat_count": len(only_in_siat),
                "amount_mismatches_count": len(amount_mismatch),
                "total_satcom_amount": float(df_satcom['total_venta'].sum()),
                "total_siat_amount": float(df_siat[siat_amt_col].sum())
            }
        )

