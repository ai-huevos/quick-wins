"""
Pytest tests for HousekeepingOptimizer (occupancy-based optimization).
"""
import sys
import os
import pandas as pd
import tempfile
import math

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.optimization.occupancy import HousekeepingOptimizer


def test_optimizer_initialization_default():
    """Test optimizer initialization with default parameters."""
    optimizer = HousekeepingOptimizer()
    assert optimizer.time_departure == 45
    assert optimizer.time_stayover == 25
    assert optimizer.shift_hours == 8


def test_optimizer_initialization_custom():
    """Test optimizer initialization with custom parameters."""
    optimizer = HousekeepingOptimizer(time_departure=60, time_stayover=30, shift_hours=7)
    assert optimizer.time_departure == 60
    assert optimizer.time_stayover == 30
    assert optimizer.shift_hours == 7


def test_calculate_only_vacant_dirty():
    """Test calculation with only vacant dirty rooms."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103],
        'Housekeeping Status': ['Dirty', 'Dirty', 'Clean'],
        'Front Office Status': ['Vacant', 'Vacant', 'Vacant']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert result['vacant_dirty'] == 2
    assert result['occupied_dirty'] == 0
    assert result['total_service_hours_needed'] == round((2 * 45) / 60, 2)  # 1.5 hours
    assert result['staff_needed_count'] == math.ceil(1.5 / 8)  # 1 staff


def test_calculate_only_occupied_dirty():
    """Test calculation with only occupied dirty rooms."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103],
        'Housekeeping Status': ['Dirty', 'Dirty', 'Clean'],
        'Front Office Status': ['Occupied', 'Occupied', 'Occupied']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert result['vacant_dirty'] == 0
    assert result['occupied_dirty'] == 2
    assert result['total_service_hours_needed'] == round((2 * 25) / 60, 2)  # ~0.83 hours
    assert result['staff_needed_count'] == 1


def test_calculate_mixed_rooms():
    """Test calculation with both vacant and occupied dirty rooms."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103, 104, 105],
        'Housekeeping Status': ['Dirty', 'Dirty', 'Dirty', 'Clean', 'Inspected'],
        'Front Office Status': ['Vacant', 'Vacant', 'Occupied', 'Vacant', 'Occupied']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert result['vacant_dirty'] == 2
    assert result['occupied_dirty'] == 1
    total_mins = (2 * 45) + (1 * 25)  # 115 minutes
    assert result['total_service_hours_needed'] == round(total_mins / 60, 2)
    assert result['staff_needed_count'] == math.ceil((total_mins / 60) / 8)


def test_calculate_no_dirty_rooms():
    """Test calculation with no dirty rooms."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103],
        'Housekeeping Status': ['Clean', 'Inspected', 'Clean'],
        'Front Office Status': ['Vacant', 'Occupied', 'Vacant']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert result['vacant_dirty'] == 0
    assert result['occupied_dirty'] == 0
    assert result['total_service_hours_needed'] == 0.0
    assert result['staff_needed_count'] == 0
    assert result['avg_rooms_per_staff'] == 0


def test_calculate_missing_columns():
    """Test error handling when required columns are missing."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102],
        'Status': ['Dirty', 'Clean']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert result['status'] == 'ERROR'
    assert 'error' in result
    assert 'Missing required columns' in result['error']


def test_calculate_from_file():
    """Test calculation from Excel file."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103],
        'Housekeeping Status': ['Dirty', 'Dirty', 'Clean'],
        'Front Office Status': ['Vacant', 'Occupied', 'Vacant']
    })
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.xlsx', delete=False) as f:
        temp_file = f.name
    
    try:
        df.to_excel(temp_file, index=False)
        result = optimizer.calculate_from_file(temp_file)
        
        assert 'error' not in result
        assert result['vacant_dirty'] == 1
        assert result['occupied_dirty'] == 1
    finally:
        if os.path.exists(temp_file):
            os.remove(temp_file)


def test_calculate_from_invalid_file():
    """Test error handling with invalid file."""
    optimizer = HousekeepingOptimizer()
    
    result = optimizer.calculate_from_file('nonexistent_file.xlsx')
    
    assert result['status'] == 'ERROR'
    assert 'error' in result


def test_calculate_parameters_in_result():
    """Test that parameters are included in result."""
    optimizer = HousekeepingOptimizer(time_departure=50, time_stayover=30)
    
    df = pd.DataFrame({
        'Room': [101],
        'Housekeeping Status': ['Dirty'],
        'Front Office Status': ['Vacant']
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    assert 'parameters' in result
    assert result['parameters']['mins_per_departure'] == 50
    assert result['parameters']['mins_per_stayover'] == 30


def test_calculate_avg_rooms_per_staff():
    """Test calculation of average rooms per staff member."""
    optimizer = HousekeepingOptimizer()
    
    df = pd.DataFrame({
        'Room': [101, 102, 103, 104, 105, 106],
        'Housekeeping Status': ['Dirty'] * 6,
        'Front Office Status': ['Vacant'] * 6
    })
    
    result = optimizer.calculate_from_dataframe(df)
    
    # 6 rooms, should need ceil((6*45/60)/8) = ceil(0.5625) = 1 staff
    assert result['staff_needed_count'] == 1
    assert result['avg_rooms_per_staff'] == 6.0  # 6 rooms / 1 staff
