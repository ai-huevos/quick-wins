# Development Commands

## Running the Application
```bash
# Start FastAPI server (development)
python3 -m uvicorn app.main:app --reload --port 8000

# Run with Docker
docker build -t gestion-horarios .
docker run -p 8000:8000 gestion-horarios
```

## Testing
```bash
# Run all tests
python3 -m pytest

# Run with coverage
python3 -m pytest --cov=app tests/

# Run specific test file
python3 -m pytest tests/unit/test_labor_law.py

# Verify structure integrity
python3 tests/verify_structure.py

# Run E2E simulation
python3 tests/e2e_simulation.py
```

## Development Scripts (Legacy from Quick Wins)
```bash
# Validate a schedule against labor laws
python3 scripts/validate_schedule.py <excel_file>

# Generate optimized schedule
python3 scripts/generate_optimized_schedule.py

# Check attendance variance
python3 scripts/check_attendance_variance.py <schedule_file> <biometric_file>

# Calculate housekeeping needs from occupancy
python3 scripts/calculate_housekeeping_needs.py <opera_export>

# Simulate WhatsApp bot
python3 scripts/whatsapp_bot_sim.py
```

## Package Management
```bash
# Install dependencies (if Poetry installed)
poetry install

# Install without Poetry
pip install -r requirements.txt  # (needs to be generated)

# Install for development
pip install fastapi uvicorn pandas pydantic pydantic-settings requests openpyxl python-multipart pytest httpx
```

## Environment Setup
```bash
# Create .env file with:
ENVIRONMENT=development
KAPSO_API_TOKEN=your_token_here
KAPSO_API_URL=https://api.kapso.io/v1
```

## Code Quality
```bash
# Type checking (if mypy installed)
mypy app/

# Format code (if black installed)
black app/ tests/

# Lint (if flake8 installed)
flake8 app/ tests/
```