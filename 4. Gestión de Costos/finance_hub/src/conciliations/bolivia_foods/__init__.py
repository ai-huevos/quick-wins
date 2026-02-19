"""
Bolivia Foods Conciliations Package

Contains 8 conciliation scripts:
- BF-C01: Kardex → Excel
- BF-C02: Kardex ↔ Inventario Físico
- BF-C03: Costo < 40% (Quick Win)
- BF-C04: Alertas Merma (Quick Win)
- BF-C05: Alertas Refrigerios (Quick Win)
- BF-C06: CPP Validación
- BF-C07: Saldo Significante Positivo (Quick Win)
- BF-C08: Proveedores ↔ Kardex
"""

from .bf_c01_kardex_excel import BFC01KardexExcel
from .bf_c02_kardex_fisico import BFC02KardexFisico
from .bf_c03_costo_limite import BFC03CostoLimite
from .bf_c04_mermas import BFC04Mermas
from .bf_c05_refrigerios import BFC05Refrigerios
from .bf_c06_cpp_validacion import BFC06CPPValidacion
from .bf_c07_saldo_positivo import BFC07SaldoPositivo
from .bf_c08_proveedores import BFC08Proveedores

__all__ = [
    'BFC01KardexExcel',
    'BFC02KardexFisico',
    'BFC03CostoLimite',
    'BFC04Mermas',
    'BFC05Refrigerios',
    'BFC06CPPValidacion',
    'BFC07SaldoPositivo',
    'BFC08Proveedores'
]

# Quick Wins for easy identification
QUICK_WINS = ['BF-C03', 'BF-C04', 'BF-C05', 'BF-C07']
