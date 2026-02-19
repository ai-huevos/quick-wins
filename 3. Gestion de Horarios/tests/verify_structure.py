import sys
import os

# Add root to sys.path
sys.path.append(os.getcwd())

try:
    print("Checking imports...")
    from app.core.rules.labor_law import LaborLawValidator
    print("[PASS] app.core.rules.labor_law.LaborLawValidator")

    from app.core.optimization.occupancy import HousekeepingOptimizer
    print("[PASS] app.core.optimization.occupancy.HousekeepingOptimizer")
    
    from app.core.optimization.scheduler import ScheduleGenerator
    print("[PASS] app.core.optimization.scheduler.ScheduleGenerator")
    
    from app.core.payroll.variance import AttendanceVarianceChecker
    print("[PASS] app.core.payroll.variance.AttendanceVarianceChecker")
    
    from app.connectors.whatsapp.handler import WhatsAppHandler
    print("[PASS] app.connectors.whatsapp.handler.WhatsAppHandler")
    
    from app.connectors.opera.parser import OperaParser
    print("[PASS] app.connectors.opera.parser.OperaParser")

    from app.connectors.opera.mock import MockOperaGenerator
    print("[PASS] app.connectors.opera.mock.MockOperaGenerator")

    from config.settings import settings
    print(f"[PASS] config.settings (Project: {settings.PROJECT_NAME})")
    
    print("\nAll imports successful!")
    
except Exception as e:
    print(f"\n[FAIL] Import failed: {e}")
    sys.exit(1)
