#!/usr/bin/env python3
"""
Finance Hub - Conciliation Runner CLI

Run individual conciliations or groups of conciliations from the command line.

Usage:
    python run_conciliation.py --id BF-C04          # Run single conciliation
    python run_conciliation.py --list               # List all conciliations
    python run_conciliation.py --quick-wins         # Run all Quick Wins
    python run_conciliation.py --company "Bolivia Foods"  # Run all for company
    python run_conciliation.py --id BF-C04 --dry-run     # Validate inputs only
    python run_conciliation.py --all                # Run all conciliations
"""

import argparse
import json
import logging
import os
import sys
from datetime import datetime
from pathlib import Path
from typing import List

# Add project root to path
PROJECT_ROOT = Path(__file__).parent.absolute()
sys.path.insert(0, str(PROJECT_ROOT))

from config.logging_config import setup_logging
from src.conciliations.registry import (
    get_conciliation,
    list_conciliations,
    get_all_ids,
    get_quick_win_ids,
    get_high_roi_ids,
    get_ids_by_company,
    CONCILIATION_REGISTRY
)
from src.conciliations.result import ConciliationResult


def setup_argparser() -> argparse.ArgumentParser:
    """Configure command line argument parser."""
    parser = argparse.ArgumentParser(
        description="Finance Hub - Conciliation Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --list                    List all available conciliations
  %(prog)s --id BF-C04               Run single conciliation BF-C04
  %(prog)s --id BF-C04 --dry-run     Validate inputs without running
  %(prog)s --quick-wins              Run all Quick Win conciliations
  %(prog)s --company "Bolivia Foods" Run all Bolivia Foods conciliations
  %(prog)s --all                     Run ALL conciliations
  %(prog)s --high-roi                Run high-ROI conciliations (LT-C01, LT-C02)
        """
    )
    
    # Mutually exclusive run modes
    mode_group = parser.add_mutually_exclusive_group(required=True)
    mode_group.add_argument(
        "--id", "-i",
        type=str,
        help="Run a specific conciliation by ID (e.g., BF-C04, LT-C01)"
    )
    mode_group.add_argument(
        "--list", "-l",
        action="store_true",
        help="List all available conciliations"
    )
    mode_group.add_argument(
        "--quick-wins", "-q",
        action="store_true",
        help="Run all Quick Win conciliations"
    )
    mode_group.add_argument(
        "--high-roi",
        action="store_true",
        help="Run high-ROI conciliations (LT-C01, LT-C02)"
    )
    mode_group.add_argument(
        "--company", "-c",
        type=str,
        help="Run all conciliations for a company ('Bolivia Foods' or 'Los Tajibos')"
    )
    mode_group.add_argument(
        "--all", "-a",
        action="store_true",
        help="Run ALL conciliations"
    )
    
    # Options
    parser.add_argument(
        "--dry-run", "-d",
        action="store_true",
        help="Validate inputs only, don't execute"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        help="Output results to JSON file"
    )
    parser.add_argument(
        "--verbose", "-v",
        action="store_true",
        help="Enable verbose logging"
    )
    
    return parser


def print_conciliation_list():
    """Print formatted list of all conciliations."""
    print("\n" + "=" * 80)
    print("📊 FINANCE HUB - AVAILABLE CONCILIATIONS")
    print("=" * 80)
    
    conciliations = list_conciliations()
    
    # Group by company
    bf_conciliations = [c for c in conciliations if c.get("company") == "Bolivia Foods"]
    lt_conciliations = [c for c in conciliations if c.get("company") == "Los Tajibos"]
    
    print("\n🏭 BOLIVIA FOODS (8 conciliaciones)")
    print("-" * 60)
    for c in bf_conciliations:
        qw = "🟢 Quick Win" if c.get("is_quick_win") else ""
        savings = f"({c.get('estimated_savings_hours', 0)}h/mes)" if c.get('estimated_savings_hours') else ""
        print(f"  {c['id']:8} {c['name'][:40]:40} {qw} {savings}")
    
    print("\n🏨 LOS TAJIBOS (7 conciliaciones + 1 on hold)")
    print("-" * 60)
    for c in lt_conciliations:
        qw = "🟢 Quick Win" if c.get("is_quick_win") else ""
        hr = "⭐ High ROI" if c['id'] in get_high_roi_ids() else ""
        savings = f"({c.get('estimated_savings_hours', 0)}h/mes)" if c.get('estimated_savings_hours') else ""
        print(f"  {c['id']:8} {c['name'][:40]:40} {qw}{hr} {savings}")
    
    print("\n📌 LT-C07 (Maitre ↔ Operación) - ON HOLD: Esperando datos de Maitre")
    
    print("\n" + "-" * 60)
    print(f"Total: {len(conciliations)} conciliaciones registradas")
    print(f"Quick Wins: {len(get_quick_win_ids())} (🟢)")
    print(f"High ROI: {len(get_high_roi_ids())} (⭐)")
    print("=" * 80 + "\n")


def run_conciliation_by_id(
    conciliation_id: str,
    dry_run: bool = False
) -> ConciliationResult:
    """Run a single conciliation by ID."""
    logger = logging.getLogger(__name__)
    
    conciliation = get_conciliation(conciliation_id, str(PROJECT_ROOT))
    
    if not conciliation:
        logger.error(f"Unknown conciliation ID: {conciliation_id}")
        available = ", ".join(get_all_ids())
        logger.info(f"Available IDs: {available}")
        return None
    
    # Print header
    print(f"\n{'─' * 60}")
    print(f"▶️  Running: {conciliation.id} - {conciliation.name}")
    print(f"   Company: {conciliation.company}")
    print(f"   Mode: {'DRY RUN' if dry_run else 'EXECUTE'}")
    print(f"{'─' * 60}")
    
    # Run conciliation
    result = conciliation.run(dry_run=dry_run)
    
    # Print result
    print(result)
    
    # Print alerts if any
    if result.alerts:
        print(f"\n📋 Alerts ({len(result.alerts)}):")
        for i, alert in enumerate(result.alerts[:10], 1):
            print(f"   {i}. {alert}")
        if len(result.alerts) > 10:
            print(f"   ... and {len(result.alerts) - 10} more")
    
    return result


def run_multiple_conciliations(
    conciliation_ids: List[str],
    dry_run: bool = False
) -> List[ConciliationResult]:
    """Run multiple conciliations and collect results."""
    results = []
    
    print(f"\n🚀 Running {len(conciliation_ids)} conciliations...")
    print("=" * 60)
    
    for conciliation_id in conciliation_ids:
        result = run_conciliation_by_id(conciliation_id, dry_run)
        if result:
            results.append(result)
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    success = sum(1 for r in results if r.success)
    failed = len(results) - success
    
    print(f"   Total: {len(results)}")
    print(f"   ✅ Success: {success}")
    print(f"   ❌ Failed: {failed}")
    print(f"   ⏱️  Total time: {sum(r.execution_time_seconds for r in results):.2f}s")
    print("=" * 60 + "\n")
    
    return results


def save_results(results: List[ConciliationResult], output_path: str):
    """Save results to JSON file."""
    output_data = {
        "timestamp": datetime.now().isoformat(),
        "total_conciliations": len(results),
        "results": [r.to_dict() for r in results]
    }
    
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
    
    print(f"💾 Results saved to: {output_path}")


def main():
    """Main entry point."""
    parser = setup_argparser()
    args = parser.parse_args()
    
    # Setup logging
    setup_logging()
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    logger = logging.getLogger(__name__)
    
    results = []
    
    try:
        if args.list:
            print_conciliation_list()
            return 0
        
        elif args.id:
            result = run_conciliation_by_id(args.id.upper(), args.dry_run)
            if result:
                results.append(result)
        
        elif args.quick_wins:
            ids = get_quick_win_ids()
            logger.info(f"Running Quick Wins: {ids}")
            results = run_multiple_conciliations(ids, args.dry_run)
        
        elif args.high_roi:
            ids = get_high_roi_ids()
            logger.info(f"Running High ROI: {ids}")
            results = run_multiple_conciliations(ids, args.dry_run)
        
        elif args.company:
            ids = get_ids_by_company(args.company)
            if not ids:
                logger.error(f"No conciliations found for company: {args.company}")
                return 1
            logger.info(f"Running for {args.company}: {ids}")
            results = run_multiple_conciliations(ids, args.dry_run)
        
        elif args.all:
            ids = get_all_ids()
            logger.info(f"Running ALL conciliations: {ids}")
            results = run_multiple_conciliations(ids, args.dry_run)
        
        # Save results if output specified
        if args.output and results:
            save_results(results, args.output)
        
        # Return exit code based on results
        if not results:
            return 1
        
        failed = sum(1 for r in results if not r.success)
        return 1 if failed > 0 else 0
    
    except KeyboardInterrupt:
        print("\n\n⚠️ Interrupted by user")
        return 130
    
    except Exception as e:
        logger.exception(f"Unexpected error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
