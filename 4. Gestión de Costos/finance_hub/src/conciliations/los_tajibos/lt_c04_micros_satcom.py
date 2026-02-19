"""
LT-C04: Micros ↔ Satcom

MEDIUM 🟡 | ROI: 5h/month | Complexity: Medium

Reconciles Micros POS transactions with Satcom billing system.

Source File:
- xls5. Conciliacion Micros-Simphony.xlsx
"""

import logging
from typing import List

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class LTC04MicrosSatcom(BaseConciliation):
    """
    Reconciles Micros Simphony POS with Satcom.
    """
    
    @property
    def id(self) -> str:
        return "LT-C04"
    
    @property
    def name(self) -> str:
        return "Micros ↔ Satcom"
    
    @property
    def company(self) -> str:
        return "Los Tajibos"
    
    @property
    def description(self) -> str:
        return "Concilia transacciones POS de Micros Simphony con Satcom."
    
    @property
    def required_files(self) -> List[str]:
        return [
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls5. Conciliacion Micros-Simphony.xlsx"
        ]
    
    @property
    def estimated_savings_hours(self) -> float:
        return 5.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute Micros-Satcom reconciliation.
        
        Files:
        - Micros: xls5 'Hoja de Trabajo' with Número de ticket, Factura, Importe de pago
        - Satcom: xls2 with numero_factura, total_venta
        
        Logic:
        1. Load Micros transactions from 'Hoja de Trabajo' sheet
        2. Load Satcom invoices (xls2)
        3. Match by Factura number
        4. Flag: Missing in Satcom (POS sales not billed), Amount differences
        """
        micros_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls5. Conciliacion Micros-Simphony.xlsx"
        )
        satcom_path = self.get_file_path(
            "LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/xls2. Reporte RB003 - Satcom.xlsx"
        )
        
        try:
            # 1. Load Micros data from 'Hoja de Trabajo' sheet
            df_micros = pd.read_excel(str(micros_path), sheet_name='Hoja de Trabajo')
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error cargando Micros (xls5): {e}"
            )
        
        # 2. Load Satcom data
        df_satcom = load_excel_safe(str(satcom_path), sheet_name=0, header_row=0)
        if df_satcom is None:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Error cargando Satcom (xls2)"
            )
        
        logger.info(f"[{self.id}] Micros: {len(df_micros)} rows, Satcom: {len(df_satcom)} rows")
        
        # 3. Normalize Micros
        # Columns: Número de ticket, Factura, Importe de pago, Punto, Sucursal
        df_micros['factura'] = df_micros['Factura'].astype(str).str.strip().str.replace(r'\.0$', '', regex=True)
        df_micros['ticket'] = df_micros['Número de ticket'].astype(str).str.strip()
        df_micros['amount'] = pd.to_numeric(df_micros['Importe de pago'], errors='coerce').fillna(0)
        df_micros['punto'] = df_micros['Punto'].astype(str).str.strip()
        
        # Filter out tickets without factura (un-billed items)
        micros_billed = df_micros[df_micros['factura'].notna() & (df_micros['factura'] != '') & (df_micros['factura'] != 'nan')].copy()
        micros_unbilled = df_micros[~df_micros.index.isin(micros_billed.index)]
        
        # 4. Normalize Satcom
        df_satcom['numero_factura'] = df_satcom['numero_factura'].astype(str).str.strip()
        df_satcom['amount'] = pd.to_numeric(df_satcom['total_venta'], errors='coerce').fillna(0)
        
        # 5. Merge on factura number
        merged = pd.merge(
            micros_billed[['factura', 'ticket', 'amount', 'punto']],
            df_satcom[['numero_factura', 'amount', 'nombre_punto', 'razon_social']],
            left_on='factura', right_on='numero_factura',
            how='outer', indicator=True,
            suffixes=('_micros', '_satcom')
        )
        
        # 6. Analyze discrepancies
        only_in_micros = merged[merged['_merge'] == 'left_only']
        only_in_satcom = merged[merged['_merge'] == 'right_only']
        matched = merged[merged['_merge'] == 'both']
        
        # Amount mismatches
        amount_mismatch = matched[
            (matched['amount_micros'] - matched['amount_satcom']).abs() > 0.01
        ]
        
        # 7. Build alerts
        alerts = []
        
        # POS sales not in Satcom (critical - unbilled revenue)
        for _, row in only_in_micros.head(20).iterrows():
            alerts.append({
                "type": "MISSING_IN_SATCOM",
                "factura": row['factura'],
                "ticket": row['ticket'],
                "punto": row['punto'],
                "monto_micros": row['amount_micros']
            })
        
        # Satcom invoices not in Micros (possible manual entries)
        for _, row in only_in_satcom.head(10).iterrows():
            alerts.append({
                "type": "MISSING_IN_MICROS",
                "factura": row['numero_factura'],
                "cliente": row['razon_social'],
                "punto": row['nombre_punto'],
                "monto_satcom": row['amount_satcom']
            })
        
        # Amount differences
        for _, row in amount_mismatch.head(10).iterrows():
            alerts.append({
                "type": "AMOUNT_MISMATCH",
                "factura": row['factura'],
                "micros": row['amount_micros'],
                "satcom": row['amount_satcom'],
                "diff": row['amount_micros'] - row['amount_satcom']
            })
        
        # Unbilled tickets (no factura assigned yet)
        if len(micros_unbilled) > 0:
            alerts.append({
                "type": "UNBILLED_TICKETS",
                "count": len(micros_unbilled),
                "total_amount": float(micros_unbilled['amount'].sum())
            })
        
        # 8. Summary and status
        records_flagged = len(only_in_micros) + len(only_in_satcom) + len(amount_mismatch)
        records_matched = len(matched) - len(amount_mismatch)
        records_processed = len(micros_billed) + len(df_satcom)
        
        if records_flagged == 0:
            status = ConciliationStatus.SUCCESS
            message = f"✅ Conciliación Micros-Satcom perfecta: {records_matched} facturas verificadas."
        else:
            status = ConciliationStatus.FAILURE
            message = f"⚠️ Se detectaron {records_flagged} diferencias entre Micros y Satcom"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts,
            summary={
                "micros_tickets_total": len(df_micros),
                "micros_billed": len(micros_billed),
                "micros_unbilled": len(micros_unbilled),
                "satcom_invoices": len(df_satcom),
                "matched": len(matched),
                "missing_in_satcom": len(only_in_micros),
                "missing_in_micros": len(only_in_satcom),
                "amount_mismatches": len(amount_mismatch),
                "total_micros_amount": float(micros_billed['amount'].sum()),
                "total_satcom_amount": float(df_satcom['amount'].sum())
            }
        )

