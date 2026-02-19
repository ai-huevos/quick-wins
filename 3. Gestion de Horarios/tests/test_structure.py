"""
Pytest tests for module structure verification.
"""
import sys
import os

# Add root to sys.path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_import_labor_law_validator():
    """Test that LaborLawValidator can be imported."""
    from app.core.rules.labor_law import LaborLawValidator
    assert LaborLawValidator is not None


def test_import_housekeeping_optimizer():
    """Test that HousekeepingOptimizer can be imported."""
    from app.core.optimization.occupancy import HousekeepingOptimizer
    assert HousekeepingOptimizer is not None


def test_import_schedule_generator():
    """Test that ScheduleGenerator can be imported."""
    from app.core.optimization.scheduler import ScheduleGenerator
    assert ScheduleGenerator is not None


def test_import_attendance_variance_checker():
    """Test that AttendanceVarianceChecker can be imported."""
    from app.core.payroll.variance import AttendanceVarianceChecker
    assert AttendanceVarianceChecker is not None


def test_import_whatsapp_handler():
    """Test that WhatsAppHandler can be imported."""
    from app.connectors.whatsapp.handler import WhatsAppHandler
    assert WhatsAppHandler is not None


def test_import_opera_parser():
    """Test that OperaParser can be imported."""
    from app.connectors.opera.parser import OperaParser
    assert OperaParser is not None


def test_import_mock_opera_generator():
    """Test that MockOperaGenerator can be imported."""
    from app.connectors.opera.mock import MockOperaGenerator
    assert MockOperaGenerator is not None


def test_import_settings():
    """Test that settings can be imported."""
    from config.settings import settings
    assert settings is not None
    assert settings.PROJECT_NAME == "Gestion de Horarios API"
