# Tech Stack

## Backend
- **Language:** Python 3.9+
- **Framework:** FastAPI
- **Async Server:** Uvicorn
- **Data Processing:** Pandas, OpenPyXL
- **Validation:** Pydantic v2

## External Integrations
- **WhatsApp:** Kapso API (WhatsApp Business MCP)
- **Hotel System:** Opera (XML/CSV exports)
- **Payroll:** Salar (pendiente API)
- **Biometric:** Sistema biométrico (Excel exports)

## Development Tools
- **Dependency Management:** Poetry (pyproject.toml)
- **Testing:** pytest, httpx
- **Containerization:** Docker
- **Environment Variables:** pydantic-settings (.env file)

## Architecture Pattern
- **Modular Monolith:** Single repo with clear domain separation
- **Directory Structure:**
  - `app/core/`: Business logic (rules, optimization, payroll)
  - `app/connectors/`: External system integrations
  - `app/api/`: FastAPI routes and schemas
  - `app/db/`: Database models (future)
  - `config/`: Settings and environment configuration
  - `scripts/`: Utility scripts (legacy from Quick Wins)
  - `tests/`: Unit and integration tests