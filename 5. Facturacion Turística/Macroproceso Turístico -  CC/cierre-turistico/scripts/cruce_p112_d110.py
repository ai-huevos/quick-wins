#!/usr/bin/env python3
"""
Cruce P112 (In-House Guests) con D110 (Guest Registration)

Ejecuta el cruce C01 del proceso de cierre turístico.
Output: archivo CSV con huéspedes enriquecidos con nacionalidad y documento.

Uso:
    python cruce_p112_d110.py <p112.csv> <d110.csv> <output.csv>

Ejemplo:
    python cruce_p112_d110.py "Reporte p112.csv" "D110.csv" "cruce_resultado.csv"
"""

import pandas as pd
import sys
from datetime import datetime
import re

def normalizar_fecha(fecha_str):
    """Normaliza diferentes formatos de fecha a YYYY-MM-DD"""
    if pd.isna(fecha_str):
        return None

    fecha_str = str(fecha_str).strip()

    # ISO format: 2025-10-01T00:00:00.000Z
    if 'T' in fecha_str:
        return fecha_str.split('T')[0]

    # DD-MMM-YY: 29-NOV-25
    try:
        return datetime.strptime(fecha_str, '%d-%b-%y').strftime('%Y-%m-%d')
    except:
        pass

    # DD/MM/YY: 23/11/25
    try:
        return datetime.strptime(fecha_str, '%d/%m/%y').strftime('%Y-%m-%d')
    except:
        pass

    # DD/MM/YYYY
    try:
        return datetime.strptime(fecha_str, '%d/%m/%Y').strftime('%Y-%m-%d')
    except:
        pass

    return fecha_str

def normalizar_room(room_val):
    """Normaliza número de habitación a string limpio"""
    if pd.isna(room_val):
        return None
    # Remover decimales si existen (e.g., "154.0" -> "154")
    room_str = str(room_val).split('.')[0].strip()
    return room_str

def main():
    if len(sys.argv) < 4:
        print("Uso: python cruce_p112_d110.py <p112.csv> <d110.csv> <output.csv>")
        sys.exit(1)

    p112_path = sys.argv[1]
    d110_path = sys.argv[2]
    output_path = sys.argv[3]

    print(f"📂 Cargando P112: {p112_path}")
    p112 = pd.read_csv(p112_path, encoding='latin1')
    print(f"   → {len(p112)} registros")

    print(f"📂 Cargando D110: {d110_path}")
    d110 = pd.read_csv(d110_path, encoding='latin1')
    print(f"   → {len(d110)} registros")

    # Normalizar columnas de P112
    p112['Room_Norm'] = p112['Room'].apply(normalizar_room)
    p112['Arrival_Norm'] = p112['Arrival'].apply(normalizar_fecha)

    # Normalizar columnas de D110
    d110['Room_Norm'] = d110['RoomNo'].apply(normalizar_room)
    d110['Arrival_Norm'] = d110['ArrivalDate'].apply(normalizar_fecha)

    # Seleccionar columnas relevantes de D110
    d110_cols = ['Room_Norm', 'Arrival_Norm', 'Nationality', 'IdentificationNumber',
                 'IdentificationType', 'FirstName', 'LastName', 'DateOfBirth']
    d110_subset = d110[d110_cols].drop_duplicates()

    # Realizar el cruce
    print("\n🔄 Ejecutando cruce por Room + Arrival...")
    resultado = p112.merge(
        d110_subset,
        on=['Room_Norm', 'Arrival_Norm'],
        how='left',
        indicator=True
    )

    # Estadísticas
    matched = (resultado['_merge'] == 'both').sum()
    unmatched = (resultado['_merge'] == 'left_only').sum()

    print(f"\n📊 Resultados del cruce:")
    print(f"   ✅ Matches encontrados: {matched}")
    print(f"   ❌ Sin match (requieren búsqueda manual): {unmatched}")
    print(f"   📈 Tasa de match: {matched/len(resultado)*100:.1f}%")

    # Limpiar columna indicadora
    resultado = resultado.drop('_merge', axis=1)

    # Guardar resultado
    resultado.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"\n💾 Resultado guardado en: {output_path}")

    # Generar reporte de no-matches para búsqueda manual
    if unmatched > 0:
        no_match_path = output_path.replace('.csv', '_sin_match.csv')
        no_matches = resultado[resultado['Nationality'].isna()][
            ['Room', 'Arrival', 'GuestName', 'Departure']
        ].drop_duplicates()
        no_matches.to_csv(no_match_path, index=False, encoding='utf-8-sig')
        print(f"📋 Lista para búsqueda manual: {no_match_path}")

if __name__ == "__main__":
    main()
