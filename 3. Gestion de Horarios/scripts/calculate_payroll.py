#!/usr/bin/env python3
"""
C009: Payroll Calculation Script
Calculates payroll from validated attendance hours.

Business Rules (Bolivia):
- Regular hours: First 40 hours at base rate
- Overtime: Hours > 40 at 1.5x rate
- Deductions: Absences, late arrivals (configurable)

Usage:
    python calculate_payroll.py <attendance_file.xlsx>
    python calculate_payroll.py output/attendance_variance_report.csv
"""
import pandas as pd
import sys
import os
from datetime import datetime


# Default hourly rates (in Bolivianos - BOB)
DEFAULT_RATES = {
    'BASE_HOURLY': 25.0,      # Base hourly rate
    'OVERTIME_MULTIPLIER': 1.5,  # 50% extra for overtime
    'LATE_DEDUCTION': 10.0,   # Deduction per late arrival (>15 min)
    'ABSENCE_DEDUCTION': 200.0,  # Deduction per unauthorized absence
}


def load_validated_hours(file_path):
    """Load validated attendance data (from C001/C002 variance check)."""
    ext = os.path.splitext(file_path)[1].lower()
    
    if ext == '.csv':
        df = pd.read_csv(file_path)
    else:
        df = pd.read_excel(file_path)
    
    return df


def calculate_payroll(file_path, rates=None):
    """Calculate payroll from validated attendance data."""
    print("=" * 60)
    print("C009: CÁLCULO DE NÓMINA")
    print("=" * 60)
    
    if rates is None:
        rates = DEFAULT_RATES
    
    print(f"\n📊 Tarifas configuradas:")
    print(f"   Hora base: {rates['BASE_HOURLY']} BOB")
    print(f"   Multiplicador horas extra: {rates['OVERTIME_MULTIPLIER']}x")
    print(f"   Descuento por tardanza: {rates['LATE_DEDUCTION']} BOB")
    print(f"   Descuento por falta: {rates['ABSENCE_DEDUCTION']} BOB")
    
    # Load attendance data
    print(f"\n📁 Cargando datos de: {os.path.basename(file_path)}")
    
    try:
        df_attendance = load_validated_hours(file_path)
    except Exception as e:
        print(f"ERROR: No se pudo cargar el archivo: {e}")
        return None
    
    print(f"   → Registros cargados: {len(df_attendance)}")
    
    # Check if this is variance report or schedule with hours
    if 'Employee' in df_attendance.columns:
        # This is a variance report - need to aggregate
        employee_col = 'Employee'
    elif 'Nombre' in df_attendance.columns:
        employee_col = 'Nombre'
    elif 'Colaborador' in df_attendance.columns:
        employee_col = 'Colaborador'
    else:
        # Try first non-numeric column
        employee_col = df_attendance.select_dtypes(include=['object']).columns[0]
    
    print(f"   Columna de empleado: {employee_col}")
    
    # If this is variance data, calculate penalties
    # If this is schedule data with Total Hours, use that
    
    payroll_records = []
    
    if 'Total Hours' in df_attendance.columns or 'Total_Hours' in df_attendance.columns:
        # Schedule with hours - direct calculation
        hours_col = 'Total Hours' if 'Total Hours' in df_attendance.columns else 'Total_Hours'
        
        for _, row in df_attendance.iterrows():
            name = str(row[employee_col])
            total_hours = float(row[hours_col]) if pd.notna(row[hours_col]) else 0
            
            # Calculate pay
            regular_hours = min(total_hours, 40)
            overtime_hours = max(0, total_hours - 40)
            
            regular_pay = regular_hours * rates['BASE_HOURLY']
            overtime_pay = overtime_hours * rates['BASE_HOURLY'] * rates['OVERTIME_MULTIPLIER']
            
            gross_pay = regular_pay + overtime_pay
            deductions = 0  # No variance data in this path
            net_pay = gross_pay - deductions
            
            payroll_records.append({
                'Empleado': name,
                'Horas_Regulares': regular_hours,
                'Horas_Extra': overtime_hours,
                'Pago_Regular': round(regular_pay, 2),
                'Pago_Extra': round(overtime_pay, 2),
                'Bruto': round(gross_pay, 2),
                'Descuentos': round(deductions, 2),
                'Neto': round(net_pay, 2)
            })
    else:
        # Variance report - aggregate by employee and calculate penalties
        employees = df_attendance[employee_col].unique()
        
        for emp in employees:
            emp_data = df_attendance[df_attendance[employee_col] == emp]
            
            # Count violations
            late_count = len(emp_data[emp_data['Type'].str.contains('LATE', na=False)])
            early_count = len(emp_data[emp_data['Type'].str.contains('EARLY', na=False)])
            missing_count = len(emp_data[emp_data['Type'].str.contains('MISSING', na=False)])
            
            # Assume 40 hours worked (would need schedule file for exact)
            total_hours = 40  # Placeholder - ideally merge with schedule
            
            # Calculate pay
            regular_hours = min(total_hours, 40)
            overtime_hours = max(0, total_hours - 40)
            
            regular_pay = regular_hours * rates['BASE_HOURLY']
            overtime_pay = overtime_hours * rates['BASE_HOURLY'] * rates['OVERTIME_MULTIPLIER']
            
            gross_pay = regular_pay + overtime_pay
            
            # Calculate deductions
            late_deduction = late_count * rates['LATE_DEDUCTION']
            absence_deduction = missing_count * rates['ABSENCE_DEDUCTION']
            deductions = late_deduction + absence_deduction
            
            net_pay = max(0, gross_pay - deductions)
            
            payroll_records.append({
                'Empleado': emp,
                'Horas_Regulares': regular_hours,
                'Horas_Extra': overtime_hours,
                'Tardanzas': late_count,
                'Faltas': missing_count,
                'Pago_Regular': round(regular_pay, 2),
                'Pago_Extra': round(overtime_pay, 2),
                'Bruto': round(gross_pay, 2),
                'Descuentos': round(deductions, 2),
                'Neto': round(net_pay, 2)
            })
    
    if not payroll_records:
        print("\n⚠️  No se generaron registros de nómina.")
        return None
    
    df_payroll = pd.DataFrame(payroll_records)
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 RESUMEN DE NÓMINA")
    print("=" * 60)
    print(f"   Total empleados: {len(df_payroll)}")
    print(f"   Nómina bruta total: {df_payroll['Bruto'].sum():,.2f} BOB")
    print(f"   Descuentos totales: {df_payroll['Descuentos'].sum():,.2f} BOB")
    print(f"   Nómina neta total: {df_payroll['Neto'].sum():,.2f} BOB")
    
    # Save output
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"payroll_{timestamp}.xlsx")
    
    with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
        df_payroll.to_excel(writer, sheet_name='Nómina', index=False)
        
        # Summary sheet
        summary = pd.DataFrame([{
            'Concepto': 'Total Bruto',
            'Monto': df_payroll['Bruto'].sum()
        }, {
            'Concepto': 'Total Descuentos',
            'Monto': df_payroll['Descuentos'].sum()
        }, {
            'Concepto': 'Total Neto',
            'Monto': df_payroll['Neto'].sum()
        }])
        summary.to_excel(writer, sheet_name='Resumen', index=False)
    
    print(f"\n✅ Nómina guardada: {output_file}")
    
    # Print preview
    print("\n📋 Vista previa:")
    print(df_payroll.to_string(index=False))
    
    return df_payroll


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python calculate_payroll.py <archivo_asistencia.xlsx>")
        print("\nEjemplos:")
        print("  python calculate_payroll.py output/attendance_variance_report.csv")
        print("  python calculate_payroll.py data/horarios/HORARIO_COCINA.xlsx")
        sys.exit(1)
    
    calculate_payroll(sys.argv[1])
