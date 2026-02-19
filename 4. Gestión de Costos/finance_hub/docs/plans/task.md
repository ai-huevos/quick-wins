# Task Checklist: Finance Automation Hub

## Phase 1: Analysis & Design
- [x] Review Project Briefing & System Landscape <!-- id: 0 -->
- [x] Analyze Manual Workflows (PM Briefing, Conciliation Matrix) <!-- id: 1 -->
- [x] Designing Automation Strategy (Master Plan) <!-- id: 2 -->
- [x] Create Manual Process Validation Protocol <!-- id: 3 -->

## Phase 2: Validation Infrastructure (Current)
- [/] **Build Manual Process Validators** <!-- id: 4 -->
    - [ ] `validate_excel_structure.py`: Check column headers and formats <!-- id: 5 -->
    - [ ] `audit_business_rules.py`: Verify Cost < 40% and Merma logic <!-- id: 6 -->
    - [ ] `inventory_transcription_check.py`: Helper for Paper-to-Digital audit <!-- id: 7 -->
- [ ] **Run Validation on Available Data** (Simulated or Real) <!-- id: 8 -->
- [ ] Report Validation Findings <!-- id: 9 -->

## Phase 3: SAP B1 Integration (Pending API)
- [ ] Connect to SAP B1 Service Layer <!-- id: 10 -->
- [ ] Run SAP Discovery Scripts (`sap_b1_discovery_guide.md`) <!-- id: 11 -->
- [ ] Create "Daily Revenue" Bot (LT-C01) <!-- id: 12 -->
- [ ] Create "Cost & Inventory" Bot (BF-C01) <!-- id: 13 -->

## Phase 4: Hub Deployment
- [ ] Set up Orchestrator (Airflow/Cron) <!-- id: 14 -->
- [ ] Deploy Dashboards <!-- id: 15 -->
- [ ] UAT with Carla & Pamela <!-- id: 16 -->
