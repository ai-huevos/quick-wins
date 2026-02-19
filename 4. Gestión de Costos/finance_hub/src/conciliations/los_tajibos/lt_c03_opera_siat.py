"""
LT-C03: Opera ↔ SIAT

COMPLEX 🔴 | ROI: 25-30h/month | Complexity: Complex

Cross-references Opera hotel sales with SIAT fiscal records.
Validates fiscal compliance for hotel/tourism transactions.

Source Files:
- xls3. Conciliacion Opera.xlsx
- xls6. Reporte de Ventas SIAT.xlsx
"""

import logging
from typing import List

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC03OperaSiat(BaseConciliation):
    """
    Validates Opera hotel transactions against SIAT fiscal records.
    """
    
    @property
    def id(self) -> str:
        return "LT-C03"
    
    @property
    def name(self) -> str:
        return "Opera ↔ SIAT"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return "Cruza ventas hoteleras de Opera con registros fiscales SIAT."
    
    @property
    def required_files(self) -> List[str]:
        return [
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls3. Conciliacion Opera.xlsx",
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls6. Reporte de Ventas SIAT.xlsx"
        ]
    
    @property
    def estimated_savings_hours(self) -> float:
        return 25.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute Opera-SIAT reconciliation using raw source files.
        
        Files:
        - Opera: xls3 sheet 'd110' with FISCAL_BILL_NO (e.g., "0-1-20351")
        - SIAT: xls6 with 'nº de la factura' and 'importe total de la venta'
        
        Logic:
        1. Load Opera d110 and extract clean_id from FISCAL_BILL_NO
        2. Load SIAT and normalize invoice numbers
        3. pd.merge (outer join) on invoice number
        4. Flag: Missing A, Missing B, Amount mismatches
        """
        opera_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls3. Conciliacion Opera.xlsx"
        )
        siat_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls6. Reporte de Ventas SIAT.xlsx"
        )
        
        # 1. Load Opera data from d110 sheet
        try:
            df_opera = pd.read_excel(str(opera_path), sheet_name='d110')
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error cargando Opera (xls3 d110): {e}"
            )
        
        # 2. Load SIAT data
        df_siat = load_excel_safe(str(siat_path), sheet_name=0, header_row=0)
        if df_siat is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Error cargando SIAT (xls6)"
            )
        
        logger.info(f"[{self.id}] Opera: {len(df_opera)} rows, SIAT: {len(df_siat)} rows")
        
        # 3. Normalize Opera
        # FISCAL_BILL_NO format: "0-1-20351" -> extract "20351"
        df_opera['clean_id'] = df_opera['FISCAL_BILL_NO'].astype(str).str.split('-').str[-1].str.strip()
        
        # Deduplicate by bill (d110 has multiple transactions per bill)
        opera_bills = df_opera.drop_duplicates(subset=['clean_id']).copy()
        opera_bills['amount'] = pd.to_numeric(opera_bills['SUMFT_CREDITPERBILL_NO'], errors='coerce').fillna(0)
        
        # 4. Normalize SIAT
        siat_nro_col = 'nº de la factura'
        siat_amt_col = 'importe total de la venta'
        
        df_siat['nro_factura'] = df_siat[siat_nro_col].astype(str).str.strip()
        df_siat['amount'] = pd.to_numeric(df_siat[siat_amt_col], errors='coerce').fillna(0)
        
        # 5. Merge on invoice number
        merged = pd.merge(
            opera_bills[['clean_id', 'amount', 'DISPLAY_NAME', 'BILL_NO']],
            df_siat[['nro_factura', 'amount', 'nombre o razon social', 'estado']],
            left_on='clean_id', right_on='nro_factura',
            how='outer', indicator=True,
            suffixes=('_opera', '_siat')
        )
        
        # 6. Analyze discrepancies
        only_in_opera = merged[merged['_merge'] == 'left_only']
        only_in_siat = merged[merged['_merge'] == 'right_only']
        matched = merged[merged['_merge'] == 'both']
        
        # Amount mismatches (>0.01 Bs difference)
        amount_mismatch = matched[
            (matched['amount_opera'] - matched['amount_siat']).abs() > 0.01
        ]
        
        # 7. Build alerts
        alerts = []
        
        for _, row in only_in_opera.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_SIAT",
                "factura": row['clean_id'],
                "cliente": row['DISPLAY_NAME'],
                "monto_opera": row['amount_opera']
            })
        
        for _, row in only_in_siat.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_OPERA",
                "factura": row['nro_factura'],
                "cliente": row['nombre o razon social'],
                "monto_siat": row['amount_siat'],
                "estado_siat": row['estado']
            })
        
        for _, row in amount_mismatch.head(20).iterrows():
            alerts.append({
                "type": "AMOUNT_MISMATCH",
                "factura": row['clean_id'],
                "opera": row['amount_opera'],
                "siat": row['amount_siat'],
                "diff": row['amount_opera'] - row['amount_siat']
            })
        
        # 8. Summary and status
        records_flagged = len(only_in_opera) + len(only_in_siat) + len(amount_mismatch)
        records_matched = len(matched) - len(amount_mismatch)
        records_processed = len(opera_bills) + len(df_siat)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"✅ Conciliación Opera-SIAT perfecta: {records_matched} facturas verificadas."
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ Se detectaron {records_flagged} diferencias entre Opera y SIAT"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "opera_bills": len(opera_bills),
                "siat_invoices": len(df_siat),
                "matched": len(matched),
                "missing_in_siat": len(only_in_opera),
                "missing_in_opera": len(only_in_siat),
                "amount_mismatches": len(amount_mismatch),
                "total_opera_amount": float(opera_bills['amount'].sum()),
                "total_siat_amount": float(df_siat['amount'].sum())
            }
        )
