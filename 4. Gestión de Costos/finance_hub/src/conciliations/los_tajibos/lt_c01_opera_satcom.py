"""
LT-C01: Opera D110 ↔ Satcom RB003

HIGH ROI ⭐ | ROI: 44h/month | Complexity: Complex

Matches Opera hotel sales (D110) with Satcom POS transactions (RB003).
This is the highest-impact conciliation for Los Tajibos.

Source Files:
- xls1. Reporte D110 - Opera.mht (260MB - large file)
- xls2. Reporte RB003 - Satcom.xlsx

Key Matching Logic:
- Normalize folio formats (Opera: FOLIO_TYPE+BILL_NO, Satcom: CODIGO_TIPO_DOCUMENTO+NUM)
- Match by Folio + Fecha + Monto
- Flag: Missing in either, Amount mismatches, Date shifts
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC01OperaSatcom(BaseConciliation):
    """
    Reconciles Opera hotel sales with Satcom POS transactions.
    
    This is the highest-ROI conciliation, currently taking Pamela Mejía
    2 hours daily (44h/month). Key challenges:
    - Different folio formats between systems
    - Date shifts (23:59 vs 00:01 next day)
    - Missing integration between systems
    """
    
    @property
    def id(self) -> str:
        return "LT-C01"
    
    @property
    def name(self) -> str:
        return "Opera D110 ↔ Satcom RB003"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return (
            "Concilia ventas hoteleras de Opera (D110) con transacciones POS "
            "de Satcom (RB003). Identifica folios faltantes y diferencias de montos."
        )
    
    @property
    def required_files(self) -> List[str]:
        return [
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls2. Reporte RB003 - Satcom.xlsx"
        ]
        # Note: xls1 is .mht format (260MB) - would need special handling
    
    @property
    def is_quick_win(self) -> bool:
        return False
    
    @property
    def estimated_savings_hours(self) -> float:
        return 44.0  # 2h/day × 22 days
    
    def _execute(self) -> ConciliationResult:
        """
        Execute Opera-Satcom reconciliation.
        
        Satcom RB003 columns (from file inspection):
        - Num, IdEmisor, SUCURSAL, NOMBRE_SUCURSAL, PUNTO, NOMBRE_PUNTO
        - CODIGO_TIPO_DOCUMENTO, TIPO_DOCUMENTO, Estado, Estado1
        - FECHA_EMISION, HORA_EMISION
        - NUMERO_FACTURA, TOTAL_VENTA
        - TIPO_PAGO, DESCRIPCION_TIPO_PAGO, NUMERO_CAJA, CAJERO
        - CUF, CUIS, COMPROBANTE
        
        Current limitation: xls1 is .mht format which requires special parsing.
        For Phase 1, we analyze Satcom structure fully.
        """
        satcom_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls2. Reporte RB003 - Satcom.xlsx"
        )
        
        # Load Satcom RB003
        df_satcom = load_excel_safe(str(satcom_path), sheet_name=0, header_row=0)
        
        if df_satcom is None or df_satcom.empty:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="No se pudo cargar reporte Satcom (xls2) o está vacío"
            )
            
        # 1. Load Opera data (xls3)
        # Using sheet 'd110' which contains the detail report
        opera_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls3. Conciliacion Opera.xlsx"
        )
        try:
            df_opera = pd.read_excel(str(opera_path), sheet_name='d110')
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error cargando reporte Opera (xls3): {e}"
            )
            
        if df_opera is None or df_opera.empty:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Reporte Opera (xls3) está vacío o no se pudo cargar"
            )
            
        logger.info(f"[{self.id}] Opera rows: {len(df_opera)}, Satcom rows: {len(df_satcom)}")
        
        # 3. Clean and Normalize Opera
        # FISCAL_BILL_NO format: "0-1-20351" -> we need "20351"
        df_opera['clean_id'] = df_opera['FISCAL_BILL_NO'].astype(str).str.split('-').str[-1].str.strip()
        
        # Group by bill since d110 is transactional (multiple items per bill)
        opera_bills = df_opera.drop_duplicates(subset=['clean_id']).copy()
        opera_bills['amount'] = pd.to_numeric(opera_bills['SUMFT_CREDITPERBILL_NO'], errors='coerce').fillna(0)
        
        # 4. Clean and Normalize Satcom
        df_satcom['numero_factura'] = df_satcom['numero_factura'].astype(str).str.strip()
        df_satcom['amount'] = pd.to_numeric(df_satcom['total_venta'], errors='coerce').fillna(0)
        
        # 5. Perform Match
        # We join Opera Bills with Satcom
        merged = pd.merge(
            opera_bills[['clean_id', 'amount', 'DISPLAY_NAME', 'BILL_NO']], 
            df_satcom[['numero_factura', 'amount', 'razon_social', 'nombre_sucursal', 'nombre_punto']], 
            left_on='clean_id', right_on='numero_factura', 
            how='outer', indicator=True,
            suffixes=('_opera', '_satcom')
        )
        
        # 6. Analyze Discrepancies
        only_in_opera = merged[merged['_merge'] == 'left_only']
        only_in_satcom = merged[merged['_merge'] == 'right_only']
        matched = merged[merged['_merge'] == 'both']
        
        # Filter for amount mismatches
        amount_mismatch = matched[
            (matched['amount_opera'] - matched['amount_satcom']).abs() > 0.01
        ]
        
        # 7. Build Alerts
        alerts = []
        
        # Missing in Satcom (only in Opera)
        for _, row in only_in_opera.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_SATCOM",
                "id": row['clean_id'],
                "cliente": row['DISPLAY_NAME'],
                "monto_opera": row['amount_opera']
            })
            
        # Missing in Opera (only in Satcom - unusual)
        for _, row in only_in_satcom.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_OPERA",
                "id": row['numero_factura'],
                "cliente": row['razon_social'],
                "monto_satcom": row['amount_satcom'],
                "punto": row['nombre_punto']
            })
            
        # Amount differences
        for _, row in amount_mismatch.head(20).iterrows():
            alerts.append({
                "type": "AMOUNT_DIFF",
                "id": row['clean_id'],
                "opera": row['amount_opera'],
                "satcom": row['amount_satcom'],
                "diff": row['amount_opera'] - row['amount_satcom']
            })
            
        records_flagged = len(only_in_opera) + len(only_in_satcom) + len(amount_mismatch)
        records_matched = len(matched) - len(amount_mismatch)
        records_processed = len(opera_bills) + len(df_satcom)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"✅ Conciliación perfecta entre Opera y Satcom: {records_matched} facturas verificadas."
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ Se detectaron {records_flagged} diferencias entre Opera y Satcom"
            
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "opera_bills": len(opera_bills),
                "satcom_invoices": len(df_satcom),
                "matched": len(matched),
                "missing_in_satcom": len(only_in_opera),
                "missing_in_opera": len(only_in_satcom),
                "amount_mismatches": len(amount_mismatch),
                "total_opera_amount": float(opera_bills['amount'].sum()),
                "total_satcom_amount": float(df_satcom['amount'].sum())
            }
        )
