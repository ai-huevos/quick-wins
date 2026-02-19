# Codebase Structure

## Core Business Logic (`app/core/`)
- **rules/labor_law.py**: Validates schedules against Bolivian labor laws (48hr limit, rest days)
- **optimization/occupancy.py**: Calculates housekeeping needs based on hotel occupancy
- **optimization/scheduler.py**: Generates optimized staff schedules
- **payroll/variance.py**: Checks attendance vs scheduled hours for payroll

## External Connectors (`app/connectors/`)
- **whatsapp/handler.py**: WhatsApp bot integration via Kapso API
- **opera/parser.py**: Parses Opera hotel system exports (occupancy data)
- **opera/mock.py**: Generates mock Opera data for testing
- **salar/**: Placeholder for future Salar payroll integration

## API Layer (`app/api/`)
- **routes/**: FastAPI endpoints (to be implemented)
- **schemas/**: Pydantic models for request/response validation

## Configuration (`config/`)
- **settings.py**: Environment variables and app configuration

## Scripts (`scripts/`)
Legacy Quick Wins scripts being migrated to core modules:
- Schedule validation, optimization, housekeeping calculation
- WhatsApp bot simulation, attendance checking
- Excel file inspection utilities

## Tests (`tests/`)
- **unit/**: Module-level tests
- **integration/**: Cross-module workflow tests
- **e2e_simulation.py**: Full workflow simulation
- **verify_structure.py**: Import verification

## Documentation (`docs/`)
- **project/**: Scope, requirements, PM briefings
- **technical/**: Architecture recommendations
- **business_rules/**: Labor law compliance rules
- **data/**: Data structure documentation
- **research/**: Analysis and hypothesis testing