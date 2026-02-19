#!/usr/bin/env python3
"""
Analiza completitud de campos en archivos CSV/Excel del proceso turístico.

Genera un reporte de calidad de datos identificando:
- Campos vacíos o nulos
- Porcentaje de completitud por columna
- Registros problemáticos

Uso:
    python analizar_completitud.py <archivo> [--output reporte.md]

Ejemplo:
    python analizar_completitud.py "D110.csv" --output calidad_d110.md
"""

import pandas as pd
import sys
import argparse
from pathlib import Path

def analizar_archivo(filepath):
    """Carga y analiza un archivo CSV o Excel"""
    path = Path(filepath)

    if path.suffix.lower() == '.xlsx':
        # Para Excel, analizar todas las hojas
        xl = pd.ExcelFile(filepath)
        resultados = {}
        for sheet in xl.sheet_names:
            df = pd.read_excel(xl, sheet_name=sheet)
            resultados[sheet] = analizar_dataframe(df, f"{path.name} - {sheet}")
        return resultados
    else:
        # CSV
        df = pd.read_csv(filepath, encoding='latin1')
        return {path.name: analizar_dataframe(df, path.name)}

def analizar_dataframe(df, nombre):
    """Analiza completitud de un DataFrame"""
    total_rows = len(df)
    analisis = []

    for col in df.columns:
        non_null = df[col].notna().sum()
        pct = (non_null / total_rows * 100) if total_rows > 0 else 0
        unique = df[col].nunique()

        # Determinar severidad
        if pct >= 95:
            status = "✅"
        elif pct >= 80:
            status = "⚠️"
        elif pct >= 50:
            status = "🟡"
        else:
            status = "🔴"

        analisis.append({
            'columna': col,
            'completitud': non_null,
            'total': total_rows,
            'porcentaje': pct,
            'unicos': unique,
            'status': status
        })

    return {
        'nombre': nombre,
        'total_rows': total_rows,
        'total_cols': len(df.columns),
        'columnas': analisis
    }

def generar_reporte_md(resultados, output_path=None):
    """Genera reporte en formato Markdown"""
    lines = ["# 📊 Reporte de Completitud de Datos\n"]

    for nombre, data in resultados.items():
        lines.append(f"## {data['nombre']}\n")
        lines.append(f"**Total registros:** {data['total_rows']} | **Columnas:** {data['total_cols']}\n")

        # Tabla de completitud
        lines.append("| Status | Columna | Completitud | % | Únicos |")
        lines.append("|--------|---------|-------------|---|--------|")

        for col in sorted(data['columnas'], key=lambda x: x['porcentaje']):
            lines.append(
                f"| {col['status']} | {col['columna'][:40]} | "
                f"{col['completitud']}/{col['total']} | {col['porcentaje']:.1f}% | {col['unicos']} |"
            )

        # Resumen
        criticos = [c for c in data['columnas'] if c['porcentaje'] < 50]
        warnings = [c for c in data['columnas'] if 50 <= c['porcentaje'] < 80]

        if criticos:
            lines.append(f"\n### ⚠️ Campos Críticos ({len(criticos)})")
            for c in criticos:
                lines.append(f"- **{c['columna']}**: {c['porcentaje']:.1f}% completitud")

        if warnings:
            lines.append(f"\n### 🟡 Campos con Advertencia ({len(warnings)})")
            for c in warnings:
                lines.append(f"- **{c['columna']}**: {c['porcentaje']:.1f}% completitud")

        lines.append("\n---\n")

    reporte = '\n'.join(lines)

    if output_path:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(reporte)
        print(f"📄 Reporte guardado en: {output_path}")

    return reporte

def main():
    parser = argparse.ArgumentParser(description='Analiza completitud de datos')
    parser.add_argument('archivo', help='Archivo CSV o Excel a analizar')
    parser.add_argument('--output', '-o', help='Archivo de salida para el reporte (.md)')

    args = parser.parse_args()

    print(f"📂 Analizando: {args.archivo}")
    resultados = analizar_archivo(args.archivo)

    reporte = generar_reporte_md(resultados, args.output)

    if not args.output:
        print(reporte)

if __name__ == "__main__":
    main()
