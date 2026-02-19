# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Finance Automation Hub for Bolivia Foods and Los Tajibos - automating manual financial reconciliation processes between multiple systems (CMNET, Opera, Satcom, SIAT) that currently consume ~135 hours/month.

## Commands

### Running Conciliations (CLI)
```bash
# Run all Quick Win conciliations (BF-C03, BF-C04, BF-C05, BF-C07, LT-C06)
python3 run_conciliation.py --quick-wins

# Run High ROI conciliations (LT-C01, LT-C02)
python3 run_conciliation.py --high-roi

# Run a specific conciliation by ID
python3 run_conciliation.py --id BF-C03
python3 run_conciliation.py --id LT-C01

# Run with dry-run mode (no execution, validation only)
python3 run_conciliation.py --id BF-C03 --dry-run
```

### Running Tests
```bash
# Run End-to-End (E2E) tests
python3 -m pytest tests/e2e/test_conciliations_e2e.py -v

# Run all tests
python3 -m pytest
```

### Legacy Validation (Archived)
```bash
python3 main.py
```

## Architecture

### Modular Conciliation System (`src/conciliations/`)
- **Base Class**: `BaseConciliation` (`src/conciliations/base.py`)
- **Registry**: `ConciliationRegistry` (`src/conciliations/registry.py`)
- **Runner**: CLI interface (`run_conciliation.py`)
- **Results**: Standardized result object with status, message, and metrics

### Data Structure
```
finance_hub/
├── run_conciliation.py         # CLI Entry Point
├── src/
│   ├── conciliations/
│   │   ├── bolivia_foods/      # BF-C01 to BF-C08
│   │   └── los_tajibos/        # LT-C01 to LT-C08
│   └── utils/
│       └── excel_parser.py     # Safe Excel loading
└── tests/
    └── e2e/                    # E2E Test Suite
```

## Business Context

**Bolivia Foods (BF)**
- 8 Conciliations (BF-C01 to BF-C08)
- Focus: Cost Analysis, Inventory (Kardex), Mermas

**Los Tajibos (LT)**
- 8 Conciliations (LT-C01 to LT-C08)
- Focus: Daily Revenue (Opera ↔ Satcom ↔ SIAT), Fiscal Compliance

## Development Tasks

### Adding a New Conciliation
1. Create new class in `src/conciliations/{company}/` inheriting `BaseConciliation`.
2. Implement properties: `id`, `name`, `description`, `required_files`.
3. Implement `_execute()` method returning `ConciliationResult`.
4. Register class in `src/conciliations/{company}/__init__.py`.
5. Add E2E tests in `tests/e2e/test_conciliations_e2e.py`.