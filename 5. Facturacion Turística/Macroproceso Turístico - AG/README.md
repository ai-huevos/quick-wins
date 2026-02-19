# Comversa Automation - Facturación Turística

This project automates the consolidation of hotel guest data, billing information, and passport data for tax reporting purposes.

## Project Structure

```
.
├── src/
│   └── comversa_automation/          # Main application package
│       ├── __init__.py
│       ├── main.py                   # Application entry point
│       ├── config/                   # Configuration module
│       │   ├── __init__.py
│       │   └── settings.py           # Environment and app settings
│       ├── core/                     # Shared utilities
│       │   ├── __init__.py
│       │   ├── exceptions.py         # Custom exception classes
│       │   └── logger.py             # Logging configuration
│       ├── domain/                   # Business entities
│       │   └── models.py             # Data models and business rules
│       └── services/                 # Application logic
│           ├── __init__.py
│           ├── data_processor.py     # Data processing and transformation
│           ├── file_service.py       # File I/O operations
│           └── report_service.py     # Report generation
│
├── tests/                            # Test suite
│   └── test_e2e.py                   # End-to-end tests
│
├── docs/                             # Project documentation
│   ├── PM_BRIEFING_FINAL.md          # Product management briefing
│   ├── system_landscape.md           # System architecture overview
│   ├── conciliation_matrix.md        # Data conciliation rules
│   ├── excel_inventory.md            # Excel file inventory
│   ├── transcript_analysis.md        # Process transcript analysis
│   └── Transcript del proceso.md     # Original process transcript
│
├── Documentos/                       # Source documents and sample data
│   ├── Septiembre/                   # September data files
│   └── Octubre/                      # October data files
│
├── input/                            # Input files for processing
├── output/                           # Generated reports
├── logs/                             # Execution logs
├── archive/                          # Archived processed data
│
├── CLAUDE.md                         # AI assistant context file
├── pyproject.toml                    # Python project configuration
├── .gitignore                        # Git ignore rules
└── README.md                         # This file
```

## System Process Flow

The system automates the reconciliation of **Hotel Operations (Opera)** with **Tax Declarations (SIAT)**.

```mermaid
graph TD
    subgraph "Inputs"
        P112["P112 XML<br/>(Stays)"]
        D110["D110 XML<br/>(Billing)"]
        AD154["AD154 CSV<br/>(Identity)"]
        SIAT["Sales Book Excel<br/>(Fiscal)"]
    end

    subgraph "Processing (main.py)"
        FS(FileService) -->|Detects| P112 & D110 & AD154 & SIAT
        P112 & AD154 -->|Fuzzy Match| Guests[Enriched Guest List]
        D110 & SIAT -->|Fiscal Match| Bills[Enriched Bills]
        Guests & Bills -->|Merge by Room| Final[Final Dataset]
    end

    subgraph "Outputs"
        Final -->|Export| Report[Consolidated Report.xlsx]
        Final -->|Analyze| Missing[Missing Data Report.xlsx]
    end
```

## Step-by-Step Procedure

The system performs the following steps automatically when you run `python3 -m src.comversa_automation.main`:

1.  **File Detection**: Scans the `input/` folder. It intelligently identifies files by their **content columns**, so filenames don't need to be exact.
    *   *Detects*: `P112` (Stays), `D110` (Billing), `AD154` (Identity), and `Libro de Ventas` (Fiscal).
2.  **XML & CSV Parsing**:
    *   Parses **XML** reports from Opera (P112, D110).
    *   Reads **CSV** identity data (AD154).
    *   Reads **Excel** fiscal data (Sales Book).
3.  **Data Cleaning**:
    *   Normalizes names (e.g., "SMITH, JOHN" -> "John Smith").
    *   Parses dates and removes timezone issues.
    *   Filters out cancelled reservations and non-billing transactions.
4.  **Identity Resolution (The "Magic")**:
    *   **Fiscal Priority**: If a Bill Number matches the **Sales Book**, the system forces the valid **NIT** and **Authorization Code** from SIAT (overriding any potential errors in Opera).
    *   **Identity Fallback**: If no Fiscal ID is found, it looks up the guest in **AD154** to find their **Passport Number** and **Nationality**.
    *   **Fuzzy Matching**: Matches guest names between reports even if there are slight misspellings (e.g., "Jon Smith" vs "John Smith").
5.  **Reporting**:
    *   **Consolidated Report**: Generates the final Excel file, checking against the "Plantilla" to ensure no duplicate bills are appended.
    *   **Missing Data Report**: Lists any guests who still lack identification after all attempts.

## Usage

### 1. Prepare Input Files
Place the following files in the `input/` directory:
*   `departure_all.xml` (P112)
*   `folio_details.xml` (D110)
*   `AD154.csv` (Identity Source)
*   `Libro de Ventas.xlsx` (Fiscal Source)
*   `Plantilla Facturas Hoteleras.xlsx` (Optional Template)

### 2. Run the Script
```bash
python3 -m src.comversa_automation.main
```

### 3. Review Results
Check the `output/` directory for:
*   **Consolidated_Report_YYYY-MM-DD.xlsx**: The final file to send.
*   **Missing_Data_Report_YYYY-MM-DD.xlsx**: Action items for manual review.

### Commands Reference

```bash
# Run the main automation
python3 -m comversa_automation.main

# Run all tests
pytest

# Run tests with coverage
pytest --cov=src.comversa_automation

# Run specific test file
pytest tests/test_e2e.py

# View recent logs
tail -f logs/*.log
```

## Testing

The test suite verifies:
- ✅ Content-based file detection (regardless of filenames)
- ✅ Missing/incomplete data handling
- ✅ Various date formats
- ✅ Spanish characters and accents
- ✅ Large volume processing (20,000+ billing records)

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=src.comversa_automation

# Run specific test
pytest tests/test_e2e.py -v
```

## Development

### Dependencies

Key packages (from `pyproject.toml`):

| Package                 | Purpose                              |
|-------------------------|--------------------------------------|
| `pandas`                | Data manipulation and CSV/Excel I/O |
| `openpyxl`              | Excel file generation with formatting|
| `thefuzz` + `python-levenshtein` | Fuzzy name matching         |
| `python-dotenv`         | Environment configuration            |
| `pydantic`              | Data validation and settings         |

### Tech Stack

- **Python 3.11+** as the runtime
- **pytest** for testing
- **pyproject.toml** for dependency management

### Important Notes

⚠️ **Spanish Language**: All data contains Spanish text. Never translate content - use `ensure_ascii=False` when handling strings and file operations.
