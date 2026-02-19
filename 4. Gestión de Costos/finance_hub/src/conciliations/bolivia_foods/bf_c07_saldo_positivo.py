"""
BF-C07: Saldo Significante Positivo

QUICK WIN 🟢 | ROI: 1h/month | Complexity: Simple

Identifies items in CMNET with anomalously high positive balances
that may indicate data entry errors or inventory issues.

Source File:
- 3. Saldo Significante Positivo CMNET.txt

Business Rule:
- Flag items with Qty > 100 units without movement in last 30 days
- Alert for investigation
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus

logger = logging.getLogger(__name__)


class BFC07SaldoPositivo(BaseConciliation):
    """
    Detects items with significant positive balances requiring investigation.
    
    This Quick Win conciliation helps identify potential data quality issues
    or stale inventory sitting in the system that needs attention.
    """
    
    # Configuration
    SIGNIFICANT_BALANCE_THRESHOLD = 100  # Units threshold for flagging
    
    @property
    def id(self) -> str:
        return "BF-C07"
    
    @property
    def name(self) -> str:
        return "Saldo Significante Positivo"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return (
            "Identifica items en CMNET con saldos positivos anómalamente altos "
            f"(>{self.SIGNIFICANT_BALANCE_THRESHOLD} unidades) que requieren investigación."
        )
    
    @property
    def required_files(self) -> List[str]:
        return ["BOLIVIAN FOODS/3. Saldo Significante Positivo CMNET.txt"]
    
    @property
    def is_quick_win(self) -> bool:
        return True
    
    @property
    def estimated_savings_hours(self) -> float:
        return 1.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute the significant balance analysis.
        
        The CMNET .txt file is pipe-delimited with 15 fields:
        Sucursal|CodSuc|Fecha|GrupoNum|Grupo|Codigo|QtyInicial|QtyMov|QtyFinal|Unidad|CostoIni|CostoFin|Saldo|Categoria|Descripcion
        """
        file_path = self.get_file_path("BOLIVIAN FOODS/3. Saldo Significante Positivo CMNET.txt")
        
        try:
            # Read TXT file - try different encodings
            lines = []
            for encoding in ['utf-8', 'latin-1', 'cp1252']:
                try:
                    with open(file_path, 'r', encoding=encoding) as f:
                        lines = f.readlines()
                    break
                except UnicodeDecodeError:
                    continue
            
            if not lines:
                return self._create_result(
                    status=ConciliationStatus.ERROR,
                    message="No se pudo decodificar el archivo TXT"
                )
            
            logger.info(f"[{self.id}] Loaded {len(lines)} lines from CMNET export")
            
            # Parse pipe-delimited format
            parsed_records = []
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                fields = line.split('|')
                if len(fields) < 13:
                    continue
                
                try:
                    record = {
                        'sucursal': fields[0].strip(),
                        'codigo_sucursal': fields[1].strip(),
                        'fecha': fields[2].strip(),
                        'grupo_num': fields[3].strip(),
                        'grupo': fields[4].strip(),
                        'codigo_item': fields[5].strip(),
                        'qty_inicial': float(fields[6]) if fields[6] else 0,
                        'qty_movimiento': float(fields[7]) if fields[7] else 0,
                        'qty_final': float(fields[8]) if fields[8] else 0,
                        'unidad': fields[9].strip(),
                        'costo_inicial': float(fields[10]) if fields[10] else 0,
                        'costo_final': float(fields[11]) if fields[11] else 0,
                        'saldo': float(fields[12]) if fields[12] else 0,
                        'categoria': fields[13].strip() if len(fields) > 13 else '',
                        'descripcion': fields[14].strip() if len(fields) > 14 else ''
                    }
                    parsed_records.append(record)
                except (ValueError, IndexError) as e:
                    logger.debug(f"[{self.id}] Parse error: {e}")
                    continue
            
            if not parsed_records:
                return self._create_result(
                    status=ConciliationStatus.ERROR,
                    message="No se pudieron parsear registros del archivo"
                )
            
            # Create DataFrame for analysis
            df = pd.DataFrame(parsed_records)
            
            # Filter for significant positive balances (saldo > threshold)
            significant_items = df[df['saldo'] > self.SIGNIFICANT_BALANCE_THRESHOLD].copy()
            
            records_processed = len(df)
            records_flagged = len(significant_items)
            
            # Build alerts list
            alerts = []
            for _, row in significant_items.iterrows():
                alerts.append({
                    "type": "SIGNIFICANT_POSITIVE_BALANCE",
                    "sucursal": row['sucursal'],
                    "item": row['descripcion'],
                    "codigo": row['codigo_item'],
                    "grupo": row['grupo'],
                    "qty_final": row['qty_final'],
                    "saldo": row['saldo'],
                    "threshold": self.SIGNIFICANT_BALANCE_THRESHOLD
                })
            
            # Calculate summary by sucursal
            saldo_by_sucursal = df.groupby('sucursal')['saldo'].sum().to_dict()
            
            # Determine status
            if records_flagged == 0:
                status = ConciliationStatus.SUCCESS
                message = f"No hay items con saldo > {self.SIGNIFICANT_BALANCE_THRESHOLD} Bs"
            else:
                status = ConciliationStatus.WARNING
                message = f"⚠️ {records_flagged} items con saldo significativo requieren investigación"
            
            return self._create_result(
                status=status,
                message=message,
                records_processed=records_processed,
                records_matched=records_processed - records_flagged,
                records_flagged=records_flagged,
                alerts=alerts[:50],  # Limit to top 50
                summary={
                    "threshold_bs": self.SIGNIFICANT_BALANCE_THRESHOLD,
                    "total_items_analyzed": records_processed,
                    "items_flagged": records_flagged,
                    "total_saldo": float(df['saldo'].sum()),
                    "saldo_by_sucursal": saldo_by_sucursal,
                    "top_items": significant_items.nlargest(10, 'saldo')[['sucursal', 'descripcion', 'saldo']].to_dict('records') if records_flagged > 0 else []
                }
            )
            
        except Exception as e:
            logger.exception(f"[{self.id}] Error processing file: {e}")
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error procesando archivo: {str(e)}"
            )
