#!/usr/bin/env python3
"""
🎯 DEMO RUNNER: Complete Conciliation Package
Runs all available conciliation scripts for customer demonstration.

Usage:
    python run_demo.py           # Full demo with all conciliations
    python run_demo.py --quick   # Quick demo (C008, C010 only)
"""
import subprocess
import sys
import os
from datetime import datetime

# Colors for terminal output
GREEN = '\033[92m'
YELLOW = '\033[93m'
RED = '\033[91m'
BLUE = '\033[94m'
BOLD = '\033[1m'
RESET = '\033[0m'

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.dirname(SCRIPTS_DIR)
DATA_DIR = os.path.join(PROJECT_DIR, 'data')
OUTPUT_DIR = os.path.join(PROJECT_DIR, 'output')


def run_script(name, cmd, description):
    """Run a script and capture output."""
    print(f"\n{BLUE}{'='*60}{RESET}")
    print(f"{BOLD}{name}{RESET}")
    print(f"{description}")
    print(f"{BLUE}{'='*60}{RESET}")
    
    try:
        result = subprocess.run(
            cmd,
            cwd=PROJECT_DIR,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print(result.stdout)
            print(f"{GREEN}✅ {name} completado exitosamente{RESET}")
            return True
        else:
            print(f"{RED}❌ Error:{RESET}")
            print(result.stderr)
            return False
    except subprocess.TimeoutExpired:
        print(f"{YELLOW}⏱️ Timeout - el script tardó demasiado{RESET}")
        return False
    except Exception as e:
        print(f"{RED}❌ Error ejecutando script: {e}{RESET}")
        return False


def main():
    quick_mode = '--quick' in sys.argv
    
    print(f"""
{BOLD}{BLUE}╔══════════════════════════════════════════════════════════╗
║     SISTEMA DE GESTIÓN DE HORARIOS - DEMO COMPLETA       ║
║           Grupo Doria Medina (Bolivia Foods & Los Tajibos)║
╚══════════════════════════════════════════════════════════╝{RESET}

📅 Fecha: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
🎯 Modo: {'RÁPIDO' if quick_mode else 'COMPLETO'}

Este demo ejecutará las siguientes conciliaciones:
""")

    conciliations = [
        ('C008', 'Validación de Ley Laboral', 'Verifica límites 48h/40h y días de descanso'),
        ('C001/C002', 'Variación de Asistencia', 'Detecta llegadas tarde, salidas tempranas, faltas'),
        ('C005', 'Ocupación → Personal', 'Calcula necesidades de housekeeping desde Opera'),
        ('C007', 'Consolidación Excel', 'Unifica múltiples archivos en reporte central'),
        ('C009', 'Cálculo de Nómina', 'Calcula salarios con horas regulares/extra'),
        ('C010', 'Alertas de Costos', 'Detecta incrementos de precios en ingredientes'),
    ]
    
    for code, name, desc in conciliations:
        print(f"  {BOLD}{code}{RESET}: {name}")
        print(f"       └─ {desc}")
    
    print(f"\n{YELLOW}Presione ENTER para comenzar...{RESET}")
    input()
    
    results = {}
    
    # Find sample files
    sample_schedule = None
    sample_biometric = None
    
    # Look for schedule files
    for root, dirs, files in os.walk(DATA_DIR):
        for f in files:
            if 'HORARIO' in f.upper() and f.endswith('.xlsx') and not f.startswith('~'):
                sample_schedule = os.path.join(root, f)
                break
        if sample_schedule:
            break
    
    # Look for biometric/attendance files
    for root, dirs, files in os.walk(DATA_DIR):
        for f in files:
            if ('ASISTENCIA' in f.upper() or 'SEGUIMIENTO' in f.upper()) and f.endswith('.xlsx'):
                sample_biometric = os.path.join(root, f)
                break
        if sample_biometric:
            break
    
    # =========================================================================
    # C008: Labor Law Validation
    # =========================================================================
    if sample_schedule:
        results['C008'] = run_script(
            'C008: VALIDACIÓN DE LEY LABORAL',
            ['python3', 'scripts/validate_schedule.py', sample_schedule],
            f'Archivo: {os.path.basename(sample_schedule)}'
        )
    else:
        print(f"{YELLOW}⚠️ No se encontró archivo de horario para C008{RESET}")
        results['C008'] = False
    
    if quick_mode:
        # Skip to C010 in quick mode
        pass
    else:
        # =====================================================================
        # C001/C002: Attendance Variance
        # =====================================================================
        if sample_biometric:
            results['C001'] = run_script(
                'C001/C002: VARIACIÓN DE ASISTENCIA',
                ['python3', 'scripts/check_attendance_variance.py', sample_biometric],
                f'Archivo: {os.path.basename(sample_biometric)}'
            )
        else:
            print(f"{YELLOW}⚠️ No se encontró archivo biométrico para C001{RESET}")
            results['C001'] = False
        
        # =====================================================================
        # C007: Excel Consolidation
        # =====================================================================
        results['C007'] = run_script(
            'C007: CONSOLIDACIÓN DE ARCHIVOS EXCEL',
            ['python3', 'scripts/consolidate_excel.py', DATA_DIR],
            'Consolidando todos los archivos Excel en /data/'
        )
        
        # =====================================================================
        # C009: Payroll Calculation
        # =====================================================================
        # Use the output from C001 if available
        variance_report = os.path.join(OUTPUT_DIR, 'attendance_variance_report.csv')
        if os.path.exists(variance_report):
            results['C009'] = run_script(
                'C009: CÁLCULO DE NÓMINA',
                ['python3', 'scripts/calculate_payroll.py', variance_report],
                f'Usando reporte de variaciones: {os.path.basename(variance_report)}'
            )
        elif sample_schedule:
            results['C009'] = run_script(
                'C009: CÁLCULO DE NÓMINA',
                ['python3', 'scripts/calculate_payroll.py', sample_schedule],
                f'Usando horario: {os.path.basename(sample_schedule)}'
            )
        else:
            print(f"{YELLOW}⚠️ No se encontró archivo para C009{RESET}")
            results['C009'] = False
    
    # =========================================================================
    # C010: Supply Chain Cost Analysis (always run - has demo mode)
    # =========================================================================
    results['C010'] = run_script(
        'C010: ANÁLISIS DE COSTOS - SAP vs RECETAS',
        ['python3', 'scripts/match_supply_costs.py', '--demo'],
        'Modo demo: usando datos de ejemplo'
    )
    
    # =========================================================================
    # Summary
    # =========================================================================
    print(f"""
{BOLD}{BLUE}╔══════════════════════════════════════════════════════════╗
║                    RESUMEN DEL DEMO                       ║
╚══════════════════════════════════════════════════════════╝{RESET}
""")
    
    for code, success in results.items():
        status = f"{GREEN}✅ EXITOSO{RESET}" if success else f"{RED}❌ ERROR{RESET}"
        print(f"  {BOLD}{code}{RESET}: {status}")
    
    # List generated files
    print(f"\n{BOLD}📁 Archivos generados en /output/:{RESET}")
    if os.path.exists(OUTPUT_DIR):
        for f in sorted(os.listdir(OUTPUT_DIR)):
            if not f.startswith('.'):
                print(f"  └─ {f}")
    
    success_rate = sum(1 for v in results.values() if v) / len(results) * 100
    print(f"""
{BOLD}📊 Tasa de éxito: {success_rate:.0f}%{RESET}

{YELLOW}💡 Para ver los reportes detallados, abra los archivos en /output/{RESET}
""")


if __name__ == "__main__":
    main()
