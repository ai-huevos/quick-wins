# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview
Sistema de Gestión de Horarios for Grupo Doria Medina (Bolivia Foods & Los Tajibos) - automating labor schedule management to reduce 640+ hrs/year to <100 hrs/year through WhatsApp notifications, labor law validation, and occupancy-based optimization.

## Key Commands

### Running the Application
```bash
# Start FastAPI development server
python3 -m uvicorn app.main:app --reload --port 8000

# Poetry installation (if pyproject.toml is used)
poetry install
poetry run uvicorn app.main:app --reload --port 8000

# Docker deployment
docker build -t gestion-horarios .
docker run -p 8000:8000 gestion-horarios
```

### Testing
```bash
# Run all tests
python3 -m pytest

# Run with coverage
python3 -m pytest --cov=app tests/

# Run specific test file
python3 -m pytest tests/unit/test_labor_law.py

# Verify module structure
python3 tests/verify_structure.py

# Run E2E workflow simulation
python3 tests/e2e_simulation.py
```

### Development Scripts (migrating to core modules)
```bash
# Validate schedules against labor laws
python3 scripts/validate_schedule.py <excel_file>

# Generate optimized schedules
python3 scripts/generate_optimized_schedule.py

# Check attendance variance for payroll
python3 scripts/check_attendance_variance.py <schedule_file> <biometric_file>

# Generate mock Opera occupancy data
python3 scripts/mock_opera_export.py

# Simulate WhatsApp bot interactions
python3 scripts/whatsapp_bot_sim.py
```

## Architecture

### Modular Monolith Structure
```
app/
├── core/              # Business logic
│   ├── rules/         # Labor law validation (48hr limit)
│   ├── optimization/  # Schedule generation, occupancy-based staffing
│   └── payroll/       # Attendance variance checking
├── connectors/        # External integrations
│   ├── whatsapp/      # Kapso API for notifications
│   ├── opera/         # Hotel occupancy data parsing
│   └── salar/         # Payroll system (pending)
├── api/               # FastAPI routes and schemas
└── db/                # Database models (pending implementation)

config/                # Settings and configuration
scripts/               # Transition scripts (migrating to core)
tests/                 # Unit and E2E tests
```

### Key Business Rules
- **Max weekly hours:** 48 (Bolivian labor law)
- **Required rest:** 1 day per week minimum
- **Notification escalation:** Manager notified if no response in 2 hours
- **Multi-company support:** Different rules for Bolivia Foods vs Los Tajibos
- **Occupancy-based staffing:** Housekeeping staff calculated from room occupancy
- **Payroll variance tracking:** Late arrivals, early exits, no-shows flagged

## Spanish-First Development
- All business terms, comments, and error messages in Spanish
- Never translate domain terminology (horarios, nómina, colaboradores)
- Use `ensure_ascii=False` for JSON operations
- Excel headers expected in Spanish (LUNES, MARTES, etc.)

## Environment Setup
Create `.env` file:
```
ENVIRONMENT=development
KAPSO_API_TOKEN=your_token_here
KAPSO_API_URL=https://api.kapso.io/v1
```

## Integration Points
- **WhatsApp:** Test with `app.connectors.whatsapp.handler.WhatsAppHandler`
- **Opera exports:** Use `MockOperaGenerator` for testing without real data
- **Excel processing:** pandas + openpyxl for all spreadsheet operations
- **Biometric data:** Complex parser handles multi-date column format

## Current Migration Status
Moving from "Quick Wins" scripts to production architecture:
- Core modules: ✅ Implemented
- API routes: ⏳ Pending (basic FastAPI setup done)
- Database models: ⏳ Pending
- Use scripts/ for immediate functionality while migration continues

## Key Classes & Entry Points
- `LaborLawValidator`: Validates schedules against 48hr weekly limit
- `HousekeepingOptimizer`: Calculates staff needs from occupancy
- `ScheduleGenerator`: Creates optimized weekly schedules
- `AttendanceVarianceChecker`: Compares scheduled vs actual attendance
- `WhatsAppHandler`: Processes bot webhooks and manages conversation state