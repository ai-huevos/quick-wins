#!/usr/bin/env python3
"""
C007: Location Schedule Consolidation Script
Consolidates schedule files from multiple Bolivia Foods locations into one central report.

Based on conciliation_matrix.md:
- System A: Excel 1, 2, 3 (location-specific schedules: SCZ, LPZ-CBBA, etc.)
- System B: Central Report (consolidated view)
- Owner: Gualberto + Administrators
- Current Time: 2-3 hours/week

The specific use case is merging files like:
  - HORARIOS BK CONSOLIDADO SCZ dpr.xlsx
  - HORARIOS BK CONSOLIDADO GO LPZ-CBBA dpr.xlsx
Into a single central report with all locations.

Usage:
    python consolidate_locations.py
    python consolidate_locations.py data/bolivian_foods/
"""
import pandas as pd
import sys
import os
from datetime import datetime
from pathlib import Path


# Known location consolidation files pattern
LOCATION_PATTERNS = [
    '*CONSOLIDADO*SCZ*',
    '*CONSOLIDADO*LPZ*',
    '*CONSOLIDADO*CBBA*',
    '*CONSOLIDADO*GO*',
]


def find_location_files(base_dir):
    """Find location-specific consolidation files in the given directory."""
    files = []
    
    for pattern in LOCATION_PATTERNS:
        for f in Path(base_dir).rglob(pattern + '.xlsx'):
            if '~$' not in str(f):
                files.append(str(f))
        for f in Path(base_dir).rglob(pattern + '.xls'):
            if '~$' not in str(f):
                files.append(str(f))
    
    # Remove duplicates
    return list(set(files))


def extract_location_from_filename(filename):
    """Extract location code from filename."""
    name = os.path.basename(filename).upper()
    
    if 'SCZ' in name:
        return 'Santa Cruz (SCZ)'
    elif 'LPZ' in name:
        return 'La Paz (LPZ)'
    elif 'CBBA' in name:
        return 'Cochabamba (CBBA)'
    elif 'GO' in name:
        return 'General Operations (GO)'
    else:
        return 'Unknown'


def consolidate_locations(base_dir=None):
    """Consolidate location-specific schedule files into central report."""
    print("=" * 60)
    print("C007: CONSOLIDACIÓN DE HORARIOS POR UBICACIÓN")
    print("=" * 60)
    
    if base_dir is None:
        # Default to bolivian_foods directory
        script_dir = os.path.dirname(os.path.abspath(__file__))
        project_dir = os.path.dirname(script_dir)
        base_dir = os.path.join(project_dir, 'data', 'bolivian_foods')
    
    if not os.path.exists(base_dir):
        print(f"ERROR: Directorio no existe: {base_dir}")
        return None
    
    print(f"\n📁 Buscando archivos de consolidación en: {base_dir}")
    
    # Find location files
    location_files = find_location_files(base_dir)
    
    if not location_files:
        print("\n⚠️  No se encontraron archivos de consolidación por ubicación.")
        print("    Buscando patrón: *CONSOLIDADO*[SCZ|LPZ|CBBA|GO]*.xlsx")
        return None
    
    print(f"\n📊 Archivos encontrados: {len(location_files)}")
    for f in location_files:
        loc = extract_location_from_filename(f)
        print(f"   - {os.path.basename(f)} → {loc}")
    
    # Process each file
    all_data = []
    
    for file_path in location_files:
        location = extract_location_from_filename(file_path)
        print(f"\n🔄 Procesando: {os.path.basename(file_path)}")
        
        try:
            # Read all sheets
            xl = pd.ExcelFile(file_path)
            
            for sheet_name in xl.sheet_names:
                if sheet_name.lower() in ['hoja1', 'hoja2', 'sheet1']:
                    continue  # Skip empty/utility sheets
                
                df = pd.read_excel(file_path, sheet_name=sheet_name, header=None)
                
                if df.empty:
                    continue
                
                # Find header row (looking for HRS or TRABAJO keywords)
                header_idx = 0
                for idx in range(min(10, len(df))):
                    row_str = df.iloc[idx].astype(str).str.upper()
                    if row_str.str.contains('HRS|TRABAJO|EMPLEADO|NOMBRE').any():
                        header_idx = idx
                        break
                
                # Extract employee data
                for row_idx in range(header_idx + 1, len(df)):
                    row = df.iloc[row_idx]
                    
                    # Skip empty rows
                    if pd.isna(row[0]) and pd.isna(row[1]):
                        continue
                    
                    # Try to find name (usually in first few columns)
                    nombre = None
                    for col in range(min(5, len(row))):
                        val = str(row[col])
                        if val != 'nan' and len(val) > 3 and not val.replace('.', '').isdigit():
                            nombre = val
                            break
                    
                    if nombre and nombre != 'nan':
                        all_data.append({
                            'Ubicación': location,
                            'Sucursal': sheet_name,
                            'Empleado': nombre,
                            'Archivo_Origen': os.path.basename(file_path)
                        })
            
            print(f"   → Registros extraídos: {len([d for d in all_data if d['Archivo_Origen'] == os.path.basename(file_path)])}")
        
        except Exception as e:
            print(f"   ⚠️  Error: {e}")
    
    if not all_data:
        print("\n⚠️  No se extrajeron datos.")
        return None
    
    # Create consolidated DataFrame
    df_consolidated = pd.DataFrame(all_data)
    
    # Summary by location
    print("\n" + "=" * 60)
    print("📊 RESUMEN POR UBICACIÓN")
    print("=" * 60)
    
    summary = df_consolidated.groupby('Ubicación').agg({
        'Empleado': 'count',
        'Sucursal': 'nunique'
    }).rename(columns={'Empleado': 'Total_Empleados', 'Sucursal': 'Sucursales'})
    
    print(summary.to_string())
    
    print(f"\n   Total general: {len(df_consolidated)} registros")
    print(f"   Empleados únicos: {df_consolidated['Empleado'].nunique()}")
    
    # Save output
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"consolidado_ubicaciones_{timestamp}.xlsx")
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_consolidated.to_excel(writer, sheet_name='Consolidado', index=False)
        summary.to_excel(writer, sheet_name='Resumen_Ubicación')
    
    print(f"\n✅ Reporte consolidado guardado: {output_file}")
    
    return df_consolidated


if __name__ == "__main__":
    if len(sys.argv) > 1:
        consolidate_locations(sys.argv[1])
    else:
        consolidate_locations()
