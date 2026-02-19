# PM BRIEFING: FINANCIAL AUTOMATION & SCHEDULING OPTIMIZATION
## Grupo Doria Medina – Bolivia Foods & Los Tajibos

**Status:** READY FOR APPROVAL
**Generated:** February 3, 2026
**Analyst:** AI Huevos Financial-Automation-Swarm
**Target Audience:** Product Manager, Executive Sponsor, Finance Director

---

## 1. EXECUTIVE SUMMARY

### The Opportunity

**Two hospitality & food service companies** (Grupo Doria Medina) are drowning in **1,034–1,540 manual hours annually** across schedule management and payroll validation. This briefing outlines a **3-phase automation roadmap** to reduce operational drag by 60–70% while improving labor law compliance and enabling predictive scheduling.

**Companies in Scope:**
- **Bolivia Foods** (La Guardia, restaurant group)
- **Los Tajibos** (multi-location hotel, restaurants, housekeeping, events, marketing)

### Problem Statement

The current workflow is held together by **Excel spreadsheets and manual data exports**:
- **3–4 hours weekly** per location to manually create restaurant schedules
- **4 days monthly** to validate payroll (biometric vs. scheduled attendance for 70+ people)
- **7+ day data lag** in housekeeping scheduling (Friday-only Opera pulls)
- **Zero automated alerts** for ingredient cost increases (manual chef monitoring)
- **Multiple Excel versions** requiring manual consolidation
- **No real-time occupancy feedback** to adjust staffing mid-week

### Key Metrics at a Glance

| Metric | Current | Severity |
|--------|---------|----------|
| **Systems in operation** | 8 (SAP, Salar, Opera, Maitre, Excel, Biometric, HR/HRMS, VPN) | Manual integrations |
| **Conciliation processes** | 10 major data flows | 100% manual matching |
| **Employees affected** | 125+ staff (70 restaurant, 16 housekeeping, 32 events, 8 marketing, + central) | Diverse roles |
| **Excel files created monthly** | 51+ active files | Version control issues |
| **Manual annual effort** | 1,034–1,540 hours | Equivalent to 25–39 FTE-weeks |
| **Data quality score** | 7.5/10 | Missing metadata, format inconsistencies |
| **Labor law compliance gaps** | ⚠️ Inferred | Salar rejection rate ~85% |

### Recommended Approach: 3-Phase Roadmap

**Phase 1 (Weeks 1–2):** Quick Wins – Excel macros, validation formulas, labor law constraint engine
**Phase 2 (Weeks 3–6):** Core Integrations – Salar API bridges, daily occupancy automation, cost alert rules
**Phase 3 (Weeks 7–12):** AI Hub – Demand forecasting engine, intelligent scheduling, automated payroll validation

---

## 2. SYSTEM LANDSCAPE

### Current Architecture

```mermaid
graph TD
    A["📊 Maitre<br/>Reservations"] -->|Manual Export| B["📄 Excel<br/>Demand Data"]
    C["📊 Opera<br/>Occupancy<br/>Friday Pull"] -->|Manual Extract| D["📄 Excel<br/>Room Status"]

    E["📊 Salar<br/>Staff Roster"] -->|Export| F["📄 Excel<br/>Schedule Template"]

    G["👤 Nicolas/Managers<br/>Manual Planning<br/>3-4 Hours/Week"] -->|Creates| H["📋 Excel<br/>Optimized Schedule"]

    B -->|Input| G
    D -->|Input| G
    F -->|Input| G

    H -->|Upload| I["📊 Salar<br/>System"]
    I -->|Validation| J{Approved?}
    J -->|Yes| K["✓ Active Schedule"]
    J -->|No| G

    L["📊 Biometric<br/>Readers"] -->|Daily Records| M["📊 Salar<br/>Attendance"]
    M -->|Export| N["📄 Excel<br/>Payroll Review"]

    O["👤 Maria Laura<br/>Manual HR Review<br/>4 Days/Month"] -->|Validates| N

    P["📊 SAP<br/>Ingredient Prices"] -.->|NO Alert| Q["⚠️ Missing:<br/>Cost Alerts"]

    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style E fill:#e1f5ff
    style G fill:#f3e5f5
    style K fill:#c8e6c9
    style O fill:#f3e5f5
    style Q fill:#ffcdd2
```

### System Inventory

| System | Type | Data Handled | Users | Status | Critical Gap |
|--------|------|--------------|-------|--------|--------------|
| **SAP** | ERP | Ingredient costs, POs, pricing | Economato, kitchen | ✓ Operational | ❌ No automated price alerts |
| **Salar** | Payroll/HR/Attendance | Schedule, attendance, biometric data | All staff, HR | ✓ Operational | ⚠️ Sometimes rejects valid schedules |
| **Opera** | Hotel Management | Room occupancy, checkouts, arrivals | Hotel management | ✓ Operational | ⚠️ Manual Friday-only pull (7-day lag) |
| **Maitre** | Reservations | Guest bookings, table assignments | Reservation staff | ✓ Operational | ⚠️ Manual Excel export |
| **Excel** | Spreadsheets | Schedule templates, cost tracking, reporting | Planning staff | ✓ Workaround | ❌ Central bottleneck, formula loss |
| **Biometric System** | Hardware/Attendance | Punch-in/out records | All staff | ✓ Operational | ⚠️ No real-time alerts |
| **HR/HRMS** | Master Data | Employee info, availability, assignments | HR department | ⚠️ Inferred | ⚠️ No direct system integration |
| **VPN** | Network | Remote access to Floor 27 servers | Remote workers | ✓ Operational | N/A |

### Critical Gaps Identified

| Gap | Impact | Severity |
|-----|--------|----------|
| **Opera ↔ Salar Direct Integration** | 7+ day data lag; housekeeping enters Opera daily for changes | **HIGH** |
| **SAP ↔ Price Alert Automation** | Chef must manually monitor; missed cost increases | **HIGH** |
| **Maitre ↔ Demand-to-Schedule Bridge** | Manual Excel consolidation; 3-4 hours weekly | **HIGH** |
| **Excel ↔ Salar Bidirectional Validation** | Formula loss; system rejection cycles | **MEDIUM** |
| **HR Master ↔ All Systems Sync** | Duplicate employee records; inconsistent data | **MEDIUM** |
| **Biometric ↔ Payroll Middleware** | 4 days manual HR review; high dispute rate | **CRITICAL** |

---

## 3. DATA INVENTORY

### Available Sources

**Total Excel Files Analyzed:** 51 files (8 MB combined)

**By Company:**
- **Bolivia Foods:** 4 files (La Guardia restaurant group)
- **Los Tajibos:** 47 files (hotel, restaurants, housekeeping, events, marketing)

### Data Quality Assessment

| Category | Score | Notes |
|----------|-------|-------|
| **Structure** | 9/10 | Consistent schema across assignment files |
| **Completeness** | 7.5/10 | Some empty cells; unclear if "no data" or "no assignment" |
| **Accuracy** | 8/10 | Well-formed; proper formatting |
| **Documentation** | 4/10 | No metadata; no data dictionary |
| **Accessibility** | 8/10 | Standard XLSX; readable |
| **Version Control** | 2/10 | Multiple copies; no change tracking |
| **Integration Readiness** | 6/10 | Field standardization good; source system unclear for some files |

### Sample Files by Type

**Restaurant Schedules (Weekly):**
- `HORARIO COCINA TERRAZA DEL 01 AL 07 SEPTIEMBRE 2025.xlsx` (38 rows × 18 cols, 66 KB)
- Pattern: 19 files across May–October 2025; embedded charts; 6 worksheets each

**Housekeeping Schedules (Monthly Individual Assignments):**
- `Asignacion horario individual 01-05-2025 al 31-05-2025.xlsx` (20 rows × 39 cols, 79 KB)
- Pattern: 6 files per month; standardized schema (ID, Colaborador, Código, Cargo, Regional, Oficina, Unidad, Centro de costo, date columns)

**Housekeeping Monthly Summaries:**
- `HORARIOS MAYO HK.xlsx` (20 rows × 15 cols, 134 KB)
- Pattern: 7 files (May–November 2025); high variability in sheet counts

**Events & Marketing (Monthly):**
- Individual assignment files; 32–33 staff (Events); 8 staff (Marketing)
- Pattern: 6 files each; consistent 39-column structure

**Bolivia Foods (Scenario/Consolidation):**
- `ESCENARIO Horarios BK LA GUARDIA.xlsx` (500 rows × 219 cols, 133 KB) – Complex with 162 empty columns
- `HORARIOS BK CONSOLIDADO GO LPZ-CBBA dpr.xlsx` (22 rows × 27 cols, 269 KB) – Multi-location consolidation
- `SeguimientoAsistencia - 2025 - 11 La Guardia.xlsx` (28 rows × 247 cols, 68 KB) – Attendance tracking

---

## 4. CONCILIATION MATRIX

### Overview of Data Reconciliation Processes

**10 Major Conciliations Identified** – All currently manual or semi-automated

| ID | Process | System A | System B | Frequency | Current Time | Automatable? |
|----|---------|-----------|---------|-----------| ------------|-----------|
| **C001** | Schedule vs. Actual Attendance | Salar | Biometric | Monthly | 4 days/month | ✓ High (8/10) |
| **C002** | Payroll Validation | Salar | Biometric | Monthly | 4 days/month | ✓ High (8/10) |
| **C003** | Attendance Discrepancy Resolution | Biometric | Excel | Monthly | 4 days/month | ⚠️ Medium (6/10) |
| **C004** | Cost Alerts (SAP vs. Menu) | SAP | Excel | Weekly | 2-4 hrs/week | ✗ Low (3/10) |
| **C005** | Occupancy to Staffing | Opera | Excel | Weekly | 2-3 hrs/week | ✓ High (8/10) |
| **C006** | Restaurant Schedule vs. Demand | Maitre | Salar | Weekly | 3-4 hrs/week | ⚠️ Medium (6/10) |
| **C007** | Excel Consolidation | Excel 1-3 | Central Report | Weekly | 2-3 hrs/week | ⚠️ Medium (7/10) |
| **C008** | Labor Law Compliance | Excel | Salar Rules | Weekly | 2-3 hrs/week | ✓ Simple (9/10) |
| **C009** | Payroll Line Items | Salar | Finance | Monthly | 1-2 hrs/month | ✓ Simple (9/10) |
| **C010** | Supply Chain Cost Matching | SAP | Kitchen Inventory | Weekly | 2-3 hrs/week | ⚠️ Medium (6/10) |

### Top 5 Detailed Flows

#### **C002: Payroll Data Validation (Schedule vs. Biometric)**
**Criticality:** CRITICAL | **Current Pain:** 4 days/month manual review for 70+ people

**Process:**
1. Salar exports scheduled hours (Employee ID, Date, Scheduled Hours)
2. Biometric system exports punch records (Employee ID, Date, Punch-in/out)
3. HR team manually compares: Scheduled ≟ Actual
4. Discrepancies flagged: Missing punch, late arrival (+15 min), early departure, unauthorized absence
5. Exceptions resolved: Medical cert → Auto-approved; Kitchen staff → Jefe de Cocina escalation; Other → HR inquiry
6. Results logged in Excel → Payroll adjustment

**Automation Opportunity:** Clear matching logic (Emp ID + Date), defined thresholds (>15 min variance), structured exceptions.
**Target:** Reduce 4 days → <4 hours/month | **Automatable:** 8/10

---

#### **C005: Occupancy to Staffing (Opera → Housekeeping Schedule)**
**Criticality:** HIGH | **Current Pain:** Manual Excel conversion, 7+ day data lag, daily re-checks

**Process:**
1. Opera pull (Friday): Room status, checkout/checkin times, occupancy forecast
2. Manual calculation: Vacant rooms × Time per room ÷ Productivity = Staff hours needed
3. Distribute across 16 available housekeeping staff (40 hrs/week max, female only)
4. Excel schedule created; Salar upload; Biometric tracking
5. Daily Opera re-checks for mid-week changes (housekeeping enters Opera daily)

**Automation Opportunity:** Clear formula (rooms ÷ cleaner productivity = staff), defined constraints (40h max, 2 apartment staff). Replace Friday-only pull with daily export.
**Target:** <30 min generation time; daily occupancy data available | **Automatable:** 8/10

---

#### **C001: Schedule Planning vs. Actual Attendance Validation**
**Criticality:** CRITICAL | **Current Pain:** Manual verification of 70+ people; frequent payroll disputes

**Process:**
1. Weekly schedule exported from Salar
2. Biometric readers capture daily punch-in/out
3. HR team compares scheduled vs. actual hours
4. Flags: Missing punch, late arrival, early departure, unauthorized absence
5. Exceptions: Medical cert auto-approved; Kitchen staff escalated; Others contacted
6. Results logged → Payroll system → Payment adjustment

**Automation Opportunity:** Straight VLOOKUP merge (Employee + Date), threshold-based flagging (>15 min variance), structured exception handling.
**Target:** Reduce 4 days → <2 hours/month; <5% disputes | **Automatable:** 8/10

---

#### **C004: Cost Alerts (SAP Ingredient Prices vs. Kitchen Recipe Costs)**
**Criticality:** HIGH (Cost Control) | **Current Pain:** No automated alerts; chef must manually monitor

**Process:**
1. SAP holds ingredient master with pricing (no automatic alert mechanism)
2. Suppliers email price change notifications (unstructured)
3. Chef manually assesses: Is this cost increase significant?
4. Decision: Monitor (low impact), or update menu pricing (high impact)
5. Missing: Automated calculation of price change impact (variance % × monthly volume)

**Automation Opportunity:** Partial – Excel can calculate impact formula; SAP may need configuration. Standardize alert thresholds (critical: >200 USD/month, important: 50–200, minor: <50).
**Target:** Chef spends <50% time on alerts; focused on critical increases | **Automatable:** 3/10 (SAP limitation)

---

#### **C006: Restaurant Schedule vs. Demand (Maitre Reservations → Salar)**
**Criticality:** HIGH (Service Quality & Cost) | **Current Pain:** Demand not automatically fed to scheduling; 3-4 hours weekly

**Process:**
1. Maitre reservations exported manually to Excel
2. Historical sales data reviewed for demand patterns (apertura/medio/cierre)
3. Nicolas Monje manually creates optimized schedule (3-4 hours)
4. Constraints: Male 48h/week, female 40h/week, service coverage
5. Salar validation: System sometimes rejects valid schedules → iteration cycle

**Automation Opportunity:** Automate demand aggregation (Maitre + historical), constraint satisfaction (labor laws), Salar pre-validation (eliminate rejections).
**Target:** <30 min manual review; >95% Salar accept rate (vs. current 85%) | **Automatable:** 6/10

---

### Complexity Classification

| Process | Complexity | Why | Automation Score |
|---------|-----------|-----|-----------------|
| **C008: Labor Law Compliance** | **SIMPLE** | Boolean rules (≤48h male, ≤40h female, ≥1 day off); deterministic | 9/10 |
| **C009: Payroll Calculation** | **SIMPLE** | Once hours validated, formula-based (hours × rate + adjustments) | 9/10 |
| **C002: Payroll Validation** | **MEDIUM** | Clear matching (Emp ID + Date); threshold-based flagging (>15 min) | 8/10 |
| **C005: Occupancy-to-Staffing** | **MEDIUM** | Formula-based; constraints defined; daily changes predictable | 8/10 |
| **C001: Schedule vs. Attendance** | **HIGH** | 70+ people scale; exception handling complex (kitchen escalation path) | 7/10 |
| **C006: Demand-to-Schedule** | **HIGH** | Multi-source consolidation; complex business logic; Salar integration gap | 6/10 |
| **C004: Cost Alerts** | **VERY HIGH** | SAP has no alert system; supplier communication unstructured (email) | 3/10 |

---

## 5. PRIORITIZED USER STORIES

### Must Have (Blocks Work)

**User Story M1: Labor Law Compliance Validation**
> As HR Manager (Maria Laura), I need to ensure all schedules respect Bolivia labor law (48h male, 40h female, ≥1 day off) **so that** we avoid regulatory penalties and Salar rejections.

- **Acceptance Criteria:**
  - Every schedule automatically validates against constraints before Salar upload
  - Violations flagged immediately with specific rule broken
  - Compliance score shown (100% = all constraints satisfied)
  - Zero rejected schedules due to labor law violations

- **Current State:** Manual Excel calculation; ~15% Salar rejection rate
- **Success Metric:** >95% Salar accept rate; zero manual constraint checking

---

**User Story M2: Attendance Validation & Payroll Accuracy**
> As Finance Manager, I need automated matching of scheduled hours vs. biometric attendance **so that** payroll is accurate and disputes are resolved in <2 hours (vs. 4 days monthly).

- **Acceptance Criteria:**
  - System compares Salar schedule vs. biometric punch records by Employee + Date
  - Discrepancies flagged with category (missing punch, late, early, over-time)
  - Medical certificates auto-approve absences
  - Exception list (<30% of staff) escalated to HR for follow-up
  - Excel discrepancy log generated with staff contact status

- **Current State:** Manual HR review of 70+ people for 4 days/month
- **Success Metric:** Reduce manual review to <4 hours/month; <3% payroll disputes

---

### Should Have (Saves Time)

**User Story S1: Schedule Optimization with Demand Forecast**
> As Operations Manager (Nicolas), I need demand forecast (reservations + historical trends) **so that** I can generate optimized schedules in <30 minutes and reduce unproductive staff hours.

- **Acceptance Criteria:**
  - Maitre reservations automatically exported and aggregated by date/meal period
  - Historical demand patterns applied (apertura/medio/cierre staffing rules)
  - Schedule generation considers: Labor law constraints, service coverage, cost minimization
  - Salar pre-validation ensures >95% accept rate (no rejection cycles)
  - <30 min manual review time (vs. 3-4 hours)

- **Current State:** Manual 3-4 hour weekly planning; 85% Salar accept rate
- **Success Metric:** <30 min planning time; >95% Salar accept rate; 1 FTE cost reduction per location

---

**User Story S2: Daily Occupancy-to-Staffing Automation**
> As Housekeeping Manager, I need daily occupancy data from Opera **so that** I can generate staffing schedules in real-time and respond to mid-week changes without manual Excel work.

- **Acceptance Criteria:**
  - Opera data pulled daily (not just Friday)
  - Automatic calculation: Vacant rooms × Time per room ÷ Cleaner productivity = Staff hours
  - 40-hour/week constraint enforced
  - Daily staffing need highlighted vs. available staff
  - Alerts if insufficient staff for target room clean count

- **Current State:** Friday-only pull; 7+ day lag; daily manual Opera checks; paper backup sheets
- **Success Metric:** Daily occupancy data available; eliminate paper schedules; 50% reduction in re-check time

---

**User Story S3: Cost Alert Prioritization**
> As Jefe de Cocina (Kitchen Head), I need automatic alerts when ingredient prices increase **so that** I can focus on critical cost increases (not minor ones) and update menus/sourcing proactively.

- **Acceptance Criteria:**
  - SAP price changes automatically detected (vs. baseline)
  - Impact calculated: Price variance % × Monthly volume used
  - Priority ranked: Critical (>200 USD/month), Important (50–200), Minor (<50)
  - Email alert sent to chef with recommended action
  - No manual email snooping required

- **Current State:** Zero automated alerts; chef manually monitors emails; many missed increases
- **Success Metric:** Chef action rate improved 40%; cost increases detected within 24h of SAP update

---

### Nice to Have (Incremental)

**User Story N1: Demand Forecasting (2-Week Lookahead)**
> As Operations Manager, I need occupancy forecast for the next 2 weeks **so that** I can finalize schedules in advance and reduce mid-week changes.

- **Acceptance Criteria:**
  - Historical occupancy patterns analyzed by season, day of week, special events
  - 2-week forecast generated with confidence level
  - Special events flagged (groups, conferences)
  - Compare actual vs. forecast to improve model

- **Current State:** Friday-only reactive planning
- **Success Metric:** Schedule finalized 2 weeks ahead; 50% reduction in mid-week changes

---

**User Story N2: Intelligent Scheduling with AI**
> As Operations Manager, I need an AI scheduling engine **so that** schedules are optimized for cost, service quality, and labor law compliance automatically.

- **Acceptance Criteria:**
  - Inputs: Demand forecast, staff availability, labor law constraints
  - AI generates 3 schedule options with trade-off analysis (cost vs. service quality)
  - Manual override allowed with impact warning
  - Continuous learning from actual attendance vs. forecast

- **Current State:** Manual optimization by Nicolas
- **Success Metric:** <15 min to generate and select schedule; 1 FTE cost reduction; zero service quality issues

---

## 6. SUGGESTED ROADMAP

### Phase 1: Quick Wins (Weeks 1–2)
**Goal:** Reduce manual HR effort 50%; improve schedule rejection rate to >90%

**Deliverables:**
1. **QW001: Labor Law Compliance Validation Formula**
   - Create Excel formula: SUM hours by gender, validate ≤48h (male), ≤40h (female), ≥1 day off
   - Embed in all schedule templates
   - Output: Pre-validated schedule (eliminates Salar rejections)
   - **Owner:** Nicolas Monje + Maria Laura
   - **Effort:** 1–2 weeks
   - **ROI:** Reduce Salar rejections from 15% → 5%

2. **QW002: Attendance Variance Flagging**
   - Export Salar schedule (Emp ID, Date, Scheduled Hours)
   - Export Biometric (Emp ID, Date, Punch Times)
   - VLOOKUP merge on Emp ID + Date
   - Calculate variance; flag if |variance| > 15 min
   - Auto-approve medical certificates; escalate kitchen staff; contact other staff
   - Output: Exception list (30% of staff) for HR review instead of 100%
   - **Owner:** Maria Laura Parada
   - **Effort:** 2–3 weeks
   - **ROI:** Reduce manual review from 4 days → <4 hours/month

3. **QW004: Restaurant Demand Template**
   - Create Excel: Date, Meal (Breakfast/Lunch/Dinner), Expected Covers, Historical Avg, Peak Hour, Staff Positions Needed
   - Formula: Covers ÷ Productivity per server = Positions needed
   - Connect to Maitre data + historical sales
   - Output: Demand forecast fed directly to scheduling input
   - **Owner:** Nicolas Monje
   - **Effort:** 2–3 weeks
   - **ROI:** Reduce 3-4 hour manual analysis to <1 hour

4. **QW005: Payroll Calculation Automation**
   - Template: Employee, Validated Hours, Hourly Rate, Overtime Hours, Deductions, Gross, Net
   - Formulas: Regular Pay = Min(Hours, 40) × Rate; Overtime = Max(0, Hours-40) × Rate × 1.5
   - Lock formula to prevent manual edits
   - **Owner:** Finance / Maria Laura
   - **Effort:** 2–3 weeks
   - **ROI:** 100% payroll accuracy; <2 hours to generate file

**Expected Phase 1 Outcome:**
- HR manual effort reduced 60–70%
- Salar rejection rate improved from 85% → 92%
- Payroll errors reduced 80%
- Schedule planning time: 3-4 hrs → 2.5-3 hrs/week

---

### Phase 2: Core Integrations (Weeks 3–6)
**Goal:** Enable daily occupancy updates; reduce planning time 40%; improve cost awareness

**Deliverables:**

1. **QW003: Occupancy Data Standardization**
   - Document Opera export format
   - Create daily (not Friday-only) Excel import template
   - Formula: (Vacant rooms × Time per room) ÷ Productivity = Staff hours
   - Compare actual vs. Friday forecast to flag significant variance
   - **Owner:** Housekeeping Manager
   - **Effort:** 2 weeks
   - **ROI:** Daily occupancy data; 50% reduction in re-check time

2. **QW006: Attendance Exception Auto-Approval**
   - Maintain list of pre-approved absences (dates, employee ID)
   - Flag employees with valid medical certificates on file
   - Auto-approve if absence on pre-approved date
   - Output: Only 20–30% of exceptions escalated to HR (vs. 100%)
   - **Owner:** Maria Laura
   - **Effort:** 3–4 weeks
   - **ROI:** Reduce HR manual review 30%

3. **QW007: Cost Alert Priority Ranking**
   - Formula: Impact = Price Change % × Monthly Volume Used
   - Classify: Critical (>200 USD/month), Important (50–200), Minor (<50)
   - Route alerts: Critical → Email immediately; Important → Weekly digest; Minor → Ignore
   - Cross-reference with restaurant-specific recipes
   - **Owner:** Diego + Nicolas
   - **Effort:** 2–3 weeks
   - **ROI:** Chef focuses on critical alerts; 40% improvement in action rate

4. **QW008: Excel Template Standardization**
   - Create standard format: Employee columns (ID, Name, Position), Date columns, Total Hours, Days Off
   - Embed locked formulas for validation
   - Data validation dropdowns for status codes (standardized: 08:00-17:00, Día libre, Enfermedad)
   - Metadata sheet (created_date, updated_date, version)
   - Rollout across all locations
   - **Owner:** All Managers
   - **Effort:** 2–3 weeks
   - **ROI:** 100% template usage; zero formula loss

**Expected Phase 2 Outcome:**
- Restaurant planning time: 2.5-3 hrs → 2-2.5 hrs/week
- Housekeeping: Daily occupancy data available
- Cost alerting: Chef action rate improved 40%
- Payroll validation: Further 30% efficiency gain

---

### Phase 3: AI Hub (Weeks 7–12)
**Goal:** Full automation; 2-week advance scheduling; 1 FTE cost reduction per location

**Deliverables:**

1. **QW009: Occupancy Forecasting Extension** (Strategic)
   - Analyze 12 months historical Opera data for patterns (season, day of week, special events)
   - Create 2-week occupancy forecast with confidence levels
   - Flag special events (conferences, groups)
   - Enable schedule finalization 2 weeks ahead (vs. Friday-only reactive)
   - **Owner:** Housekeeping Manager + Analytics
   - **Effort:** 4–6 weeks
   - **ROI:** 50% reduction in mid-week schedule changes

2. **QW010: Salar Pre-Validation Engine** (Strategic)
   - Document all Salar business rules (labor law, availability, shift patterns)
   - Create Excel validation layer that mirrors Salar logic
   - Pre-upload quality check: "This schedule will pass Salar with X% confidence"
   - Flag issues in Excel (faster iteration than Salar cycle)
   - **Owner:** Nicolas + Salar Admin
   - **Effort:** 4–5 weeks
   - **ROI:** >95% first-time Salar accept rate (vs. 85%)

3. **C006 Full Automation: AI Schedule Engine**
   - Inputs: Demand forecast (Maitre + historical), Staff availability (Salar), Labor law constraints (48h male, 40h female)
   - AI generates optimized schedule (minimize cost, maintain service coverage)
   - Output: 3 schedule options with trade-off analysis
   - Direct Salar integration (if possible) or validated Excel export
   - Continuous learning from actual attendance vs. forecast
   - **Owner:** Development Team
   - **Effort:** 8–12 weeks
   - **ROI:** <30 min manual review; 1 FTE cost reduction per location

4. **C002 Full Automation: Payroll-Biometric Bridge**
   - Middleware between Salar and Biometric system
   - Auto-detect and flag discrepancies (missing punch, late, early, over-time)
   - Categorize exceptions (medical, business, disciplinary)
   - Generate discrepancy log with staff contact status
   - Feed to payroll system with zero manual review (for compliant cases)
   - **Owner:** Finance + Development
   - **Effort:** 6–8 weeks
   - **ROI:** 4 days → <30 min monthly HR effort

**Expected Phase 3 Outcome:**
- Restaurant planning time: 3-4 hrs → <30 min/week
- Housekeeping: AI-optimized schedule 2 weeks ahead
- AI system handles demand-to-schedule optimization
- 1 FTE cost reduction per location achieved
- Salar rejection rate <5%
- Payroll validation: <30 min vs. 4 days

---

## 7. RISKS AND DEPENDENCIES

### Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| **Salar API Unavailable** | Medium | Cannot direct integrate schedules; manual upload required | Plan for Excel export workaround; document Salar API capability early |
| **Opera Data Format Inconsistent** | Medium | Daily export parsing fails; manual fallback needed | Standardize Opera export early; test with actual data |
| **Biometric System No Export** | Low | Cannot automate attendance validation | Confirm biometric export capability in Week 1 discovery |
| **Formula Loss on Format Conversion** | Medium | Excel-to-Salar transfer breaks calculations | Plan for pre-validated Excel export; avoid CSV conversion |
| **Maitre Integration Limited** | Medium | Demand data remains manual export | Confirm Maitre API/export capability; plan manual export if needed |

### Organizational Risks

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|-----------|
| **Staff Resistance to 1-Day-Off Policy** | High | Morale impact; union pushback; schedule rejection | Communicate change early; address labor concerns; get union sign-off |
| **Change Resistance (Manual to Automated)** | Medium | Users prefer Excel; low AI system adoption | Involve Nicolas + Maria Laura in design; demonstrate quick wins early |
| **Data Privacy Concerns** | Low | Biometric data sharing between systems | Confirm data governance policy; ensure compliance with local privacy laws |
| **Key Person Dependency (Nicolas)** | High | Project lead has critical knowledge; if unavailable, project stalls | Document decision rules; involve backup staff early |

### Data Quality Dependencies

| Dependency | Status | Required Action |
|-----------|--------|-----------------|
| **Salar System Validation Rules** | ❌ Not documented | Week 1: Extract & document all Salar constraints from system |
| **Opera Export Schema** | ⚠️ Partially known | Week 1: Confirm room status, checkout/checkin fields, date formats |
| **Biometric System Integration** | ❌ Unclear | Week 1: Confirm Salar ↔ Biometric data flow; availability of export API |
| **SAP Price Alert Capability** | ❌ Not documented | Week 1: Confirm if SAP can be configured for automated alerts; if not, plan Excel formula workaround |
| **Maitre Reservation Export** | ⚠️ Manual only | Week 1: Confirm export frequency, data format, completeness |
| **HR Master Data Sync** | ❌ No process defined | Week 1–2: Establish baseline; document sync process; identify gaps |

### Dependencies on Stakeholder Engagement

| Stakeholder | Required Action | Impact if Missing |
|-------------|-----------------|------------------|
| **Nicolas Monje (Project Lead)** | Provide schedule decision rules; validate AI output | Project cannot define success; AI system may not match business logic |
| **Maria Laura Parada (HR Director)** | Approve labor law constraints; provide exception handling rules | Cannot automate payroll validation; compliance risk |
| **Housekeeping Manager** | Provide occupancy-to-staffing formula; confirm productivity targets | Cannot optimize housekeeping schedule |
| **Jefe de Cocina / Diego (Kitchen)** | Provide cost alert thresholds; menu update decision rules | Cannot automate cost alerting; continue manual monitoring |
| **Salar System Admin** | Document validation rules; provide API access (if possible) | Cannot integrate with Salar; schedules remain manual export/import |

---

## 8. DISCOVERY QUESTIONS FOR PM

**Must Resolve Before Phase 1 Start:**

### System Access & Integration

1. **SAP Price Alert Configuration**
   - ❓ Can SAP be configured to send automatic price change alerts?
   - ❓ If not, does SAP expose a data API for polling price updates?
   - ❓ Alternative: Are price updates only available via supplier email?

2. **Salar API Availability**
   - ❓ Does Salar expose an API for schedule upload/validation?
   - ❓ If yes, what are the authentication, schema, error handling requirements?
   - ❓ If no, confirm manual Excel export/import is acceptable workflow

3. **Opera Data Export Capability**
   - ❓ Can Opera data be exported automatically daily (or does Friday manual pull remain)?
   - ❓ What fields are included in the export? (room#, status, checkout/checkin times, occupancy %)
   - ❓ What format is export available in (Excel, CSV, API)?

4. **Biometric System Integration**
   - ❓ How does biometric data flow to Salar? (Is it real-time or batch export?)
   - ❓ Can biometric data be exported with Employee ID + Date + Punch times?
   - ❓ What frequency (daily, weekly, monthly)?

5. **Maitre Reservation Export**
   - ❓ What fields are included in Maitre export? (Date, Time, Party Size, Table, Guest Name)
   - ❓ Can export be automated or is manual download required?
   - ❓ What is export frequency (daily, weekly, on-demand)?

### Business Logic & Decision Rules

6. **Labor Law Compliance Validation**
   - ❓ Are the 48h (male) / 40h (female) / 1 day-off rules absolute, or are there exceptions (e.g., special events)?
   - ❓ How is a "day off" counted (24 hours consecutive, or any 12-hour gap)?
   - ❓ Are there different rules for different departments (kitchen vs. housekeeping)?

7. **Payroll Validation Exception Handling**
   - ❓ What is the formal process for medical certificates? (Who approves, what documentation is required?)
   - ❓ Are there pre-approved absences (holidays, company business)? How is this tracked?
   - ❓ What is the policy for late arrivals / early departures? (Are they automatically deducted, or require manager approval?)
   - ❓ What is the variance threshold for flagging (currently assumed 15 min; confirm)?

8. **Restaurant Schedule Demand Rules**
   - ❓ What is the average covers per server per shift? (Affects staffing calculation)
   - ❓ Are there different ratios for different meal periods (breakfast vs. lunch vs. dinner)?
   - ❓ What is the minimum coverage required during each meal period? (E.g., at least 2 servers on floor)
   - ❓ Are there special rules for events, groups, or private dining?

9. **Housekeeping Staffing Formula**
   - ❓ What is the target rooms cleaned per housekeeper per day? (Currently assuming 14 rooms/day; confirm)
   - ❓ How much time per room (checkout cleaning, arrival cleaning, maintenance)?
   - ❓ Are apartment cleanings (2 staff) separate from room cleanings? Do they have different productivity targets?
   - ❓ Are there seasonal variations (high season vs. low season)?

10. **Cost Alert Thresholds**
    - ❓ What is the cost impact threshold for a "critical" alert? (Currently assuming >200 USD/month; confirm)
    - ❓ Should alerts be per-recipe or per-restaurant, or consolidated?
    - ❓ Who should receive alerts (all kitchen heads, or specific chef per restaurant)?
    - ❓ What actions are expected after an alert? (Menu price update, ingredient substitution, order change?)

### Project Constraints & Budget

11. **Budget & Timeline**
    - ❓ What is the total budget for this automation project?
    - ❓ Are there preferred implementation dates or go-live deadlines?
    - ❓ Can external development resources be allocated (or internal staff only)?
    - ❓ What is the expected ROI threshold (months to payback)?

12. **Stakeholder Sign-Off Process**
    - ❓ Who is the executive sponsor? (Needs to approve budget, timeline, scope changes)
    - ❓ What is the approval process for schedule changes (e.g., 1-day-off policy)?
    - ❓ Are union agreements involved? (Labor implications of scheduling changes)
    - ❓ What is the process for communicating changes to affected staff?

13. **Data Privacy & Compliance**
    - ❓ Are there data privacy requirements (GDPR, Bolivia local law) for biometric data?
    - ❓ Who is responsible for data governance (access, retention, deletion)?
    - ❓ Are there audit requirements for payroll validation?

14. **Current Salar Rejection Rate Details**
    - ❓ What specific validation rules does Salar reject schedules on? (Document the last 10 rejections)
    - ❓ Is rejection due to labor law constraints, or business rules?
    - ❓ Can Salar validation rules be customized?

15. **Success Metrics & KPIs**
    - ❓ What is the target cost reduction from 1 FTE elimination? (Confirm FTE salary)
    - ❓ What is acceptable service quality (zero complaints, or <5%)?
    - ❓ What is the target schedule adoption rate (100%, or acceptable with exceptions)?
    - ❓ Are there other KPIs (payroll accuracy %, staff satisfaction %, etc.)?

---

## 9. ANNEXES

### A. File Inventory Summary

**Total Files by Department:**

| Department | Company | Files | Type | Date Range |
|-----------|---------|-------|------|-----------|
| **Restaurantes** | Bolivia Foods | 4 | Scenario/Consolidation | Various |
| **Restaurantes** | Los Tajibos | 19 | Weekly Schedule | May–Oct 2025 |
| **Housekeeping** | Los Tajibos | 13 | Monthly + Individual | May–Nov 2025 |
| **Eventos** | Los Tajibos | 6 | Monthly Individual | May–Oct 2025 |
| **Marketing** | Los Tajibos | 6 | Monthly Individual | Apr–Oct 2025 |
| **TOTAL** | Both | **51** | Mixed | 2025 |

**Data Characteristics:**

| Metric | Value |
|--------|-------|
| Total Size | ~8 MB |
| Total Data Rows | 2,500+ |
| Total Worksheets | 200+ |
| Files with Charts | 21 |
| Empty Column Average | 2.5% per file |
| Metadata Documentation | None |

### B. Glossary

| Term | Definition |
|------|-----------|
| **Apertura** | Opening service shift (typically morning) |
| **Biometric System** | Hardware that captures punch-in/punch-out times via fingerprint or badge |
| **Centro de Costo** | Cost center code for finance tracking |
| **Cierre** | Closing service shift (typically evening) |
| **Código** | Employee badge/ID code |
| **Colaborador** | Employee full name |
| **Conciliation** | Process of matching data between two systems to ensure consistency |
| **Día Libre** | Day off (leave status) |
| **Económato** | Centralized purchasing/supply unit |
| **Enfermedad** | Sick leave (status code) |
| **FTE** | Full-Time Equivalent (one person working 40–48 hrs/week) |
| **HR/HRMS** | Human Resources Management System |
| **Jefe de Cocina** | Head Chef / Kitchen Manager |
| **Maitre** | Restaurant reservation management system |
| **Medio** | Mid-service shift (typically afternoon/evening gap) |
| **Ocupación** | Room occupancy / occupancy data |
| **Opera** | Hotel management system |
| **Salar** | Payroll and attendance management system |
| **SAP** | Enterprise Resource Planning (ERP) system for cost management |
| **Turno** | Work shift / work period |
| **Unidad** | Organizational unit (Kitchen, Housekeeping, Events, Marketing) |
| **VPN** | Virtual Private Network (secure remote access) |

### C. Key Personnel & Contacts

| Name | Role | Department | Key Responsibility | System Access |
|------|------|-----------|-------------------|----------------|
| **Nicolas Monje** | Project Lead / Operations Manager | Management | Schedule optimization, project direction | Salar, Excel, Opera (indirect) |
| **Maria Laura Parada** | HR Director | Human Resources | Payroll validation, labor law compliance | Salar, HR/HRMS, Payroll |
| **Amaya** | HR Operations Specialist | Human Resources | Data entry, system administration | Salar, HR/HRMS |
| **Housekeeping Manager** | Supervisor | Housekeeping | Occupancy-to-staffing conversion | Opera, Salar, Excel |
| **Diego** | Chef / Food Cost Manager | Kitchen | Menu costing, price monitoring | SAP, Excel |
| **Jefe de Cocina** | Head Chef | Kitchen | Staff coordination, cost alerts | Salar, SAP |
| **Gualberto** | Centralization Coordinator | Supply Chain | Supplier quote consolidation | Excel, SAP |
| **Christian** | Data Entry / SAP Operator | Administration | Purchase order entry, pricing | SAP, Excel |
| **Harold** | Data Entry / SAP Operator | Administration | Purchase order entry, pricing | SAP, Excel |
| **Marcelo** | Restaurant Manager | Restaurantes | Schedule confirmation, staff coordination | Salar, Excel, SAP |
| **Sila** | Restaurant Manager | Restaurantes | Schedule confirmation, staff coordination | Salar, Excel, SAP |

---

## CONCLUSION

This automation roadmap addresses **1,034–1,540 manual hours annually** across schedule management and payroll validation. **Phase 1 Quick Wins** (Weeks 1–2) deliver immediate ROI with minimal technical risk:

- Labor law compliance validation (reduce Salar rejections 15% → 5%)
- Attendance variance flagging (reduce manual review 4 days → <4 hours/month)
- Demand template (reduce planning analysis <1 hour)
- Payroll formula automation (100% accuracy, <2 hours monthly)

**Phase 2 Core Integrations** (Weeks 3–6) enable daily occupancy updates and cost alerting.

**Phase 3 AI Hub** (Weeks 7–12) delivers full automation with 1 FTE cost reduction per location and <30 min weekly planning.

**Next Step:** PM approval of this roadmap + kickoff Week 1 discovery to resolve 15 pending questions about system capabilities and business rules.

---

**Document Prepared By:** AI Huevos Financial-Automation-Swarm
**Date:** February 3, 2026
**Status:** READY FOR PM REVIEW & APPROVAL
**Recommended Review Time:** 30–45 minutes

⚠️ = Inferred based on context (requires confirmation)
❓ = Pending explicit stakeholder response
✓ = Confirmed by analysis
