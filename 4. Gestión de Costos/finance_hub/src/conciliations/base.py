"""
BaseConciliation - Abstract base class for all conciliation scripts.

All 14 conciliations inherit from this class to ensure consistent interface.
"""

import os
import logging
import time
from abc import ABC, abstractmethod
from typing import List, Dict, Any, Optional
from pathlib import Path

from .result import ConciliationResult, ConciliationStatus


logger = logging.getLogger(__name__)


class BaseConciliation(ABC):
    """
    Abstract base class that all conciliation scripts must inherit.
    
    Provides common functionality:
    - File path resolution
    - Input validation
    - Logging setup
    - Result formatting
    - Execution timing
    """
    
    def __init__(self, base_path: str):
        """
        Initialize the conciliation.
        
        Args:
            base_path: Root path of the finance_hub project
        """
        self.base_path = Path(base_path)
        self.data_path = self.base_path / "data" / "raw"
        self.reports_path = self.base_path / "data" / "reports" / "conciliations"
        
        # Ensure reports directory exists
        self.reports_path.mkdir(parents=True, exist_ok=True)
        
        self._start_time: Optional[float] = None
    
    # ─────────────────────────────────────────────────────────────────
    # Abstract properties - Must be implemented by subclasses
    # ─────────────────────────────────────────────────────────────────
    
    @property
    @abstractmethod
    def id(self) -> str:
        """
        Unique identifier for this conciliation.
        Example: "BF-C04" or "LT-C01"
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """
        Human-readable name for this conciliation.
        Example: "Alertas Merma vs Histórico"
        """
        pass
    
    @property
    @abstractmethod
    def company(self) -> str:
        """
        Company this conciliation belongs to.
        Returns: "Bolivia Foods" or "Los Tajibos"
        """
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """
        Detailed description of what this conciliation validates.
        """
        pass
    
    @property
    @abstractmethod
    def required_files(self) -> List[str]:
        """
        List of file paths (relative to data/raw/{company}/) required.
        Example: ["BOLIVIAN FOODS/2. Kardex Octubre 2025.xlsx"]
        """
        pass
    
    @property
    def is_quick_win(self) -> bool:
        """Override to True if this is a Quick Win (simple, high ROI)."""
        return False
    
    @property
    def estimated_savings_hours(self) -> float:
        """Override to indicate monthly hours saved by automating."""
        return 0.0
    
    # ─────────────────────────────────────────────────────────────────
    # Abstract methods - Must be implemented by subclasses
    # ─────────────────────────────────────────────────────────────────
    
    @abstractmethod
    def _execute(self) -> ConciliationResult:
        """
        Execute the conciliation logic.
        
        This is the main method where the actual validation happens.
        Subclasses must implement this method.
        
        Returns:
            ConciliationResult with status, metrics, and alerts
        """
        pass
    
    # ─────────────────────────────────────────────────────────────────
    # Public methods
    # ─────────────────────────────────────────────────────────────────
    
    def validate_inputs(self) -> tuple[bool, List[str]]:
        """
        Validate that all required input files exist.
        
        Returns:
            Tuple of (is_valid, list_of_missing_files)
        """
        missing_files = []
        company_folder = "bolivia_foods" if self.company == "Bolivia Foods" else "los_tajibos"
        
        for file_path in self.required_files:
            full_path = self.data_path / company_folder / file_path
            if not full_path.exists():
                missing_files.append(str(full_path))
                logger.warning(f"[{self.id}] Missing required file: {full_path}")
        
        return len(missing_files) == 0, missing_files
    
    def run(self, dry_run: bool = False) -> ConciliationResult:
        """
        Execute the conciliation with timing and error handling.
        
        Args:
            dry_run: If True, only validate inputs without executing
            
        Returns:
            ConciliationResult with status and details
        """
        logger.info(f"[{self.id}] Starting: {self.name}")
        self._start_time = time.time()
        
        try:
            # Validate inputs first
            is_valid, missing_files = self.validate_inputs()
            
            if not is_valid:
                return self._create_result(
                    status=ConciliationStatus.ERROR,
                    message=f"Missing {len(missing_files)} required file(s)",
                    alerts=[{"type": "MISSING_FILE", "file": f} for f in missing_files]
                )
            
            if dry_run:
                return self._create_result(
                    status=ConciliationStatus.SKIPPED,
                    message="Dry run - inputs validated, execution skipped"
                )
            
            # Execute the actual conciliation
            result = self._execute()
            
            # Ensure execution time is set
            result.execution_time_seconds = time.time() - self._start_time
            
            logger.info(f"[{self.id}] Completed: {result.status.value}")
            return result
            
        except Exception as e:
            logger.exception(f"[{self.id}] Execution error: {e}")
            return self._create_result(
                status=ConciliationStatus.ERROR,
                message=f"Execution error: {str(e)}"
            )
    
    def get_file_path(self, relative_path: str) -> Path:
        """
        Get full path to a data file.
        
        Args:
            relative_path: Path relative to data/raw/{company}/
            
        Returns:
            Full Path object
        """
        company_folder = "bolivia_foods" if self.company == "Bolivia Foods" else "los_tajibos"
        return self.data_path / company_folder / relative_path
    
    def info(self) -> Dict[str, Any]:
        """Return metadata about this conciliation."""
        return {
            "id": self.id,
            "name": self.name,
            "company": self.company,
            "description": self.description,
            "required_files": self.required_files,
            "is_quick_win": self.is_quick_win,
            "estimated_savings_hours": self.estimated_savings_hours
        }
    
    # ─────────────────────────────────────────────────────────────────
    # Helper methods
    # ─────────────────────────────────────────────────────────────────
    
    def _create_result(
        self,
        status: ConciliationStatus,
        message: str,
        records_processed: int = 0,
        records_matched: int = 0,
        records_flagged: int = 0,
        alerts: Optional[List[Dict[str, Any]]] = None,
        summary: Optional[Dict[str, Any]] = None
    ) -> ConciliationResult:
        """Helper to create a ConciliationResult with timing."""
        execution_time = time.time() - self._start_time if self._start_time else 0.0
        
        return ConciliationResult(
            conciliation_id=self.id,
            status=status,
            message=message,
            records_processed=records_processed,
            records_matched=records_matched,
            records_flagged=records_flagged,
            alerts=alerts or [],
            summary=summary or {},
            execution_time_seconds=execution_time
        )
    
    def __repr__(self) -> str:
        quick_win = " 🟢" if self.is_quick_win else ""
        return f"<{self.id}: {self.name}{quick_win}>"
