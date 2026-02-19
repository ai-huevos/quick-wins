"""
Pytest tests for labor law validation.
"""
import sys
import os
import pandas as pd
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.rules.labor_law import LaborLawValidator


def test_validator_initialization():
    """Test that validator can be initialized."""
    validator = LaborLawValidator()
    assert validator is not None


def test_validate_under_limit():
    """Test validation of schedule under 48 hour limit."""
    validator = LaborLawValidator()
    
    # Create a temporary schedule file matching the validator's expected format
    # Validator expects: header row with "LUNES", then data rows
    with tempfile.NamedTemporaryFile(mode='w', suffix='.xlsx', delete=False) as f:
        temp_file = f.name
    
    try:
        # Create DataFrame matching expected format
        # Row 0: Header with "Colaborador", "LUNES", "Hs", "MARTES", "Hs", etc.
        data_rows = []
        # Header row
        header = ["ID", "Colaborador", "LUNES", "Hs", "MARTES", "Hs", "MIERCOLES", "Hs", 
                  "JUEVES", "Hs", "VIERNES", "Hs", "SABADO", "Hs", "DOMINGO", "Hs"]
        data_rows.append(header)
        # Empty row (validator expects data to start 2 rows after header)
        data_rows.append([""] * len(header))
        # Data row: 40 hours total (8h x 5 days)
        data_rows.append([1, "Test Employee", "08:00-16:00", 8, "08:00-16:00", 8, 
                         "08:00-16:00", 8, "08:00-16:00", 8, "08:00-16:00", 8, 
                         "LIBRE", 0, "LIBRE", 0])
        
        df = pd.DataFrame(data_rows)
        df.to_excel(temp_file, header=False, index=False)
        
        results = validator.validate_file(temp_file)
        
        assert len(results) > 0
        # Should pass validation (40h < 48h limit)
        employee_result = next((r for r in results if 'Test Employee' in r.get('Employee', '')), None)
        assert employee_result is not None
        assert employee_result.get('Status') == 'PASS' or len(employee_result.get('Violations', '')) == 0
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)


def test_validate_over_limit():
    """Test validation of schedule over 48 hour limit."""
    validator = LaborLawValidator()
    
    # Create a schedule with 56 hours (over limit)
    with tempfile.NamedTemporaryFile(mode='w', suffix='.xlsx', delete=False) as f:
        temp_file = f.name
    
    try:
        # Create DataFrame matching expected format
        data_rows = []
        # Header row
        header = ["ID", "Colaborador", "LUNES", "Hs", "MARTES", "Hs", "MIERCOLES", "Hs", 
                  "JUEVES", "Hs", "VIERNES", "Hs", "SABADO", "Hs", "DOMINGO", "Hs"]
        data_rows.append(header)
        # Empty row
        data_rows.append([""] * len(header))
        # Data row: 56 hours total (8h x 7 days) - OVER LIMIT
        data_rows.append([2, "Overworked Employee", "08:00-16:00", 8, "08:00-16:00", 8, 
                         "08:00-16:00", 8, "08:00-16:00", 8, "08:00-16:00", 8, 
                         "08:00-16:00", 8, "08:00-16:00", 8])
        
        df = pd.DataFrame(data_rows)
        df.to_excel(temp_file, header=False, index=False)
        
        results = validator.validate_file(temp_file)
        
        assert len(results) > 0
        # Should detect violation (56h > 48h limit)
        employee_result = next((r for r in results if 'Overworked Employee' in r.get('Employee', '')), None)
        assert employee_result is not None
        # Check if violation is detected
        assert employee_result.get('Status') == 'FAIL' or '48' in str(employee_result.get('Violations', ''))
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)
