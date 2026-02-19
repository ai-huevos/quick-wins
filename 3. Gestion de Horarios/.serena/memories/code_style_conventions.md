# Code Style and Conventions

## Language
- **Primary:** Spanish for all business domain terms, comments, and documentation
- **Never translate:** Keep Spanish terminology as-is (e.g., "horarios", "nómina", "colaboradores")
- **Use:** `ensure_ascii=False` for JSON operations to preserve Spanish characters

## Python Conventions
- **Type Hints:** Use for all function signatures
- **Docstrings:** Spanish, focused on business logic explanation
- **Class Names:** PascalCase (e.g., `LaborLawValidator`, `HousekeepingOptimizer`)
- **Function Names:** snake_case (e.g., `validate_schedule`, `calculate_variance`)
- **Constants:** UPPER_SNAKE_CASE (e.g., `MAX_HOURS_PER_WEEK = 48`)

## File Organization
- **Imports:** Grouped by stdlib, third-party, local
- **Module Structure:** One main class per file with supporting functions
- **Test Files:** Mirror source structure in `tests/` directory

## Data Handling
- **Excel Files:** Use pandas with openpyxl engine
- **Date Format:** ISO format internally, local format for display
- **Validation:** Pydantic models for all external data inputs
- **Error Handling:** Explicit validation with descriptive Spanish error messages

## API Design
- **Routes:** RESTful, versioned (`/api/v1/`)
- **Responses:** JSON with Spanish field names where appropriate
- **Status Codes:** Standard HTTP codes with detailed error messages