"""
ConciliationResult - Standardized output format for all conciliations.
"""

from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
from datetime import datetime
from enum import Enum


class ConciliationStatus(Enum):
    """Status codes for conciliation results."""
    SUCCESS = "success"           # All validations passed
    WARNING = "warning"           # Passed with alerts
    FAILURE = "failure"           # Validation failures found
    ERROR = "error"               # Execution error (missing files, etc.)
    SKIPPED = "skipped"           # Conciliation skipped (missing data)


@dataclass
class ConciliationResult:
    """
    Standardized result object returned by all conciliation scripts.
    
    Attributes:
        conciliation_id: The ID of the conciliation (e.g., "BF-C04")
        status: Overall status (SUCCESS, WARNING, FAILURE, ERROR)
        message: Human-readable summary message
        records_processed: Number of records analyzed
        records_matched: Number of successfully matched/valid records
        records_flagged: Number of records with issues
        alerts: List of specific issues found
        summary: Dictionary with summary statistics
        execution_time_seconds: How long the conciliation took
        timestamp: When the conciliation was run
    """
    conciliation_id: str
    status: ConciliationStatus
    message: str
    records_processed: int = 0
    records_matched: int = 0
    records_flagged: int = 0
    alerts: List[Dict[str, Any]] = field(default_factory=list)
    summary: Dict[str, Any] = field(default_factory=dict)
    execution_time_seconds: float = 0.0
    timestamp: datetime = field(default_factory=datetime.now)
    
    @property
    def success(self) -> bool:
        """Returns True if status is SUCCESS or WARNING."""
        return self.status in (ConciliationStatus.SUCCESS, ConciliationStatus.WARNING)
    
    @property
    def match_rate(self) -> float:
        """Calculate match rate as percentage."""
        if self.records_processed == 0:
            return 0.0
        return (self.records_matched / self.records_processed) * 100
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary for JSON serialization."""
        return {
            'conciliation_id': self.conciliation_id,
            'status': self.status.value,
            'message': self.message,
            'records_processed': self.records_processed,
            'records_matched': self.records_matched,
            'records_flagged': self.records_flagged,
            'match_rate_pct': round(self.match_rate, 2),
            'alerts': self.alerts,
            'summary': self.summary,
            'execution_time_seconds': round(self.execution_time_seconds, 3),
            'timestamp': self.timestamp.isoformat()
        }
    
    def __str__(self) -> str:
        """Pretty print the result."""
        status_emoji = {
            ConciliationStatus.SUCCESS: "✅",
            ConciliationStatus.WARNING: "⚠️",
            ConciliationStatus.FAILURE: "❌",
            ConciliationStatus.ERROR: "🔴",
            ConciliationStatus.SKIPPED: "⏭️"
        }
        emoji = status_emoji.get(self.status, "❓")
        
        return (
            f"{emoji} [{self.conciliation_id}] {self.status.value.upper()}\n"
            f"   {self.message}\n"
            f"   Processed: {self.records_processed} | "
            f"Matched: {self.records_matched} | "
            f"Flagged: {self.records_flagged}\n"
            f"   Match Rate: {self.match_rate:.1f}% | "
            f"Time: {self.execution_time_seconds:.2f}s"
        )
