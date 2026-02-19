"""
Los Tajibos Conciliations Package

Contains 8 conciliation scripts:
- LT-C01: Opera D110 ↔ Satcom RB003 (High ROI ⭐)
- LT-C02: Satcom ↔ SIAT (High ROI ⭐)
- LT-C03: Opera ↔ SIAT
- LT-C04: Micros ↔ Satcom
- LT-C05: SAP Costos ↔ Satcom Ventas
- LT-C06: Facturas Anuladas (Quick Win)
- LT-C07: Maitre ↔ Operación (ON HOLD - Missing data)
- LT-C08: Libro Mayor Consolidación
"""

from .lt_c01_opera_satcom import LTC01OperaSatcom
from .lt_c02_satcom_siat import LTC02SatcomSiat
from .lt_c03_opera_siat import LTC03OperaSiat
from .lt_c04_micros_satcom import LTC04MicrosSatcom
from .lt_c05_sap_satcom import LTC05SapSatcom
from .lt_c06_anuladas import LTC06Anuladas
# LT-C07 on hold until Maitre data available
from .lt_c08_libro_mayor import LTC08LibroMayor

__all__ = [
    'LTC01OperaSatcom',
    'LTC02SatcomSiat',
    'LTC03OperaSiat',
    'LTC04MicrosSatcom',
    'LTC05SapSatcom',
    'LTC06Anuladas',
    'LTC08LibroMayor'
]

# Quick Wins for easy identification
QUICK_WINS = ['LT-C06']

# High ROI conciliations
HIGH_ROI = ['LT-C01', 'LT-C02']
