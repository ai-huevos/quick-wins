# Automation Master Plan & Validation Strategy
**Project:** Finance Automation Hub (Grupos Doria Medina)
**Date:** 2026-02-02
**Target:** Bolivia Foods (BF) & Los Tajibos (LT)

## 1. Context Analysis & Migration Impact

### The "Semanet/CMNET" to SAP Business One Migration
**Critical Finding:** The user indicates a migration from "Semanet" to **SAP Business One (B1)** occurred in Dec 2025.
**Implication:**
- The *PM Briefing* describes a manual process based on CMNET. Since SAP B1 is now the core ERP, all "Quick Wins" involving CMNET extraction must be completely replaced by **SAP Service Layer** automations.
- **The "Invisible API" Challenge:** The user notes SAP B1 APIs exist but "endpoints are not visible". This is checking against the standard SAP B1 Service Layer architecture (usually `https://<server>:50000/b1s/v1/`).
- **Strategy:** We will use standard SAP B1 Entity Discovery patterns to locate the endpoints (Orders, InventoryGenEntries, JournalEntries) even if documentation is missing.

---

## 2. Proposed Automation Structure: "The Finance Hub"

We will move from a "Point-to-Point" (Excel glue) model to a **Hub-and-Spoke** architecture.

### Architecture Layers

## 2. Proposed Automation Structure: "The Hub" (Neon Dark Mode)

We will move from a "Point-to-Point" (Excel glue) model to a **Hub-and-Spoke** architecture.

### Architecture Layers

```mermaid
graph TD
    %% Global Styles for Dark/Neon Theme
    classDef source fill:#1a1a1a,stroke:#00ff9d,stroke-width:3px,color:#fff,shadow:0 0 10px #00ff9d,font-size:16px,font-weight:bold;
    classDef engine fill:#1a1a1a,stroke:#00e5ff,stroke-width:3px,color:#fff,shadow:0 0 10px #00e5ff,font-size:16px,font-weight:bold;
    classDef output fill:#1a1a1a,stroke:#ff00ff,stroke-width:3px,color:#fff,shadow:0 0 10px #ff00ff,font-size:16px,font-weight:bold;
    classDef edgeLabel background-color:#000,color:#fff;
    
    linkStyle default stroke:#666,stroke-width:3px;

    subgraph SOURCES["Layer 1: Data Sources"]
        style SOURCES fill:#101010,stroke:#333,color:#fff
        direction TB
        SAP["🟢 SAP Business One<br/>(Core ERP)"]:::source
        OP["🏨 OPERA (PMS)<br/>(LT Rooms)"]:::source
        SAT["🍽️ SATCOM (Billing)<br/>(LT/BF Invoice)"]:::source
        MIC["🍟 MICROS (POS)<br/>(LT/BF Sales)"]:::source
        SIAT["🏛️ SIAT (Gov)<br/>(Validation)"]:::source
        APP["📱 Inventory App<br/>(New Mobile Input)"]:::source
    end

    subgraph ENGINE["Layer 2: Automation Engine (The Hub)"]
        style ENGINE fill:#101010,stroke:#333,color:#fff
        direction TB
        ETL["⚙️ ETL / Ingestion<br/>(Python/Airflow)"]:::engine
        RAW["💾 Raw Data Lake<br/>(History/Audit)"]:::engine
        VAL["🛡️ Validator Core<br/>(Business Rules)"]:::engine
    end

    subgraph OUTPUT["Layer 3: Delivery"]
        style OUTPUT fill:#101010,stroke:#333,color:#fff
        direction TB
        DASH["📊 Dashboards<br/>(PowerBI/Metabase)"]:::output
        ALERT["🔔 Alert Bot<br/>(Whatsapp/Email)"]:::output
        REP["📑 Auto-Reports<br/>(Excel/PDF)"]:::output
    end

    SAP --> ETL
    OP --> ETL
    SAT --> ETL
    MIC --> ETL
    SIAT --> ETL
    APP --> ETL

    ETL --> RAW
    RAW --> VAL
    VAL --> DASH
    VAL --> ALERT
    VAL --> REP
```

### Key Modules
1.  **Ingestion Module**: Scripts/Connectors that pull data daily/monthly from SAP, Opera, Satcom, SIAT.
    *   *Adaptation*: Uses **SAP B1 Service Layer** (OData JSON) instead of PyRFC/Screen Scraping.
2.  **Reconciliation Core**: A Python-based engine that performs the "Matching".
    *   *Logic*: `if source_A.total != source_B.total: raise Alert`.
3.  **Digital Input Module**: A simple mobile web-app for the "Paper Inventory" problem.

### Strategy for "Invisible" SAP B1 Endpoints
Since the specific endpoints are not documented ("not visible"), we will employ a **Metadata Discovery Strategy**:
1.  **Access**: Verify generic Service Layer access at `https://<server>:<port>/b1s/v1/`.
2.  **Auth**: Standard POST to `/Login` with CompanyDB.
3.  **Discovery**: GET request to `$metadata` to list all exposed entities (e.g., `Items`, `Orders`, `JournalEntries`).
4.  **Trace**: Use SAP B1 Client "View System Information" to find table names (e.g., `OINV`) which map directly to Service Layer entities (e.g., `Invoices`).

---

## 3. Consolidated Process Plan

We consolidate the 14 separated conciliaciones into **3 Major Workflows**.

### Workflow A: Daily Revenue Integrity (The "LT" Model)
*Focus: Ensuring Cash = Sales = Invoices = Tax*
*Frequency: Daily (Automated run at 4:00 AM)*

1.  **Ingest**: Pull previous day's data from **Opera** (Rooms), **Micros** (F&B), **Satcom** (Invoices), and **SIAT** (Tax).
2.  **Normalize**: Standardize folio numbers and dates (crucial pain point identified).
3.  **Match**:
    *   **Op vs Sat**: Do all Hotel folios exist in Satcom?
    *   **Mic vs Sat**: Do all Restaurant tickets exist in Satcom?
    *   **Sat vs SIAT**: Is every Satcom invoice registered in SIAT?
4.  **Audit**: Identify "Orphan" transactions (Anuladas in one system but not others).
5.  **Output**: Daily "Red Flags" email to Pamela Mejía.

### Workflow B: Cost & Inventory Optimization (The "BF" Model)
*Focus: Supply Chain efficiency & Fraud Detection*
*Frequency: Monthly (moving to Weekly)*

1.  **Ingest**: Pull **SAP** Goods Movements (previously CMNET) and **Micros** Sales Mix.
2.  **Digital Count**: Staff enter physical counts in **Mobile App** (replacing paper).
3.  **Match**:
    *   **Theoretical (SAP) vs Physical (App)**.
    *   **Rule Engine**: Is Merma > Historical Average? (The "Alert Logic").
    *   **Cost Ratio**: Is Cost/Sales > 40%?
4.  **Output**: Variance Report to Carla Flores + Operation Managers.

### Workflow C: Fiscal Compliance Shield
*Focus: Audit-proofing*
*Frequency: Monthly*

1.  **Ingest**: Full month export from **SIAT** and **Satcom/SAP**.
2.  **Validate**: Check for sequence breaks, missing CUFs, date mismatched.
3.  **Archive**: Store "Golden Copy" of tax data for 10 years.

---

## 4. End-to-End Test & Validation Strategy

Given the **Semanet -> SAP migration**, validation is the most critical phase. We cannot automate garbage.

### Test Suite 1: Migration Integrity (The "Semanet Check")
*Goal: Ensure SAP data is accurate compared to the Legacy reality.*

*   **T1.1: Historical Parity Test**
    *   *Action*: Extract Dec 2025 Inventory Balances from Legacy (Backups/Exports) vs SAP Initial Balances.
    *   *Check*: Do totals match exact penny/unit?
*   **T1.2: The "Micros" Link Test**
    *   *Action*: Trace a single specific transaction from Micros (e.g., "Burger Table 4") -> SAP Interface -> SAP GL.
    *   *Check*: Is the item code correctly mapped? Is the cost center correct?

### Test Suite 2: Process Logic Validation
*Goal: Verify the new automation captures the known manual issues.*

*   **T2.1: The "Date Shift" Test** (Opera/Satcom)
    *   *Scenario*: Create a transaction at 23:59 in Opera.
    *   *Check*: Does the automation correctly match it to Satcom (which might log it next day)?
*   **T2.2: The "Ghost Invoice" Test** (SIAT)
    *   *Scenario*: Manually void a bill in Satcom but "forget" to void in SIAT.
    *   *Check*: Does the automation flag this within 24h?
*   **T2.3: The "High Merma" Trigger**
    *   *Scenario*: Input fake inventory data showing 25% loss for "Lomo Fino".
    *   *Check*: Does Carla receive an email alert immediately?

### Test Suite 3: Load & Stress
*   **T3.1: Large Data Ingestion**
    *   *Scenario*: Ingest full history (2018-2025) from SAP.
    *   *Check*: Does the scraper/API handle 1M+ rows without timeout?

---

## 5. Implementation Roadmap (Adjusted)

1.  **Week 1: "The Connector Sprint"**
    *   Establish SAP connection (Validate user "Semanet" migration success).
    *   Establish Opera/Satcom Read-Only access.
2.  **Week 2: "The Migration Audit"**
    *   Run Test Suite 1.
    *   If SAP data is bad, **STOP**. We cannot automate Cost Analysis on bad SAP data.
3.  **Week 3: "The Daily Bot"**
    *   Deploy Workflow A (Revenue) for Los Tajibos.
    *   *Win*: Save Pamela 3h/day.
4.  **Week 4: "The Digital Inventory"**
    *   Deploy Mobile App prototype for BF.
    *   Run Workflow B (Cost).
