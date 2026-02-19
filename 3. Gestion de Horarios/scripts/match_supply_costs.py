#!/usr/bin/env python3
"""
C010: Supply Chain 3-Way Invoice Matching Script
Validates supplier invoices against Purchase Orders (PO) and Receipts.

Based on conciliation_matrix.md:
- System A: SAP (Purchase Prices)
- System B: Kitchen Inventory (Manual)
- Match: Supplier Invoice, Unit Cost vs Actual Receipt, Cost Check
- Process: 3-way match (PO, Receipt, Invoice)
- Owner: Economato + Kitchen Head
- Current Time: 2-3 hours/week

Usage:
    python match_supply_costs.py --demo
    python match_supply_costs.py <purchase_orders.xlsx> <receipts.xlsx> <invoices.xlsx>
"""
import pandas as pd
import sys
import os
from datetime import datetime


def generate_demo_data():
    """Generate sample PO, Receipt, and Invoice data for demonstration."""
    
    # Purchase Orders (what was ordered)
    po_data = pd.DataFrame([
        {'PO_Number': 'PO-2025-001', 'Product_ID': 'ING001', 'Product_Name': 'Aceite de Oliva (1L)', 'Qty_Ordered': 50, 'Unit_Price': 38.00, 'Supplier': 'DistOlivo', 'Date': '2025-01-15'},
        {'PO_Number': 'PO-2025-002', 'Product_ID': 'ING002', 'Product_Name': 'Harina (25kg)', 'Qty_Ordered': 20, 'Unit_Price': 115.00, 'Supplier': 'Molinos SA', 'Date': '2025-01-16'},
        {'PO_Number': 'PO-2025-003', 'Product_ID': 'ING003', 'Product_Name': 'Carne de Res (kg)', 'Qty_Ordered': 100, 'Unit_Price': 52.00, 'Supplier': 'Frigorífico Norte', 'Date': '2025-01-17'},
        {'PO_Number': 'PO-2025-004', 'Product_ID': 'ING004', 'Product_Name': 'Pollo (kg)', 'Qty_Ordered': 80, 'Unit_Price': 26.00, 'Supplier': 'Avícola Sur', 'Date': '2025-01-18'},
        {'PO_Number': 'PO-2025-005', 'Product_ID': 'ING005', 'Product_Name': 'Tomate (kg)', 'Qty_Ordered': 200, 'Unit_Price': 7.00, 'Supplier': 'Verduras Frescas', 'Date': '2025-01-19'},
    ])
    
    # Receipts (what was actually received)
    receipt_data = pd.DataFrame([
        {'Receipt_Number': 'REC-2025-001', 'PO_Number': 'PO-2025-001', 'Product_ID': 'ING001', 'Qty_Received': 50, 'Date': '2025-01-20', 'Quality': 'OK'},
        {'Receipt_Number': 'REC-2025-002', 'PO_Number': 'PO-2025-002', 'Product_ID': 'ING002', 'Qty_Received': 18, 'Date': '2025-01-21', 'Quality': 'OK'},  # Short by 2
        {'Receipt_Number': 'REC-2025-003', 'PO_Number': 'PO-2025-003', 'Product_ID': 'ING003', 'Qty_Received': 100, 'Date': '2025-01-22', 'Quality': 'OK'},
        {'Receipt_Number': 'REC-2025-004', 'PO_Number': 'PO-2025-004', 'Product_ID': 'ING004', 'Qty_Received': 80, 'Date': '2025-01-23', 'Quality': 'DAMAGED: 5kg'},  # Partial damage
        {'Receipt_Number': 'REC-2025-005', 'PO_Number': 'PO-2025-005', 'Product_ID': 'ING005', 'Qty_Received': 200, 'Date': '2025-01-24', 'Quality': 'OK'},
    ])
    
    # Invoices (what supplier is charging)
    invoice_data = pd.DataFrame([
        {'Invoice_Number': 'INV-2025-001', 'PO_Number': 'PO-2025-001', 'Product_ID': 'ING001', 'Qty_Invoiced': 50, 'Unit_Price': 45.00, 'Total': 2250.00, 'Date': '2025-01-25'},  # Price increased!
        {'Invoice_Number': 'INV-2025-002', 'PO_Number': 'PO-2025-002', 'Product_ID': 'ING002', 'Qty_Invoiced': 20, 'Unit_Price': 115.00, 'Total': 2300.00, 'Date': '2025-01-25'},  # Charged for 20, received 18
        {'Invoice_Number': 'INV-2025-003', 'PO_Number': 'PO-2025-003', 'Product_ID': 'ING003', 'Qty_Invoiced': 100, 'Unit_Price': 52.00, 'Total': 5200.00, 'Date': '2025-01-26'},  # OK
        {'Invoice_Number': 'INV-2025-004', 'PO_Number': 'PO-2025-004', 'Product_ID': 'ING004', 'Qty_Invoiced': 80, 'Unit_Price': 26.00, 'Total': 2080.00, 'Date': '2025-01-26'},  # Charged full, but 5kg damaged
        {'Invoice_Number': 'INV-2025-005', 'PO_Number': 'PO-2025-005', 'Product_ID': 'ING005', 'Qty_Invoiced': 200, 'Unit_Price': 8.50, 'Total': 1700.00, 'Date': '2025-01-27'},  # Price increased!
    ])
    
    return po_data, receipt_data, invoice_data


def match_three_way(po_df, receipt_df, invoice_df):
    """Perform 3-way matching: PO vs Receipt vs Invoice."""
    
    # Merge PO with Receipt
    merged = po_df.merge(
        receipt_df[['PO_Number', 'Qty_Received', 'Quality', 'Receipt_Number']],
        on='PO_Number',
        how='left'
    )
    
    # Merge with Invoice
    merged = merged.merge(
        invoice_df[['PO_Number', 'Qty_Invoiced', 'Unit_Price', 'Total', 'Invoice_Number']],
        on='PO_Number',
        how='left',
        suffixes=('_PO', '_Invoice')
    )
    
    # Rename for clarity - pandas adds suffixes during merge
    merged = merged.rename(columns={
        'Unit_Price_PO': 'Price_Ordered',
        'Unit_Price_Invoice': 'Price_Invoiced'
    })
    
    # Calculate discrepancies
    discrepancies = []
    
    for _, row in merged.iterrows():
        issues = []
        
        # 1. Quantity check: Ordered vs Received
        if pd.notna(row['Qty_Received']) and row['Qty_Ordered'] != row['Qty_Received']:
            diff = row['Qty_Ordered'] - row['Qty_Received']
            issues.append(f"CANTIDAD: Ordenado {row['Qty_Ordered']}, Recibido {row['Qty_Received']} (Diferencia: {diff})")
        
        # 2. Quantity check: Invoiced vs Received
        if pd.notna(row['Qty_Invoiced']) and pd.notna(row['Qty_Received']) and row['Qty_Invoiced'] != row['Qty_Received']:
            diff = row['Qty_Invoiced'] - row['Qty_Received']
            issues.append(f"FACTURA: Cobrado por {row['Qty_Invoiced']}, Recibido {row['Qty_Received']} (Exceso cobrado: {diff})")
        
        # 3. Price check: PO vs Invoice
        if pd.notna(row['Price_Invoiced']) and row['Price_Ordered'] != row['Price_Invoiced']:
            diff = row['Price_Invoiced'] - row['Price_Ordered']
            pct = (diff / row['Price_Ordered']) * 100
            issues.append(f"PRECIO: Ordenado {row['Price_Ordered']:.2f}, Facturado {row['Price_Invoiced']:.2f} (+{pct:.1f}%)")
        
        # 4. Quality check
        if pd.notna(row['Quality']) and 'DAMAGED' in str(row['Quality']).upper():
            issues.append(f"CALIDAD: {row['Quality']}")
        
        # Determine status
        if not issues:
            status = '✅ OK'
        elif any('PRECIO' in i for i in issues):
            status = '🔴 PRECIO DIFERENTE'
        elif any('FACTURA' in i for i in issues):
            status = '🟡 CANTIDAD FACTURADA'
        elif any('CANTIDAD' in i for i in issues):
            status = '🟠 CANTIDAD RECIBIDA'
        else:
            status = '⚠️ REVISAR'
        
        discrepancies.append({
            'PO_Number': row['PO_Number'],
            'Product': row['Product_Name'],
            'Supplier': row['Supplier'],
            'Status': status,
            'Issues': '; '.join(issues) if issues else 'Ninguna discrepancia'
        })
    
    return pd.DataFrame(discrepancies), merged


def match_supply_costs(po_file=None, receipt_file=None, invoice_file=None, demo=False):
    """Main function to perform 3-way invoice matching."""
    print("=" * 60)
    print("C010: CONCILIACIÓN 3-VÍAS (PO vs RECEPCIÓN vs FACTURA)")
    print("=" * 60)
    
    if demo:
        print("\n🔄 Modo DEMO: Usando datos de ejemplo...")
        po_df, receipt_df, invoice_df = generate_demo_data()
    else:
        print(f"\n📁 Cargando órdenes de compra: {os.path.basename(po_file)}")
        print(f"📁 Cargando recepciones: {os.path.basename(receipt_file)}")
        print(f"📁 Cargando facturas: {os.path.basename(invoice_file)}")
        po_df = pd.read_excel(po_file)
        receipt_df = pd.read_excel(receipt_file)
        invoice_df = pd.read_excel(invoice_file)
    
    print(f"\n   Órdenes de Compra: {len(po_df)}")
    print(f"   Recepciones: {len(receipt_df)}")
    print(f"   Facturas: {len(invoice_df)}")
    
    # Perform 3-way match
    discrepancies, merged = match_three_way(po_df, receipt_df, invoice_df)
    
    # Report results
    print("\n" + "=" * 60)
    print("📊 RESULTADO DE CONCILIACIÓN")
    print("=" * 60)
    
    # Summary by status
    status_counts = discrepancies['Status'].value_counts()
    for status, count in status_counts.items():
        print(f"   {status}: {count}")
    
    # Show discrepancies
    issues = discrepancies[discrepancies['Status'] != '✅ OK']
    
    if not issues.empty:
        print("\n" + "=" * 60)
        print("🚨 DISCREPANCIAS DETECTADAS")
        print("=" * 60)
        
        for _, row in issues.iterrows():
            print(f"\n   📦 {row['Product']} (PO: {row['PO_Number']})")
            print(f"      Proveedor: {row['Supplier']}")
            print(f"      Estado: {row['Status']}")
            for issue in row['Issues'].split('; '):
                print(f"      → {issue}")
    else:
        print("\n✅ Todas las facturas coinciden con PO y recepciones.")
    
    # Calculate financial impact
    print("\n" + "=" * 60)
    print("💰 IMPACTO FINANCIERO")
    print("=" * 60)
    
    # Price variances
    price_impact = (merged['Price_Invoiced'] - merged['Price_Ordered']) * merged['Qty_Invoiced']
    total_price_variance = price_impact.sum()
    
    # Quantity variances (invoiced but not received)
    qty_impact = (merged['Qty_Invoiced'] - merged['Qty_Received']) * merged['Price_Invoiced']
    total_qty_variance = qty_impact.fillna(0).sum()
    
    print(f"   Variación por precio: {total_price_variance:,.2f} BOB")
    print(f"   Variación por cantidad: {total_qty_variance:,.2f} BOB")
    print(f"   TOTAL A RECLAMAR: {total_price_variance + total_qty_variance:,.2f} BOB")
    
    # Save output
    output_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'output')
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"conciliacion_3vias_{timestamp}.xlsx")
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        discrepancies.to_excel(writer, sheet_name='Discrepancias', index=False)
        merged.to_excel(writer, sheet_name='Detalle_Completo', index=False)
        
        # Financial summary
        summary = pd.DataFrame([
            {'Concepto': 'Variación por Precio', 'Monto_BOB': total_price_variance},
            {'Concepto': 'Variación por Cantidad', 'Monto_BOB': total_qty_variance},
            {'Concepto': 'TOTAL A RECLAMAR', 'Monto_BOB': total_price_variance + total_qty_variance},
        ])
        summary.to_excel(writer, sheet_name='Resumen_Financiero', index=False)
    
    print(f"\n✅ Reporte guardado: {output_file}")
    
    # Recommendations
    if total_price_variance > 0 or total_qty_variance > 0:
        print("\n" + "=" * 60)
        print("💡 ACCIONES RECOMENDADAS")
        print("=" * 60)
        if total_price_variance > 0:
            print("   → Solicitar nota de crédito por diferencia de precio")
        if total_qty_variance > 0:
            print("   → Solicitar reposición o crédito por cantidad no recibida")
        print("   → Revisar con proveedor antes de aprobar pago")
    
    return discrepancies


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python match_supply_costs.py --demo")
        print("     python match_supply_costs.py <ordenes.xlsx> <recepciones.xlsx> <facturas.xlsx>")
        sys.exit(1)
    
    if sys.argv[1] == '--demo':
        match_supply_costs(demo=True)
    elif len(sys.argv) >= 4:
        match_supply_costs(sys.argv[1], sys.argv[2], sys.argv[3])
    else:
        print("ERROR: Se requieren 3 archivos o usar --demo")
        sys.exit(1)
