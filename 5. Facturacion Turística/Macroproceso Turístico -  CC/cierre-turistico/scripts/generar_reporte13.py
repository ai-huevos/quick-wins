#!/usr/bin/env python3
"""
Genera el Reporte 13 consolidado para cierre turístico.

Combina información de múltiples fuentes (P112, D110, AD154) para crear
el archivo final requerido por SIAT con el formato estándar.

Uso:
    python generar_reporte13.py <cruce_resultado.csv> <ad154.csv> <output.xlsx>

Ejemplo:
    python generar_reporte13.py cruce_resultado.csv AD154.csv Reporte13_Nov2025.xlsx
"""

import pandas as pd
import sys
from datetime import datetime
from pathlib import Path

# Columnas del reporte final (formato SIAT)
COLUMNAS_REPORTE13 = [
    'CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED',
    'NACIONALIDAD',
    'FECHA DE INGRESO',
    'FECHA DE SALIDA',
    'NUMERO DE FACTURA',
    'CUF O NRO DE AUTORIZACION',
    'OBSERVACION',
    'JUSTIFICACION',
    'NIT O CI DEL BENEFICIARIO',
    'Nro. DE ROOM',
    'NOMBRE DEL HUESPED'
]

def normalizar_fecha_output(fecha_str):
    """Convierte fecha a formato datetime para Excel"""
    if pd.isna(fecha_str):
        return None
    try:
        # Intentar parsear ISO
        if 'T' in str(fecha_str):
            return pd.to_datetime(fecha_str.split('T')[0])
        return pd.to_datetime(fecha_str)
    except:
        return None

def main():
    if len(sys.argv) < 4:
        print("Uso: python generar_reporte13.py <cruce.csv> <ad154.csv> <output.xlsx>")
        sys.exit(1)

    cruce_path = sys.argv[1]
    ad154_path = sys.argv[2]
    output_path = sys.argv[3]

    print(f"📂 Cargando cruce P112-D110: {cruce_path}")
    cruce = pd.read_csv(cruce_path, encoding='utf-8-sig')
    print(f"   → {len(cruce)} registros")

    print(f"📂 Cargando AD154 (billing): {ad154_path}")
    ad154 = pd.read_csv(ad154_path, encoding='latin1')
    print(f"   → {len(ad154)} transacciones")

    # Obtener facturas fiscales únicas por Room
    # Renombrar columna BillNo si tiene BOM
    ad154.columns = [c.replace('\ufeff', '') for c in ad154.columns]

    facturas = ad154[ad154['FiscalBillNo'].notna()].groupby('Room').agg({
        'FiscalBillNo': 'first',
        'BillNo': 'first'
    }).reset_index()
    facturas['Room'] = facturas['Room'].astype(str).str.split('.').str[0]

    print(f"   → {len(facturas)} habitaciones con factura fiscal")

    # Preparar cruce para merge con facturas
    cruce['Room_str'] = cruce['Room'].astype(str).str.split('.').str[0]

    # Merge con facturas
    print("\n🔄 Enriqueciendo con información de facturación...")
    resultado = cruce.merge(
        facturas[['Room', 'FiscalBillNo', 'BillNo']],
        left_on='Room_str',
        right_on='Room',
        how='left',
        suffixes=('', '_factura')
    )

    # Construir DataFrame con formato Reporte 13
    print("\n📋 Construyendo Reporte 13...")

    reporte13 = pd.DataFrame()
    reporte13['CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED'] = resultado['IdentificationNumber']
    reporte13['NACIONALIDAD'] = resultado['Nationality']
    reporte13['FECHA DE INGRESO'] = resultado['Arrival_Norm'].apply(normalizar_fecha_output)
    reporte13['FECHA DE SALIDA'] = resultado['Departure'].apply(normalizar_fecha_output)
    reporte13['NUMERO DE FACTURA'] = resultado['BillNo']
    reporte13['CUF O NRO DE AUTORIZACION'] = resultado['FiscalBillNo']
    reporte13['OBSERVACION'] = ''
    reporte13['JUSTIFICACION'] = ''
    reporte13['NIT O CI DEL BENEFICIARIO'] = ''
    reporte13['Nro. DE ROOM'] = resultado['Room_str'].astype(int, errors='ignore')
    reporte13['NOMBRE DEL HUESPED'] = resultado['GuestName']

    # Eliminar duplicados
    reporte13 = reporte13.drop_duplicates(subset=[
        'Nro. DE ROOM', 'FECHA DE INGRESO', 'NOMBRE DEL HUESPED'
    ])

    # Estadísticas
    print(f"\n📊 Resumen Reporte 13:")
    print(f"   Total registros: {len(reporte13)}")
    print(f"   Con pasaporte: {reporte13['CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED'].notna().sum()}")
    print(f"   Con nacionalidad: {reporte13['NACIONALIDAD'].notna().sum()}")
    print(f"   Con factura: {reporte13['NUMERO DE FACTURA'].notna().sum()}")
    print(f"   Con CUF: {reporte13['CUF O NRO DE AUTORIZACION'].notna().sum()}")

    # Identificar registros incompletos
    incompletos = reporte13[
        reporte13['CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED'].isna() |
        reporte13['NACIONALIDAD'].isna()
    ]

    if len(incompletos) > 0:
        print(f"\n⚠️  {len(incompletos)} registros requieren completar pasaporte/nacionalidad manualmente")

    # Guardar Excel
    with pd.ExcelWriter(output_path, engine='openpyxl') as writer:
        reporte13.to_excel(writer, sheet_name='Reporte13', index=False)

        # Hoja adicional con pendientes
        if len(incompletos) > 0:
            incompletos.to_excel(writer, sheet_name='Pendientes_Manual', index=False)

    print(f"\n💾 Reporte guardado en: {output_path}")

    # Resumen final
    completitud = reporte13['CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED'].notna().sum() / len(reporte13) * 100
    print(f"\n✅ Completitud pasaportes: {completitud:.1f}%")

    if completitud < 100:
        print(f"📋 Ver hoja 'Pendientes_Manual' para registros que requieren búsqueda en Opera")

if __name__ == "__main__":
    main()
