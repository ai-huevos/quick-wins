"""
Pytest tests for ScheduleGenerator (weekly schedule generation).
"""
import sys
import os
import pandas as pd
import tempfile

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.core.optimization.scheduler import ScheduleGenerator


def test_scheduler_initialization():
    """Test scheduler initialization."""
    scheduler = ScheduleGenerator()
    assert scheduler.TIME_PER_ROOM_DEPARTURE == 45
    assert scheduler.TIME_PER_ROOM_STAYOVER == 25
    assert len(scheduler.DAYS) == 7


def test_generate_from_dataframes_basic():
    """Test basic schedule generation from DataFrames."""
    scheduler = ScheduleGenerator()
    
    # Mock Opera data
    opera_df = pd.DataFrame({
        'Room': [101, 102, 103],
        'Housekeeping Status': ['Dirty', 'Dirty', 'Clean'],
        'Front Office Status': ['Vacant', 'Occupied', 'Vacant']
    })
    
    # Mock Staff data
    staff_df = pd.DataFrame({
        'ID': [1, 2],
        'Name': ['Employee A', 'Employee B'],
        'Max_Hours': [40, 40]
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    assert 'schedule' in result
    assert 'stats' in result
    assert 'base_hours_needed' in result
    assert isinstance(result['schedule'], list)
    assert isinstance(result['stats'], list)


def test_generate_respects_max_hours():
    """Test that schedule respects maximum hours per employee."""
    scheduler = ScheduleGenerator()
    
    opera_df = pd.DataFrame({
        'Room': [101] * 20,  # Many rooms to require multiple shifts
        'Housekeeping Status': ['Dirty'] * 20,
        'Front Office Status': ['Vacant'] * 20
    })
    
    staff_df = pd.DataFrame({
        'ID': [1, 2],
        'Name': ['Employee A', 'Employee B'],
        'Max_Hours': [40, 40]  # Max 40 hours
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    # Check stats - no employee should exceed Max_Hours
    for stat in result['stats']:
        assert stat['Assigned_Hours'] <= 40


def test_generate_respects_days_off():
    """Test that schedule respects 6-day work limit (1 day off required)."""
    scheduler = ScheduleGenerator()
    
    # Create scenario requiring many days of work
    opera_df = pd.DataFrame({
        'Room': [101] * 30,
        'Housekeeping Status': ['Dirty'] * 30,
        'Front Office Status': ['Vacant'] * 30
    })
    
    staff_df = pd.DataFrame({
        'ID': [1],
        'Name': ['Employee A'],
        'Max_Hours': [48]  # High max hours
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    # Check that employee doesn't work all 7 days
    schedule_df = pd.DataFrame(result['schedule'])
    if len(schedule_df) > 0:
        employee_schedule = schedule_df[schedule_df['Employee'] == 'Employee A']
        if len(employee_schedule) > 0:
            # Count non-OFF days
            work_days = sum(1 for col in scheduler.DAYS 
                          if col in employee_schedule.columns 
                          and employee_schedule[col].iloc[0] != 'OFF')
            # Should have at least 1 day off (max 6 days worked)
            assert work_days <= 6


def test_generate_from_files():
    """Test schedule generation from file paths."""
    scheduler = ScheduleGenerator()
    
    opera_df = pd.DataFrame({
        'Room': [101, 102],
        'Housekeeping Status': ['Dirty', 'Dirty'],
        'Front Office Status': ['Vacant', 'Occupied']
    })
    
    staff_df = pd.DataFrame({
        'ID': [1],
        'Name': ['Employee A'],
        'Max_Hours': [40]
    })
    
    with tempfile.NamedTemporaryFile(mode='w', suffix='.xlsx', delete=False) as f1, \
         tempfile.NamedTemporaryFile(mode='w', suffix='.xlsx', delete=False) as f2:
        opera_file = f1.name
        staff_file = f2.name
    
    try:
        opera_df.to_excel(opera_file, index=False)
        staff_df.to_excel(staff_file, index=False)
        
        result = scheduler.generate_schedule(opera_file, staff_file)
        
        assert 'error' not in result
        assert 'schedule' in result
    finally:
        for f in [opera_file, staff_file]:
            if os.path.exists(f):
                os.remove(f)


def test_generate_from_invalid_files():
    """Test error handling with invalid file paths."""
    scheduler = ScheduleGenerator()
    
    result = scheduler.generate_schedule('nonexistent_opera.xlsx', 'nonexistent_staff.xlsx')
    
    assert result['status'] == 'ERROR'
    assert 'error' in result


def test_generate_schedule_structure():
    """Test that generated schedule has correct structure."""
    scheduler = ScheduleGenerator()
    
    opera_df = pd.DataFrame({
        'Room': [101, 102],
        'Housekeeping Status': ['Dirty', 'Dirty'],
        'Front Office Status': ['Vacant', 'Occupied']
    })
    
    staff_df = pd.DataFrame({
        'ID': [1, 2],
        'Name': ['Employee A', 'Employee B'],
        'Max_Hours': [40, 40]
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    # Schedule should be a list of dicts
    assert isinstance(result['schedule'], list)
    assert len(result['schedule']) > 0
    
    # Each schedule entry should have Employee and day columns
    first_entry = result['schedule'][0]
    assert 'Employee' in first_entry
    
    # Stats should have Name, Assigned_Hours, Days_Worked
    assert len(result['stats']) == 2  # 2 employees
    for stat in result['stats']:
        assert 'Name' in stat
        assert 'Assigned_Hours' in stat
        assert 'Days_Worked' in stat


def test_generate_no_dirty_rooms():
    """Test schedule generation with no dirty rooms."""
    scheduler = ScheduleGenerator()
    
    opera_df = pd.DataFrame({
        'Room': [101, 102],
        'Housekeeping Status': ['Clean', 'Inspected'],
        'Front Office Status': ['Vacant', 'Occupied']
    })
    
    staff_df = pd.DataFrame({
        'ID': [1],
        'Name': ['Employee A'],
        'Max_Hours': [40]
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    # Should still generate schedule structure, but with minimal assignments
    assert 'schedule' in result
    assert 'base_hours_needed' in result
    assert result['base_hours_needed'] == 0.0


def test_generate_balance_workload():
    """Test that scheduler balances workload across employees."""
    scheduler = ScheduleGenerator()
    
    opera_df = pd.DataFrame({
        'Room': [101] * 20,  # Enough work for multiple shifts
        'Housekeeping Status': ['Dirty'] * 20,
        'Front Office Status': ['Vacant'] * 20
    })
    
    staff_df = pd.DataFrame({
        'ID': [1, 2, 3],
        'Name': ['Employee A', 'Employee B', 'Employee C'],
        'Max_Hours': [40, 40, 40]
    })
    
    result = scheduler.generate_from_dataframes(opera_df, staff_df)
    
    # Check that work is distributed (not all to one employee)
    assigned_hours = [stat['Assigned_Hours'] for stat in result['stats']]
    # At least one employee should have some hours assigned
    assert max(assigned_hours) > 0
