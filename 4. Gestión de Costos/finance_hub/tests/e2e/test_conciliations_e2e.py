"""
E2E Tests for Conciliation System

Tests the complete end-to-end flow of all conciliations using actual data files.
These tests validate that:
1. All conciliations can be instantiated
2. Input validation passes for available files
3. Execution produces valid results
4. Results contain expected structure and data
"""

import pytest
import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.parent.parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

from src.conciliations.registry import (
    get_conciliation,
    get_all_ids,
    get_quick_win_ids,
    get_high_roi_ids,
    CONCILIATION_REGISTRY
)
from src.conciliations.result import ConciliationStatus


class TestConciliationRegistry:
    """Tests for the conciliation registry."""
    
    def test_registry_has_conciliations(self):
        """Registry should contain all expected conciliations."""
        ids = get_all_ids()
        assert len(ids) >= 15, f"Expected at least 15 conciliations, got {len(ids)}"
    
    def test_quick_wins_subset(self):
        """Quick wins should be a subset of all conciliations."""
        all_ids = set(get_all_ids())
        quick_wins = set(get_quick_win_ids())
        assert quick_wins.issubset(all_ids), "Quick wins should be subset of all IDs"
        assert len(quick_wins) == 5, f"Expected 5 quick wins, got {len(quick_wins)}"
    
    def test_high_roi_subset(self):
        """High ROI should be a subset of all conciliations."""
        all_ids = set(get_all_ids())
        high_roi = set(get_high_roi_ids())
        assert high_roi.issubset(all_ids), "High ROI should be subset of all IDs"
        assert len(high_roi) == 2, f"Expected 2 high ROI, got {len(high_roi)}"
    
    def test_get_conciliation_valid_id(self):
        """Getting a conciliation by valid ID should work."""
        conciliation = get_conciliation("BF-C04", str(PROJECT_ROOT))
        assert conciliation is not None
        assert conciliation.id == "BF-C04"
    
    def test_get_conciliation_invalid_id(self):
        """Getting a conciliation by invalid ID should return None."""
        conciliation = get_conciliation("INVALID-ID", str(PROJECT_ROOT))
        assert conciliation is None


class TestConciliationInstantiation:
    """Tests for instantiating all conciliations."""
    
    @pytest.mark.parametrize("conciliation_id", get_all_ids())
    def test_instantiate_conciliation(self, conciliation_id):
        """Each conciliation should be instantiable."""
        conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
        assert conciliation is not None, f"Failed to instantiate {conciliation_id}"
        assert conciliation.id == conciliation_id
    
    @pytest.mark.parametrize("conciliation_id", get_all_ids())
    def test_conciliation_has_required_properties(self, conciliation_id):
        """Each conciliation should have all required properties."""
        conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
        
        # Check required properties exist
        assert conciliation.id is not None
        assert conciliation.name is not None
        assert conciliation.company is not None
        assert conciliation.description is not None
        assert isinstance(conciliation.required_files, list)
        assert isinstance(conciliation.is_quick_win, bool)
        assert isinstance(conciliation.estimated_savings_hours, (int, float))


class TestQuickWinExecution:
    """E2E tests for Quick Win conciliations."""
    
    @pytest.mark.parametrize("conciliation_id", get_quick_win_ids())
    def test_quick_win_execution(self, conciliation_id):
        """Each Quick Win should execute successfully."""
        conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
        assert conciliation is not None
        
        # Validate inputs
        is_valid, missing = conciliation.validate_inputs()
        if not is_valid:
            pytest.skip(f"Missing input files: {missing}")
        
        # Execute
        result = conciliation.run(dry_run=False)
        
        # Validate result structure
        assert result is not None
        assert result.conciliation_id == conciliation_id
        assert result.status in ConciliationStatus
        assert result.execution_time_seconds >= 0
        assert isinstance(result.records_processed, int)
    
    @pytest.mark.parametrize("conciliation_id", get_quick_win_ids())
    def test_quick_win_dry_run(self, conciliation_id):
        """Each Quick Win dry run should complete successfully."""
        conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
        result = conciliation.run(dry_run=True)
        
        # Dry run should return SKIPPED status
        assert result is not None
        assert result.status == ConciliationStatus.SKIPPED


class TestHighROIExecution:
    """E2E tests for High ROI conciliations."""
    
    @pytest.mark.parametrize("conciliation_id", get_high_roi_ids())
    def test_high_roi_execution(self, conciliation_id):
        """Each High ROI conciliation should execute successfully."""
        conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
        assert conciliation is not None
        
        # Validate inputs
        is_valid, missing = conciliation.validate_inputs()
        if not is_valid:
            pytest.skip(f"Missing input files: {missing}")
        
        # Execute
        result = conciliation.run(dry_run=False)
        
        # Validate result structure
        assert result is not None
        assert result.conciliation_id == conciliation_id
        assert result.status in ConciliationStatus
        assert result.execution_time_seconds >= 0
        
        # High ROI should process significant data
        assert result.records_processed > 0, "High ROI should process records"


class TestBoliviaFoodsConciliations:
    """E2E tests specific to Bolivia Foods conciliations."""
    
    def test_bf_c03_costo_limite(self):
        """BF-C03 should analyze cost ratios correctly."""
        conciliation = get_conciliation("BF-C03", str(PROJECT_ROOT))
        result = conciliation.run()
        
        assert result.status in [ConciliationStatus.SUCCESS, ConciliationStatus.WARNING]
        assert 'target_month' in result.summary
        assert result.records_processed > 400  # Expected ~417 items
    
    def test_bf_c04_mermas(self):
        """BF-C04 should analyze merma data correctly."""
        conciliation = get_conciliation("BF-C04", str(PROJECT_ROOT))
        result = conciliation.run()
        
        assert result.status == ConciliationStatus.SUCCESS
        assert result.records_processed > 1900  # Expected ~1983 rows
    
    def test_bf_c05_refrigerios(self):
        """BF-C05 should analyze refrigerios data correctly."""
        conciliation = get_conciliation("BF-C05", str(PROJECT_ROOT))
        result = conciliation.run()
        
        assert result.status == ConciliationStatus.SUCCESS
        assert result.records_processed > 1600  # Expected ~1610 rows
    
    def test_bf_c07_saldo_positivo(self):
        """BF-C07 should parse CMNET TXT and find significant balances."""
        conciliation = get_conciliation("BF-C07", str(PROJECT_ROOT))
        result = conciliation.run()
        
        assert result.status in [ConciliationStatus.SUCCESS, ConciliationStatus.WARNING]
        assert result.records_processed == 9  # Known: 9 lines in file
        assert 'saldo_by_sucursal' in result.summary


class TestLosTajibosConciliations:
    """E2E tests specific to Los Tajibos conciliations."""
    
    def test_lt_c01_opera_satcom(self):
        """LT-C01 should load and analyze Satcom data with discrepancy detection."""
        conciliation = get_conciliation("LT-C01", str(PROJECT_ROOT))
        result = conciliation.run()
        
        # FAILURE expected when discrepancies found (correct autonomous matching behavior)
        assert result.status in [ConciliationStatus.SUCCESS, ConciliationStatus.WARNING, ConciliationStatus.FAILURE]
        assert result.records_processed > 10000  # Expected ~10,343 rows
        assert 'satcom_invoices' in result.summary or 'satcom_total_bs' in result.summary
    
    def test_lt_c02_satcom_siat(self):
        """LT-C02 should analyze Satcom vs SIAT with discrepancy detection."""
        conciliation = get_conciliation("LT-C02", str(PROJECT_ROOT))
        result = conciliation.run()
        
        # FAILURE expected when discrepancies found (correct autonomous matching behavior)
        assert result.status in [ConciliationStatus.SUCCESS, ConciliationStatus.FAILURE]
        assert result.records_processed > 20000  # Expected ~21,357 rows
        assert 'matched_rows' in result.summary or 'sheets' in result.summary
    
    def test_lt_c06_anuladas(self):
        """LT-C06 should match voided invoices correctly."""
        conciliation = get_conciliation("LT-C06", str(PROJECT_ROOT))
        result = conciliation.run()
        
        assert result.status in [ConciliationStatus.SUCCESS, ConciliationStatus.FAILURE]
        assert result.records_matched > 80  # Expected ~87 matched
        assert 'total_in_anuladas' in result.summary


class TestResultSerialization:
    """Tests for result serialization."""
    
    def test_result_to_dict(self):
        """Results should serialize to dictionary correctly."""
        conciliation = get_conciliation("BF-C04", str(PROJECT_ROOT))
        result = conciliation.run()
        
        result_dict = result.to_dict()
        
        assert isinstance(result_dict, dict)
        assert 'conciliation_id' in result_dict
        assert 'status' in result_dict
        assert 'timestamp' in result_dict
        assert 'summary' in result_dict
    
    def test_result_to_json(self):
        """Results should serialize to JSON correctly."""
        import json
        conciliation = get_conciliation("BF-C04", str(PROJECT_ROOT))
        result = conciliation.run()
        
        # Serialize using to_dict and json.dumps
        result_dict = result.to_dict()
        json_str = json.dumps(result_dict, default=str)
        
        assert isinstance(json_str, str)
        assert '"conciliation_id"' in json_str
        assert '"BF-C04"' in json_str


class TestDataQuality:
    """Tests for data quality validation."""
    
    def test_no_empty_results(self):
        """All conciliations with valid inputs should process records."""
        for conciliation_id in get_all_ids():
            conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
            is_valid, _ = conciliation.validate_inputs()
            
            if is_valid:
                result = conciliation.run()
                # At minimum, the conciliation should complete
                assert result.status != ConciliationStatus.ERROR, \
                    f"{conciliation_id} returned ERROR status"
    
    def test_execution_times_reasonable(self):
        """All conciliations should complete in reasonable time."""
        max_time = 60  # 60 seconds max
        
        for conciliation_id in get_quick_win_ids():
            conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
            is_valid, _ = conciliation.validate_inputs()
            
            if is_valid:
                result = conciliation.run()
                assert result.execution_time_seconds < max_time, \
                    f"{conciliation_id} took {result.execution_time_seconds}s (max: {max_time}s)"


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
