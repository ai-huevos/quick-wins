# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Context

This is a **hotel billing automation system** for Los Tajibos (Bolivia) that consolidates guest data from Opera PMS with fiscal information for SIAT tax compliance. The system processes ~1,700 guest records monthly.

**Key Challenge**: Manual passport/ID lookups take 4-6 hours monthly as Opera doesn't export this data in standard reports.

## Common Development Commands

```bash
# Run the main automation
python3 -m comversa_automation.main

# Run all tests
pytest

# Run tests with coverage
pytest --cov=src.comversa_automation

# Run specific test file
pytest tests/test_e2e.py

# Install dependencies
pip install -e .

# View recent logs
tail -f logs/*.log
```

## Architecture Overview

The system follows a **modular monolith pattern** with a clear data pipeline:

```
Input Files → Detection → Processing → Merging → Reporting → Archival
```

### Core Components

1. **FileService** (`services/file_service.py`): Detects files by content/signature.
   - **P112** (XML/CSV): Stays Report (Base Guest List).
   - **D110** (XML/Excel): Billing Report (Financial Transactions).
   - **AD154** (CSV): Identity Report (Passport, Nationality).
   - **Sales Book** (Excel): SIAT Fiscal Report (NIT, Authorization Code).

2. **DataProcessor** (`services/data_processor.py`):
   - **Identity Resolution**: Priority merge of Personal Data (AD154) and Fiscal Data (Sales Book).
   - **Fuzzy Matching**: Matches guest names between P112 and Identity sources.
   - **Fiscal Enrichment**: Overrides generic "Consumption" bills with valid Fiscal IDs from the Sales Book.

3. **ReportService** (`services/report_service.py`): Generates the consolidated Excel report, preserving existing checks.

### Data Flow

```mermaid
graph TD
    A[Input Directory] -->|Validates| B(FileService)
    B -->|P112 XML| C[Base Guests]
    B -->|D110 XML| D[Billing Txns]
    B -->|AD154 CSV| E[Identity Data]
    B -->|Sales Book| F[Fiscal Data]
    C & E -->|Fuzzy Match| G[Enriched Guests]
    D & F -->|Fiscal Match| H[Enriched Billing]
    G & H -->|Merge by Room| I[Final Dataset]
    I -->|Export| J[Consolidated Report]
```

## Critical Business Context

### Systems
- **Opera PMS**: Exports P112, D110, AD154.
- **SIAT (Tax)**: Provides the "Libro de Ventas" (Sales Book) for validation.
- **Goal**: Reconcile Opera guest data with SIAT fiscal data to prove tax compliance.

### Key Files Being Processed
- **P112 (Departure All)**: Who stayed in the hotel?
- **D110 (Folio Details)**: What did they pay? (Contains Bill Numbers)
- **AD154**: Who are they? (Contains Nationality/Passport - heavily used for foreigners)
- **Libro de Ventas**: What did we declare to taxes? (Contains valid NITs)

### Monthly Process Metrics
- Total time investment: ~8-10 hours/month
- Manual passport lookup: 4-6 hours (biggest bottleneck)
- Conciliations: 5 different types
- Bimester processing: ~3,400 records

## Spanish Language Requirement

**IMPORTANT**: All data contains Spanish text. Never translate content - use `ensure_ascii=False` when handling strings and file operations. Column signatures support both English and Spanish variants.

## Environment Configuration

The system uses `.env` for configuration:
- `FUZZ_THRESHOLD`: Name matching sensitivity (default: 80)
- `INPUT_DIR`, `OUTPUT_DIR`, `ARCHIVE_DIR`, `LOG_DIR`: Directory paths
- `LOG_LEVEL`: Logging verbosity (default: INFO)

## Testing Approach

Tests verify content-based detection works regardless of filenames. The system must handle:
- Missing/incomplete data gracefully
- Various date formats
- Spanish characters and accents
- Large volume processing (20,000+ billing records)
- Files named incorrectly (e.g., "Reporte D110.csv" containing billing data)

## Project Structure

```
src/comversa_automation/
├── main.py                 # Entry point orchestrating the pipeline
├── config/
│   └── settings.py        # Environment vars and column signatures
├── core/
│   ├── logger.py          # Centralized logging configuration
│   └── exceptions.py      # Custom exception classes
├── domain/
│   └── models.py          # Business entities
└── services/
    ├── file_service.py    # File detection and archival
    ├── data_processor.py  # Fuzzy matching and merging
    └── report_service.py  # Excel report generation
```

## Dependencies

Key packages (from pyproject.toml):
- **pandas**: Data manipulation and CSV/Excel handling
- **openpyxl**: Excel file generation with formatting
- **thefuzz + python-levenshtein**: Fuzzy name matching
- **python-dotenv**: Environment configuration
- **pydantic**: Data validation and settings management

## Next Development Priorities

1. **Quick Win**: Automate P112-D110 merge (saves 30 min/month)
2. **Critical**: Find Opera report with passport data or develop workaround
3. **Integration**: Connect Javier's SQL database for automated data flow
4. **Investigation**: Research SIAT API availability for fiscal validation