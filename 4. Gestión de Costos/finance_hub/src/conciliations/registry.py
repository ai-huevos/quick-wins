"""
Conciliation Registry - Central catalog of all conciliation scripts.

Provides lookup and filtering capabilities for the CLI runner.
"""

from typing import Dict, List, Type, Optional

from .base import BaseConciliation

# Import Bolivia Foods conciliations
from .bolivia_foods.bf_c01_kardex_excel import BFC01KardexExcel
from .bolivia_foods.bf_c02_kardex_fisico import BFC02KardexFisico
from .bolivia_foods.bf_c03_costo_limite import BFC03CostoLimite
from .bolivia_foods.bf_c04_mermas import BFC04Mermas
from .bolivia_foods.bf_c05_refrigerios import BFC05Refrigerios
from .bolivia_foods.bf_c06_cpp_validacion import BFC06CPPValidacion
from .bolivia_foods.bf_c07_saldo_positivo import BFC07SaldoPositivo
from .bolivia_foods.bf_c08_proveedores import BFC08Proveedores

# Import Los Tajibos conciliations
from .los_tajibos.lt_c01_opera_satcom import LTC01OperaSatcom
from .los_tajibos.lt_c02_satcom_siat import LTC02SatcomSiat
from .los_tajibos.lt_c03_opera_siat import LTC03OperaSiat
from .los_tajibos.lt_c04_micros_satcom import LTC04MicrosSatcom
from .los_tajibos.lt_c05_sap_satcom import LTC05SapSatcom
from .los_tajibos.lt_c06_anuladas import LTC06Anuladas
# LT-C07 on hold - no Maitre data available
from .los_tajibos.lt_c08_libro_mayor import LTC08LibroMayor


# Master registry mapping ID -> Class
CONCILIATION_REGISTRY: Dict[str, Type[BaseConciliation]] = {
    # Bolivia Foods (8)
    "BF-C01": BFC01KardexExcel,
    "BF-C02": BFC02KardexFisico,
    "BF-C03": BFC03CostoLimite,
    "BF-C04": BFC04Mermas,
    "BF-C05": BFC05Refrigerios,
    "BF-C06": BFC06CPPValidacion,
    "BF-C07": BFC07SaldoPositivo,
    "BF-C08": BFC08Proveedores,
    
    # Los Tajibos (7 - LT-C07 on hold)
    "LT-C01": LTC01OperaSatcom,
    "LT-C02": LTC02SatcomSiat,
    "LT-C03": LTC03OperaSiat,
    "LT-C04": LTC04MicrosSatcom,
    "LT-C05": LTC05SapSatcom,
    "LT-C06": LTC06Anuladas,
    # "LT-C07": On hold - Maitre data not available
    "LT-C08": LTC08LibroMayor,
}

# Quick Wins for fast implementation
QUICK_WINS = ["BF-C03", "BF-C04", "BF-C05", "BF-C07", "LT-C06"]

# High ROI conciliations
HIGH_ROI = ["LT-C01", "LT-C02"]  # Combined ~77h/month savings


def get_conciliation(conciliation_id: str, base_path: str) -> Optional[BaseConciliation]:
    """
    Get an instantiated conciliation by ID.
    
    Args:
        conciliation_id: The conciliation ID (e.g., "BF-C04")
        base_path: Root path of the finance_hub project
        
    Returns:
        Instantiated conciliation object or None if not found
    """
    conciliation_class = CONCILIATION_REGISTRY.get(conciliation_id.upper())
    if conciliation_class:
        return conciliation_class(base_path)
    return None


def list_conciliations(
    company: Optional[str] = None,
    quick_wins_only: bool = False,
    high_roi_only: bool = False
) -> List[Dict]:
    """
    List available conciliations with optional filtering.
    
    Args:
        company: Filter by "Bolivia Foods" or "Los Tajibos"
        quick_wins_only: Only return Quick Win conciliations
        high_roi_only: Only return high ROI conciliations
        
    Returns:
        List of conciliation metadata dictionaries
    """
    results = []
    
    # Temporary base path for metadata extraction
    temp_base = "/tmp"
    
    for conciliation_id, conciliation_class in CONCILIATION_REGISTRY.items():
        # Apply filters
        if quick_wins_only and conciliation_id not in QUICK_WINS:
            continue
        if high_roi_only and conciliation_id not in HIGH_ROI:
            continue
        
        # Get metadata
        try:
            instance = conciliation_class(temp_base)
            
            if company and instance.company.lower() != company.lower():
                continue
            
            results.append({
                "id": conciliation_id,
                "name": instance.name,
                "company": instance.company,
                "description": instance.description,
                "is_quick_win": instance.is_quick_win,
                "estimated_savings_hours": instance.estimated_savings_hours,
                "required_files_count": len(instance.required_files)
            })
        except Exception:
            # Skip if can't instantiate for metadata
            results.append({
                "id": conciliation_id,
                "name": conciliation_class.__name__,
                "error": "Could not extract metadata"
            })
    
    return results


def get_all_ids() -> List[str]:
    """Get list of all conciliation IDs."""
    return list(CONCILIATION_REGISTRY.keys())


def get_quick_win_ids() -> List[str]:
    """Get list of Quick Win conciliation IDs."""
    return QUICK_WINS.copy()


def get_high_roi_ids() -> List[str]:
    """Get list of high ROI conciliation IDs."""
    return HIGH_ROI.copy()


def get_ids_by_company(company: str) -> List[str]:
    """Get conciliation IDs for a specific company."""
    temp_base = "/tmp"
    ids = []
    
    for conciliation_id, conciliation_class in CONCILIATION_REGISTRY.items():
        try:
            instance = conciliation_class(temp_base)
            if instance.company.lower() == company.lower():
                ids.append(conciliation_id)
        except Exception:
            continue
    
    return ids
