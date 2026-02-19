# Architecture & Implementation Strategy
**Prepared by:** Senior Systems Architect
**Context:** Moving "Quick Wins" prototypes to a Production-Grade System for Grupo Doria Medina.

## 1. The Core Problem with Current State
Currently, we have **Scripts**. Scripts are great for "Quick Wins" but bad for "Long Term Maintenance".
- **Problem:** Scripts are hard to test, hard to deploy, and hard to share state (e.g., the WhatsApp bot state is currently in-memory).
- **Risk:** As you add 3 companies and 50+ files, this will become "Spaghetti Code" very quickly.

## 2. Recommended Production Structure
We should adopt a **Modular Monolith** architecture. It keeps everything in one repo (easy to manage) but cleanly separated by domain (easy to understand).

```
gestion-horarios-backend/
├── app/
│   ├── core/               # Business Logic (The "Brains")
│   │   ├── rules/          # Labor Law Validator, 48h limit logic
│   │   ├── optimization/   # The Scheduling Engine (from scripts/generate_optimized_schedule.py)
│   │   └── payroll/        # Attendance Variance Logic
│   │
│   ├── connectors/         # External Systems (The "Limbs")
│   │   ├── whatsapp/       # Kapso API Client & Webhook Handlers
│   │   ├── opera/          # XML/CSV Parsers for Occupancy
│   │   └── salar/          # Payroll System Integration
│   │
│   ├── api/                # The Interface (FastAPI)
│   │   ├── routes/         # /webhook, /upload-schedule, /generate
│   │   └── schemas/        # Pydantic models for data validation
│   │
│   └── db/                 # Persistence (Postgres/SQLite)
│       └── models/         # User, Schedule, AbsenceRequest
│
├── tests/                  # Automated Quality Integrity
│   ├── unit/               # Test the Rules (mock data)
│   └── integration/        # Test the Flows (Bot -> Manager -> Approval)
│
├── config/                 # Environment Variables & Company Settings
│   └── settings.py         # DIFFERENT rules for Bolivia Foods vs Tajibos
│
├── scripts/                # Utility scripts (One-off jobs, data migration)
├── Dockerfile              # Deployment packaging
└── pyproject.toml          # Dependency management (Poetry)
```

## 3. Why This Structure?
1.  **Multi-Company Support**: The `config/` and `core/rules/` folders allow us to easily swap rules.
    -   *Example:* `rules.get_max_hours(company="Tajibos")` vs `rules.get_max_hours(company="BoliviaFoods")`.
2.  **Testability**: We can write a test for `core/optimization` without needing a real WhatsApp phone working.
3.  **Scalability**: When you want to add SAP Cost Control (Phase 3), you just add a new folder `app/connectors/sap` and `app/core/cost_control` without breaking the Scheduling logic.

## 4. Immediate Transition Plan (Next Steps)
Don't rewrite everything today. "Strangler Fig" pattern:

1.  **Initialize the Repo**: Set up the folder structure above.
2.  **Migrate Logic**:
    -   Move `validate_schedule.py` logic into `app/core/rules/labor_law.py`.
    -   Move `calculate_housekeeping_needs.py` into `app/core/optimization/occupancy.py`.
    -   Move `whatsapp_bot_sim.py` logic into `app/connectors/whatsapp/handler.py`.
3.  **Containerize**: Add a `Dockerfile` so you can run `docker-compose up` and have the database + api running immediately.

This setup transforms the project from "My laptop scripts" to "Enterprise System".
