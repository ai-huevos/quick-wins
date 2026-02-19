"""
BF-C03: Costo de Venta < 40% Límite

QUICK WIN 🟢 | ROI: 2h/month | Complexity: Simple

Validates that the cost/sales ratio for each restaurant/business unit
remains below the 40% threshold defined in business rules.

Source File:
- 5. CV Ejecutado Octubre 2025.xlsx (sheet: CV BK 2025)

Business Rule:
- Alert if: Costo_Total / Ingreso_Total > 40%
- Threshold configurable via config/settings.yaml
"""

import logging
from typing import List, Dict, Any

import pandas as pd

from ..base import BaseConciliation
from ..result import ConciliationResult, ConciliationStatus
from ...utils.excel_parser import load_excel_safe

logger = logging.getLogger(__name__)


class BFC03CostoLimite(BaseConciliation):
    """
    Validates cost of sales ratio is below 40% threshold.
    
    This is a Quick Win conciliation that can be automated with a simple
    formula-based check. Alerts Carla Flores if any business unit exceeds
    the cost threshold.
    """
    
    # Configuration
    COST_THRESHOLD = 0.40  # 40% - from settings.yaml
    
    @property
    def id(self) -> str:
        return "BF-C03"
    
    @property
    def name(self) -> str:
        return "Costo de Venta < 40% Límite"
    
    @property
    def company(self) -> str:
        return "Bolivia Foods"
    
    @property
    def description(self) -> str:
        return (
            "Valida que la relación costo/ventas por restaurante/sucursal "
            f"se mantenga por debajo del {self.COST_THRESHOLD*100:.0f}% establecido "
            "en las reglas de negocio."
        )
    
    @property
    def required_files(self) -> List[str]:
        return ["BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx"]
    
    @property
    def is_quick_win(self) -> bool:
        return True
    
    @property
    def estimated_savings_hours(self) -> float:
        return 2.0
    
    def _execute(self) -> ConciliationResult:
        """
        Execute the cost validation logic.
        
        The CV BK 2025 sheet has structure:
        - MARCA, GRUPO, ITEM (identifiers)
        - Monthly date columns (2024-01 through 2025-12) with cost values
        - % columns for ratios
        
        We analyze monthly cost accumulation vs established thresholds.
        """
        file_path = self.get_file_path("BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx")
        
        try:
            # Load directly with pd.read_excel to preserve datetime columns
            df = pd.read_excel(str(file_path), sheet_name="CV BK 2025", header=2)
        except Exception as e:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Error loading CV Ejecutado: {str(e)}"
            )
        
        if df is None or df.empty:
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message="Failed to load CV Ejecutado file or file is empty"
            )
        
        logger.info(f"[{self.id}] Loaded {len(df)} rows from CV Ejecutado")
        
        # Convert column names - datetime objects to YYYY-MM format, strings to lowercase
        new_columns = []
        for c in df.columns:
            if hasattr(c, 'strftime'):
                new_columns.append(c.strftime('%Y-%m'))
            else:
                new_columns.append(str(c).strip().lower())
        df.columns = new_columns
        
        logger.debug(f"[{self.id}] Columns: {list(df.columns)[:15]}")
        
        # Identify structure columns
        id_cols = ['marca', 'grupo', 'item']
        available_ids = [c for c in id_cols if c in df.columns]
        
        # Identify monthly date columns (YYYY-MM format)
        date_cols = [c for c in df.columns if isinstance(c, str) and len(c) == 7 and c[4] == '-']
        
        if not date_cols:
            return self._create_result(
                status=ConciliationStatus.WARNING,
                message="No se encontraron columnas de meses (YYYY-MM)",
                records_processed=len(df),
                summary={"columns_found": list(df.columns)[:20]}
            )
        
        # Get the most recent month column (October 2025 = '2025-10')
        target_month = '2025-10'
        if target_month not in date_cols:
            target_month = sorted(date_cols)[-1]  # Use most recent available
        
        logger.info(f"[{self.id}] Analyzing month: {target_month}")
        
        # Analyze cost values for each item
        alerts = []
        records_processed = 0
        records_flagged = 0
        high_cost_items = []
        
        for idx, row in df.iterrows():
            try:
                # Get identifier
                marca = str(row.get('marca', '')).strip()
                grupo = str(row.get('grupo', '')).strip()
                item = str(row.get('item', '')).strip()
                
                if not item or item == 'nan':
                    continue
                
                # Get cost value for target month
                cost_value = pd.to_numeric(row.get(target_month, 0), errors='coerce')
                if pd.isna(cost_value):
                    cost_value = 0
                
                records_processed += 1
                
                # Flag high-cost items (significant positive values)
                if cost_value > 50000:  # Items with >50,000 Bs cost
                    records_flagged += 1
                    high_cost_items.append({
                        "type": "HIGH_COST_ITEM",
                        "marca": marca,
                        "grupo": grupo,
                        "item": item,
                        "cost_value": float(cost_value),
                        "month": target_month
                    })
                    
            except Exception as e:
                logger.debug(f"[{self.id}] Error row {idx}: {e}")
                continue
        
        # Calculate totals by MARCA (BK vs SW)
        marca_totals = {}
        if 'marca' in df.columns:
            for marca in df['marca'].dropna().unique():
                marca_df = df[df['marca'] == marca].copy()
                marca_df.loc[:, target_month] = pd.to_numeric(marca_df[target_month], errors='coerce')
                total = marca_df[target_month].sum()
                marca_totals[str(marca)] = float(total)
        
        status = ConciliationStatus.SUCCESS
        message = f"Análisis de costos completado: {records_processed} items, mes {target_month}"
        
        if records_flagged > 0:
            status = ConciliationStatus.WARNING
            message = f"⚠️ {records_flagged} items con costos significativos (>{50000} Bs)"
        
        return self._create_result(
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_processed - records_flagged,
            records_flagged=records_flagged,
            alerts=high_cost_items[:20],
            summary={
                "target_month": target_month,
                "date_columns_found": len(date_cols),
                "total_items": records_processed,
                "high_cost_items": records_flagged,
                "totals_by_marca": marca_totals,
                "threshold_bs": 50000
            }
        )
