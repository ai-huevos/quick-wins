# Conciliation Matrix Report: Schedule Management & Financial Processes

**Generated:** February 3, 2026
**Status:** COMPLETE - Based on transcript analysis, Excel inventory, and system landscape
**Scope:** Grupo Doria Medina (Bolivia Foods, Los Tajibos)
**Focus:** Data reconciliation processes across SAP, Salar, Opera, and Excel systems

---

## 1. CONCILIATION MATRIX - KEY PROCESSES REQUIRING DATA RECONCILIATION

| ID | Process Name | System A | System B | Field A | Field B | Frequency | Owner | Current Time | Automatable? |
|----|--------------|----------|----------|---------|---------|-----------|-------|--------------|-------------|
| **C001** | Schedule Planning vs. Actual Attendance | Salar (Schedule) | Biometric System (Actual) | Scheduled Hours | Punch-in/Punch-out Records | Monthly | Maria Laura Parada | 4 days/month | ⚠️ Medium |
| **C002** | Payroll Validation (Schedule vs. Biometric) | Salar (Scheduled) | Salar (Attendance) | Employee ID, Date, Hours | Employee ID, Date, Actual Hours | Monthly | HR Department | 4 days/month | ✓ High |
| **C003** | Attendance Discrepancy Resolution | Biometric (Truth Source) | Excel (Manual Log) | Punch Records | Typed Explanations | Monthly | Maria Laura + Jefe de Cocina | 4 days/month | ⚠️ Medium |
| **C004** | Cost Alerts (SAP vs. Menu Pricing) | SAP (Ingredient Prices) | Excel (Recipe Costs) | Product ID, Price | Recipe Code, Unit Cost | Weekly/Reactive | Diego + Jefe de Cocina | 2-4 hours/week | ✗ Low |
| **C005** | Occupancy to Staffing Conversion | Opera (Occupancy) | Excel (Schedule) | Room Status, Checkout/Checkin | Staff Assignments, Daily Hours | Weekly (Friday Pull) | Housekeeping Manager | 2-3 hours/week | ✓ High |
| **C006** | Restaurant Schedule vs. Occupancy | Maitre (Reservations) | Salar (Schedule) | Expected Guests, Tables | Staff Assigned, Service Hours | Weekly | Nicolas Monje | 3-4 hours/week | ⚠️ Medium |
| **C007** | Excel Consolidation (Multiple Sources) | Excel 1, 2, 3 | Central Report | Location-specific data | Consolidated View | Weekly/Monthly | Gualberto + Administrators | 2-3 hours/week | ⚠️ Medium |
| **C008** | Labor Law Compliance Validation | Excel (Schedule) | Salar Validation Rules | Calculated Hours | System Constraints (48h male/40h female) | Weekly | Nicolas Monje + Maria Laura | 2-3 hours/week | ✓ High |
| **C009** | Payroll Line Items (Salar to Finance) | Salar (Attendance Validated) | Excel (Payroll Report) | Employee ID, Hours, Rate | Salary Calculation, Deductions | Monthly | Finance Team | 1-2 hours/month | ✓ High |
| **C010** | Supply Chain Cost (SAP to Kitchen) | SAP (Purchase Prices) | Kitchen Inventory (Manual) | Supplier Invoice, Unit Cost | Actual Receipt, Cost Check | Weekly/As-needed | Economato + Kitchen Head | 2-3 hours/week | ⚠️ Medium |

---

## 2. DETAILED RECONCILIATION FLOWS - TOP 5 CRITICAL CONCILIATIONS

### 2.1 Conciliation C002: Payroll Data Validation (Schedule vs. Biometric vs. Salar)

**Criticality:** CRITICAL
**Current Pain:** 4 days per month manual review for 70+ people
**Error Rate:** Frequent staff disputes ("no me pagaron esto acá")

```mermaid
graph TD
    A["📊 Salar Schedule<br/>Week of Data"] -->|Export| B["📋 Schedule Data<br/>Employee ID, Date, Scheduled Hours"]
    C["📊 Biometric System<br/>Weekly Punch Records"] -->|Extract| D["📋 Actual Attendance<br/>Employee ID, Date, Punch Times"]

    B -->|Import| E["⚖️ Payroll Validation Engine<br/>Scheduled vs Actual Comparison"]
    D -->|Import| E

    E -->|Identifies| F{"Discrepancies<br/>Found?"}

    F -->|No| G["✓ Approved for Payroll<br/>Process"]
    F -->|Yes| H["👤 HR Manual Review<br/>4 Days Work"]

    H -->|Exception Handling| I["📧 Staff Inquiry<br/>Request Explanation"]
    H -->|Medical/Business| J["✓ Validated Exception<br/>Schedule Exception Record"]

    I -->|Staff Response| K["📄 Excel<br/>Discrepancy Log"]
    J -->|Approved| K
    K -->|Process| L["💰 Payroll Calculation<br/>with Approved Adjustments"]

    G -->|Direct| L
    L -->|Output| M["✓ Processed Payroll<br/>Salary Payment"]

    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style H fill:#ffccbc
    style K fill:#fff3e0
    style M fill:#c8e6c9
```

**Reconciliation Logic:**
1. **Extract Data:** Salar exports scheduled hours, Biometric exports punch records (both by Employee ID + Date)
2. **Match Key:** Employee ID + Date (primary), Department (secondary validation)
3. **Compare Fields:**
   - Scheduled Hours vs. Actual Hours (variance threshold: >15 minutes discrepancy = flag)
   - Expected shift time vs. actual punch times
   - Days scheduled vs. days worked
4. **Flag Categories:**
   - Missing punch-in (no record)
   - Late arrival (>15 min)
   - Early departure (>15 min)
   - Unauthorized absence
   - Over-time (Actual > Scheduled)
5. **Exception Resolution:**
   - Automatic: Medical certificate on file → Accepted absence
   - Manual: Jefe de Cocina escalation for kitchen staff → HR contact
   - Other: HR initiates staff inquiry for explanation
6. **Output:** Excel discrepancy log → Payroll system → Payment adjustment

**Current vs. Target State:**
- **Current:** Manual review of biometric vs. schedule, 4 days/month per 70+ people
- **Target:** Automated matching engine with exception escalation, <2 hours/month
- **Automatable:** YES - Clear matching logic, defined rules, threshold-based flagging

---

### 2.2 Conciliation C005: Occupancy to Staffing (Opera → Housekeeping Schedule)

**Criticality:** HIGH
**Current Pain:** Manual Excel conversion, 7+ day data lag, daily re-checks needed
**Impact:** Over/under-staffing, cost inefficiency

```mermaid
graph TD
    A["📊 Opera System<br/>Room Occupancy Data<br/>Pulled Friday"] -->|Manual Export| B["📋 Occupancy Report<br/>Room#, Status, Checkout/Checkin Dates/Times"]

    B -->|Manual Calculation| C["👤 Housekeeping Manager<br/>Converting Rooms to Staff Need"]

    C -->|Room Count Analysis| D["📊 Occupied Rooms Count<br/>Checkout Cleanings Required<br/>Arrival Cleanings Required<br/>Maintenance Rooms"]

    D -->|Capacity Planning| E["⚖️ Staffing Formula<br/>Rooms ÷ Rooms/Cleaner/Day = Staff Needed"]

    F["📊 Salar System<br/>16 Available Housekeeping Staff"] -->|Staff Availability| E

    E -->|Generate Schedule| G["📋 Excel Schedule<br/>Daily Staff Assignments<br/>Rooms per Person<br/>Daily Hours"]

    G -->|Manual Validation| H["✓ Approved Schedule"]
    H -->|Entry| I["📊 Salar System<br/>Upload Schedule"]

    I -->|Daily Feed| J["📊 Biometric System<br/>Attendance Tracking"]

    A -.->|Daily Changes<br/>Recheck Opera| C

    C -->|"Manual Adjustment<br/>Mid-week Changes"| G

    style A fill:#e1f5ff
    style B fill:#fff3e0
    style C fill:#f3e5f5
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#e1f5ff
    style G fill:#fff3e0
    style H fill:#c8e6c9
    style I fill:#e1f5ff
    style J fill:#e1f5ff
```

**Reconciliation Logic:**
1. **Extract Data:**
   - From Opera: Room status (Occupied/Vacant/Maintenance), Checkout date/time, Checkin date/time, Expected stay duration
   - From Salar: Staff list (16 people), Availability (constraints: max 40 hrs/week, female only), Current assignments
2. **Matching Rules:**
   - 1 cleaner can handle ~14 rooms/day (target productivity metric)
   - Checkout cleaning: ~45 min per room
   - Arrival/prep: ~30 min per room
   - Maintenance rotation: 2 staff dedicated to apartments (separate from 14 room staff)
3. **Calculate Need:**
   - Vacant rooms needing cleaning = Checkout today + Maintenance
   - Staff hours needed = (Vacant rooms × Time per room) / 60
   - Daily schedule assignment = Distribute across available staff respecting 40-hour/week limit
4. **Validation:**
   - Sum hours per person ≤ 40 hours/week
   - All vacant rooms assigned
   - Coverage for both apartment (2) and room (14) teams
   - Days off rotation respected
5. **Issue Detection:**
   - Insufficient staff flagged if rooms > available capacity
   - Over-allocation flagged if staffing exceeds 40 hrs/week
   - Mid-week occupancy changes detected during daily Opera re-checks
6. **Output:** Excel schedule → Salar upload → Biometric tracking

**Current vs. Target State:**
- **Current:** Manual Friday Excel conversion, daily Opera checks, 7+ day lag, paper backup sheets
- **Target:** Automated occupancy-to-schedule with real-time or daily updates, <30 min generation time
- **Automatable:** YES - Clear calculation formula, defined constraints, standardized productivity metrics

---

### 2.3 Conciliation C001: Schedule Planning vs. Actual Attendance Validation

**Criticality:** CRITICAL
**Current Pain:** Manual verification of 70+ people, frequent payroll disputes
**Effort:** 4 days/month, cannot scale

```mermaid
graph TD
    A["📊 Salar System<br/>Scheduled Assignments<br/>Week of Data"] -->|Weekly Export| B["📋 Schedule Matrix<br/>Employee ID, Name, Dates, Shift Times, Hours"]

    C["📊 Biometric Readers<br/>Daily Punch Records<br/>Throughout Month"] -->|System Integration| D["📊 Salar Attendance Logs<br/>Employee ID, Punch-in/out Times, Date"]

    B -->|Baseline Setup| E["⚖️ Comparison Algorithm<br/>Match by Employee ID + Date"]
    D -->|Actual Records| E

    E -->|Calculate Variance| F["📊 Discrepancy Report<br/>Missing Punches<br/>Late Arrivals (+15min)<br/>Early Departures<br/>Absences"]

    F -->|Filter| G{"Exception<br/>Type?"}

    G -->|Medical Cert on File| H["✓ Auto-Approved<br/>Absence"]
    G -->|Manager Note| I["✓ Auto-Approved<br/>Business Reason"]
    G -->|No Explanation| J["👤 HR Contact Required<br/>Staff Inquiry"]
    G -->|No Response| K["⚠️ Flagged for Payroll<br/>Deduction Applied"]

    J -->|Staff Explains| L["📄 Excel<br/>Discrepancy Log"]
    H -->|Record| L
    I -->|Record| L
    K -->|Record| L

    L -->|Input| M["💰 Payroll System<br/>Calculate Adjustments"]
    M -->|Output| N["✓ Processed Payroll<br/>with Validated Hours"]

    style A fill:#e1f5ff
    style D fill:#e1f5ff
    style B fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style G fill:#fff3e0
    style H fill:#c8e6c9
    style I fill:#c8e6c9
    style J fill:#ffccbc
    style L fill:#fff3e0
    style N fill:#c8e6c9
```

**Reconciliation Logic:**
1. **Data Sources:**
   - Salar: Scheduled shift times, employee assignments, expected hours per person per day
   - Biometric: Actual punch-in and punch-out times, employee presence records
2. **Primary Match Key:** Employee ID + Date
3. **Matching Rules:**
   - If scheduled and biometric record exists: Calculate variance
   - If scheduled but no biometric punch: Flag "Missing punch-in"
   - If biometric punch but no schedule: Flag "Unauthorized hours"
   - If punch-in >15 min after scheduled: Flag "Late arrival"
   - If punch-out >15 min before scheduled end: Flag "Early departure"
4. **Exception Handling:**
   - **Automatic Approval:** Medical certificates, pre-approved absences, company business
   - **Manual Review:** Kitchen staff escalation through Jefe de Cocina, HR follow-up
   - **Threshold:** Variance >15 minutes = Automatic flag (tuning parameter)
5. **Categories:**
   - Missing punch (no record): Requires explanation or payroll deduction
   - Late arrival: May require explanation based on policy
   - Early departure: May require explanation based on policy
   - Over-time: Record for overtime payment
   - Partial day: Calculate actual hours worked
6. **Output:** Excel discrepancy log with staff contact status → Payroll processing

**Current vs. Target State:**
- **Current:** Manual HR review covering 70+ people, 4 days/month, high error rate
- **Target:** Automated matching with exception escalation, <2 hours/month, <5% disputes
- **Automatable:** YES - Clear matching logic, defined variance thresholds, structured exceptions

---

### 2.4 Conciliation C004: Cost Alerts (SAP Ingredient Prices vs. Kitchen Recipe Costs)

**Criticality:** HIGH (Cost Control)
**Current Pain:** No automated alerts, chef must manually monitor, frequent missed increases
**Business Impact:** Undetected cost increases erode margins

```mermaid
graph TD
    A["📊 SAP System<br/>Ingredient Master<br/>Product Price Updates"] -->|Weekly Status| B["📋 SAP Price Report<br/>Product ID, Supplier, Unit Price, Last Update"]

    C["📊 Economato<br/>Supplier Quote Process"] -->|Supplier Email| D["📧 Price Communication<br/>Email from Supplier<br/>Price Change Notice"]

    B -->|Manual Check| E["👨‍🍳 Jefe de Cocina / Diego<br/>Manual Price Monitoring<br/>NO AUTOMATED ALERT"]
    D -->|Alert TO Email| E

    E -->|Recipe Cross-Reference| F["📄 Excel<br/>Recipe Cost Tracking<br/>Ingredient ID, Qty, Unit Cost, Total Cost"]

    F -->|Manual Assessment| G["⚖️ Impact Analysis<br/>Price Change Amount<br/>Volume Used (kg/month)<br/>Cost Impact Calculation"]

    G -->|Decision| H{"Cost Increase<br/>Significant?"}

    H -->|Minor<br/>Low Volume| I["➡️ Monitor<br/>No Action"]
    H -->|Significant<br/>High Volume| J["📋 Menu Revision<br/>Update Pricing or Swap Ingredients"]

    I -->|Ongoing| K["📊 Food Cost %<br/>Tracking"]
    J -->|Update| K

    K -->|Monthly Report| L["💰 Financial Reporting<br/>Food Cost %, Margin Impact"]

    style A fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#ffccbc
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style G fill:#f3e5f5
    style H fill:#fff3e0
    style K fill:#c8e6c9
```

**Reconciliation Logic:**
1. **Data Sources:**
   - SAP: Ingredient master data (Product ID, Unit, Supplier, Current Price, Last Update)
   - Excel: Recipe master (Ingredient ID, Qty per recipe, Cost per unit, Total per recipe)
   - Supplier emails: Price change notifications (manual unstructured)
2. **Matching Rules:**
   - Recipe Ingredient ID ↔ SAP Product ID (primary match key)
   - Unit normalization (kg, liters, units: recipe uses qty, SAP may use different units)
   - Track "Last Known Price" in Excel vs. "Current SAP Price"
3. **Change Detection:**
   - Calculate price variance: (Current Price - Last Known Price) / Last Known Price
   - Flag if variance >5% (tuning parameter)
   - Filter by cost impact: Variance % × Monthly Volume > Threshold (e.g., >100 USD/month)
4. **Impact Assessment (Manual Chef Decision):**
   - Is this a one-time spike or sustained increase?
   - Can we swap to alternative ingredient?
   - Should we update menu prices to maintain margin?
   - Which restaurants/dishes are affected?
5. **Communication Gap:**
   - **Current:** SAP has no automatic alert mechanism
   - **Missing:** Email to Jefe de Cocina when SAP price >Threshold
   - **Missing:** Alert priority (critical vs. informational) based on impact
6. **Output:** Manual decision logged in Excel → Menu pricing updates → Financial reporting

**Current vs. Target State:**
- **Current:** Manual monitoring, reactive alerts via supplier email, no prioritization
- **Target:** Automated SAP alert when price change >X%, filtered by impact (volume × variance), email chef with recommendation
- **Automatable:** PARTIAL - SAP may need configuration for alert rules, Excel formula can calculate impact

---

### 2.5 Conciliation C006: Restaurant Schedule vs. Demand (Maitre Reservations → Salar)

**Criticality:** HIGH (Service Quality & Cost Optimization)
**Current Pain:** Demand data not automatically fed to scheduling, 3-4 hours manual planning
**Opportunity:** Align staff to actual demand, reduce unproductive hours

```mermaid
graph TD
    A["📊 Maitre System<br/>Reservations Database"] -->|Manual Download| B["📋 Excel<br/>Reservation Export<br/>Date, Time, Party Size, Table#"]

    C["📊 Historical Sales Data<br/>Previous Weeks Transactions"] -->|Manual Review| D["📊 Demand Analysis<br/>Expected Guests, Peak Times<br/>Apertura/Medio/Cierre Periods"]

    B -->|Aggregate| D

    D -->|Input to Planning| E["👤 Nicolas Monje<br/>Manual Schedule Creation<br/>3-4 Hours Work"]

    F["📊 Salar System<br/>Staff List<br/>70+ employees"] -->|Export| G["📋 Staff Availability<br/>Employee ID, Name, Availability, Constraints"]

    G -->|Input| E

    E -->|Business Rules| H["📋 Excel<br/>Optimized Schedule<br/>Daily Shifts per Person<br/>Total Hours Calculation"]

    H -->|Validation| I["⚖️ Constraint Check<br/>Male 48h/week<br/>Female 40h/week<br/>Service Coverage"]

    I -->|Valid?| J{Schedule<br/>OK?}

    J -->|No| E
    J -->|Yes| K["📊 Salar Upload<br/>Schedule Load"]

    K -->|System Validation| L{"Salar<br/>Accepts?"}

    L -->|Yes| M["✓ Active Schedule<br/>Next Week"]
    L -->|No| E

    M -->|Execution| N["📊 Biometric System<br/>Attendance Tracking"]

    style A fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#f3e5f5
    style F fill:#e1f5ff
    style G fill:#fff3e0
    style H fill:#fff3e0
    style I fill:#fff3e0
    style J fill:#fff3e0
    style M fill:#c8e6c9
```

**Reconciliation Logic:**
1. **Demand Data Sources:**
   - Maitre: Reservations by date/time/party size
   - Historical sales: Traffic patterns by day of week, meal period (apertura/medio/cierre)
   - Occupancy (for hotels with restaurants): Guest counts
2. **Demand Aggregation:**
   - Group by: Date, Meal Period (Breakfast/Lunch/Dinner)
   - Calculate: Expected covers (party sizes), table turns, estimated duration
   - Identify: Peak hours, gaps, special events
3. **Staffing Requirements:**
   - Define productivity: Covers per server per shift
   - Calculate: Positions needed (Front of house: servers, hosts; Back of house: kitchen, dish)
   - Constraint: Labor hours budget, max per person per week
4. **Schedule Matching Rules:**
   - Match demand periods to available staff
   - Respect male 48h/week, female 40h/week (Bolivia labor law)
   - Ensure minimum coverage for all service periods
   - Optimize to reduce unproductive hours (target: <1 FTE reduction per location)
5. **Validation Layers:**
   - Excel: Hour calculation validation, labor law compliance
   - Salar: System business rules validation (sometimes rejects valid schedules - gap)
6. **Current Gap:** No automated demand-to-schedule bridge
   - Manual extraction from Maitre
   - Manual consolidation in Excel
   - 3-4 hour weekly process
7. **Output:** Excel schedule → Salar upload → Biometric tracking

**Current vs. Target State:**
- **Current:** Manual 3-4 hour planning, demand not automatically integrated, frequent Salar rejections
- **Target:** Automated demand aggregation, AI-driven schedule optimization, <30 min manual review, Salar accept rate >95%
- **Automatable:** YES - Clear demand sources, defined productivity metrics, standardized constraints

---

## 3. COMPLEXITY CLASSIFICATION MATRIX

| ID | Conciliation Name | Complexity | Reason | Automation Score |
|----|------------------|-----------|--------|-----------------|
| **C001** | Schedule vs. Attendance | **HIGH** | Biometric source-of-truth requires exception handling; 70+ people scale; multiple departments with different rules; kitchen staff escalation path | 7/10 |
| **C002** | Payroll Validation | **MEDIUM** | Clear matching logic (Emp ID + Date); defined variance threshold; structured exceptions (medical/business/none); High volume but standardizable | 8/10 |
| **C003** | Attendance Discrepancy Resolution | **MEDIUM** | Biometric is source-of-truth, but explanation/documentation is manual; some auto-approvals possible (medical cert), others require judgment | 6/10 |
| **C004** | Cost Alerts (SAP vs. Menu) | **VERY HIGH** | Supplier communication unstructured (email); manual chef assessment required; impact threshold varies by restaurant; no system automation in SAP | 3/10 |
| **C005** | Occupancy to Staffing | **MEDIUM** | Clear formula (rooms ÷ cleaner productivity = staff needed); defined constraints (40h max, 2 apartment staff); predictable daily changes; Friday pull lag issue | 8/10 |
| **C006** | Restaurant Schedule vs. Demand | **HIGH** | Demand aggregation requires multi-source consolidation (Maitre + historical); business logic complex (service coverage, cost optimization); Salar rejection issues | 6/10 |
| **C007** | Excel Consolidation | **MEDIUM** | Multiple source files with different structures; manual copy-paste workflow; version control issues; duplication problems | 7/10 |
| **C008** | Labor Law Compliance | **SIMPLE** | Straightforward rule validation (48h male, 40h female, ≥1 day off); if-then logic; total hours calculation; deterministic | 9/10 |
| **C009** | Payroll Line Items | **SIMPLE** | Once attendance validated, payroll calc is formula-based (hours × rate + adjustments); deterministic rules; no business judgment needed | 9/10 |
| **C010** | Supply Chain Cost | **MEDIUM** | Supplier invoice match (3-way: PO, Receipt, Invoice); manual delivery check; quality assessment subjective; some automation possible for price verification | 6/10 |

### Complexity Scoring Explanation

**SIMPLE (9-10/10 Automatable):**
- **C008 (Labor Law):** Boolean constraints (≥48h for male? ≥40h for female?), sum calculation, ≥1 day off rule
- **C009 (Payroll Calc):** Once hours validated, apply rate formula and deductions automatically

**MEDIUM (6-8/10 Automatable):**
- **C002 (Payroll Validation):** Clear matching (Emp ID + Date), threshold-based flagging (>15 min variance), structured exceptions
- **C003 (Discrepancy Resolution):** Auto-approve with medical cert on file, otherwise flag for manual review
- **C005 (Occupancy-to-Staffing):** Formula-based (occupancy × time per room ÷ productivity = staff), constraints defined
- **C007 (Excel Consolidation):** Standardize file format, automated merge with error checking
- **C010 (Supply Chain):** Price verification auto-possible, delivery check manual, quality subjective

**HIGH (6-7/10 Automatable):**
- **C001 (Schedule vs. Attendance):** Large scale (70+ people), variance calculation simple, but exception handling complex (kitchen escalation path, multiple departments)
- **C006 (Restaurant Demand-to-Schedule):** Demand aggregation possible, constraint satisfaction medium-difficulty, Salar integration gap requires pre-validation

**VERY HIGH (3-5/10 Automatable):**
- **C004 (Cost Alerts):** SAP has no alert system; supplier communication unstructured (email); chef decision-making required; impact thresholds vary by context

---

## 4. QUICK WINS LIST - Immediate Automation Opportunities

### Priority 1: HIGH ROI, LOW EFFORT, CLEAR IDENTIFIERS

#### **QW001: Labor Law Compliance Validation** ✓ QUICK WIN
- **Effort Level:** LOW (1-2 weeks implementation)
- **ROI:** MEDIUM (eliminates manual constraint checking, reduces Salar rejections)
- **Why Easy:** Simple boolean rules (≤48h male, ≤40h female, ≥1 day off), standardized format
- **Current State:** Manual Excel calculation, sometimes errors
- **Implementation:**
  1. Create Excel formula validation (SUM hours by person and gender, check against max)
  2. Flag rows where constraints violated
  3. Output pre-validated schedule to Salar (reduces rejection rate)
- **Tools:** Excel formulas, conditional formatting, data validation
- **Success Metric:** 100% of generated schedules pass Salar validation (currently ~85%)

#### **QW002: Attendance Variance Flagging** ✓ QUICK WIN
- **Effort Level:** LOW (2-3 weeks implementation)
- **ROI:** HIGH (reduces 4-day manual review to <4 hours)
- **Why Easy:** Clear matching key (Employee ID + Date), defined threshold (>15 min variance), structured output
- **Current State:** Manual HR comparison of biometric vs. schedule, covers 70+ people
- **Implementation:**
  1. Export Salar schedule (Employee, Date, Scheduled Hours)
  2. Export Biometric attendance (Employee, Date, Punch Times)
  3. Create VLOOKUP merge on Employee + Date
  4. Calculate variance in minutes (expected end time - actual end time)
  5. Flag rows where |variance| > 15 minutes
  6. Categorize: Missing punch, Late arrival, Early departure, Over-time
  7. Auto-approve known exceptions (medical cert on file, pre-approved absence)
  8. Output exception list for manual follow-up
- **Tools:** Excel (VLOOKUP, IF, conditional logic), Python for larger scale
- **Success Metric:** Reduce manual review time from 4 days to <4 hours per month

#### **QW003: Occupancy Data Standardization** ✓ QUICK WIN
- **Effort Level:** LOW-MEDIUM (2 weeks implementation)
- **ROI:** MEDIUM (eliminates Friday-only bottleneck, enables daily updates)
- **Why Easy:** Opera has standardized export format; Excel has defined field structure
- **Current State:** Manual Friday pull from Opera, 7+ day lag before schedule application
- **Implementation:**
  1. Document Opera export format (room#, status, checkout date/time, checkin date/time)
  2. Create Excel template with standardized columns: Date, Occupied, Vacant, Maintenance, Checkout_Today, Checkin_Today
  3. Set up daily Opera export schedule (automated if possible, or simplified manual process)
  4. Create formula-based staffing need calc: (Vacant today × Time per room) ÷ Productivity = Staff Hours Needed
  5. Compare daily actual occupancy to Friday forecast to flag significant variance
- **Tools:** Excel templates with formulas, automated Opera export (if possible)
- **Success Metric:** Daily occupancy data available vs. Friday only; reduced staff over/under-utilization

#### **QW004: Restaurant Demand Template** ✓ QUICK WIN
- **Effort Level:** MEDIUM (3 weeks implementation)
- **ROI:** MEDIUM (reduces 3-4 hour manual planning, improves demand alignment)
- **Why Easy:** Historical sales data already available; meal periods are standardized
- **Current State:** Manual reservation review + historical data consolidation
- **Implementation:**
  1. Create Excel template: Date, Meal (Breakfast/Lunch/Dinner), Expected Covers (from reservations), Historical Avg Covers, Peak Hour, Expected Duration
  2. Set up formula to calculate staff needs: Covers ÷ Productivity per Server = Positions Needed
  3. Connect to historical sales data for average calculation
  4. Flag anomalies (expected covers > 2x average = special event)
  5. Output: "Staff positions needed by meal period"
- **Tools:** Excel formulas, Maitre data export
- **Success Metric:** Demand forecast linked to scheduling input; reduce manual analysis time

#### **QW005: Payroll Line Item Formula Automation** ✓ QUICK WIN
- **Effort Level:** MEDIUM (2-3 weeks implementation)
- **ROI:** HIGH (reduces calculation errors, speeds monthly payroll)
- **Why Easy:** Deterministic formula once hours validated (Hours × Rate + Adjustments = Salary)
- **Current State:** Manual Excel calculation after HR approval
- **Implementation:**
  1. Create payroll template: Employee, Validated Hours, Hourly Rate, Overtime Hours, Deductions, Gross, Net
  2. Set formulas: Regular Pay = Min(Hours, 40) × Rate; Overtime = Max(0, Hours-40) × Rate × 1.5
  3. Auto-apply approved adjustments from discrepancy log
  4. Validation: Cross-check against biometric data one final time
  5. Lock formula to prevent manual changes
- **Tools:** Excel with protected formulas
- **Success Metric:** 100% payroll accuracy, <2 hours to generate monthly file

---

### Priority 2: MEDIUM ROI, MEDIUM EFFORT, MOSTLY STANDARDIZED

#### **QW006: Attendance Exception Auto-Approval**
- **Effort Level:** MEDIUM (3-4 weeks implementation)
- **ROI:** MEDIUM (reduces manual review 20-30%)
- **Why Medium Effort:** Requires logic to check medical cert database, pre-approved absence list
- **Current State:** All exceptions manually reviewed by Maria Laura
- **Implementation:**
  1. Maintain Excel list of pre-approved absences (date ranges, employee ID)
  2. Create flag for employees with valid medical certificates on file
  3. Set rule: If absence on pre-approved date → Auto-approve
  4. Set rule: If employee has medical cert + reasonable illness duration → Flag for HR confirmation (not auto-approve to avoid abuse)
  5. Output: Only truly questionable exceptions to HR (reduce manual review 20-30%)
- **Tools:** Excel lookup, Salar integration for medical cert status
- **Success Metric:** Reduce exception list sent to HR from 100% to 20-30% of discrepancies

#### **QW007: Cost Alert Priority Ranking**
- **Effort Level:** MEDIUM (2-3 weeks implementation)
- **ROI:** MEDIUM-HIGH (reduces noise, chef can focus on high-impact changes)
- **Why Medium Effort:** Requires impact calculation formula + manual threshold tuning
- **Current State:** No alert system; chef sees all supplier emails equally
- **Implementation:**
  1. Create formula: Impact = Price Change % × Monthly Volume Used
  2. Classify by impact: Critical (>200 USD/month), Important (50-200), Minor (<50)
  3. Set rules: Critical → Email chef immediately; Important → Weekly digest; Minor → Ignore
  4. Cross-reference with restaurant-specific recipes (different recipes in different restaurants)
  5. Output: Prioritized alert email to Jefe de Cocina
- **Tools:** Excel formula, SAP export integration, email automation
- **Success Metric:** Chef spends <50% time on alerts, focuses on critical cost increases

#### **QW008: Excel Template Standardization**
- **Effort Level:** MEDIUM (2-3 weeks for all locations)
- **ROI:** MEDIUM (reduces errors, enables easier consolidation)
- **Why Medium Effort:** Requires rollout across multiple teams
- **Current State:** Multiple Excel formats, inconsistent column headers, formula preservation issues
- **Implementation:**
  1. Create standard template: Employee columns (ID, Name, Position), Daily schedule columns (Date headers), Total Hours, Days Off
  2. Embed formulas (locked): Total hours sum, labor law validation, day-off count
  3. Use data validation for status codes (standardized list: 08:00-17:00, Día libre, Enfermedad, etc.)
  4. Version control: Add metadata sheet (created_date, updated_date, version, creator_name)
  5. Distribute to all locations, train on standardized format
- **Tools:** Excel template with protection
- **Success Metric:** 100% of schedules generated from template; zero formula loss on export

---

### Priority 3: MEDIUM-LOW ROI, HIGHER EFFORT, BUT STRATEGIC WINS

#### **QW009: Occupancy Forecasting Extension** (Strategic)
- **Effort Level:** MEDIUM-HIGH (4-6 weeks)
- **ROI:** HIGH (enables proactive scheduling 2 weeks ahead vs. Friday-only)
- **Why Harder:** Requires forecasting logic, seasonal pattern analysis
- **Current State:** Friday pull only, reactive scheduling
- **Implementation:**
  1. Analyze historical occupancy patterns by season, day of week, special events
  2. Create forecast template: Next 2 weeks, projected occupancy by date, confidence level
  3. Calculate staffing need forecast to enable advanced scheduling
  4. Flag special events (conferences, groups) that require schedule adjustments
  5. Compare actual vs. forecast to continuously improve accuracy
- **Tools:** Excel with statistical formulas or Python
- **Success Metric:** Schedule finalized 2 weeks in advance; reduce mid-week changes by 50%

#### **QW010: Salar Pre-Validation Engine** (Strategic)
- **Effort Level:** MEDIUM-HIGH (4-5 weeks)
- **ROI:** HIGH (eliminates schedule rejection iteration, saves 2-3 hours weekly)
- **Why Harder:** Requires deep understanding of Salar business rules
- **Current State:** Generate in Excel, upload to Salar, get rejected, iterate, re-upload
- **Implementation:**
  1. Document all Salar validation rules (labor law, availability constraints, shift patterns, etc.)
  2. Create Excel validation layer that mirrors Salar rules
  3. Test against known rejected schedules to verify logic
  4. Add pre-upload quality check: "This schedule will pass Salar validation with X% confidence"
  5. Flag issues before upload, iterate in Excel (faster than Salar iteration)
- **Tools:** Excel with validation logic, Salar documentation
- **Success Metric:** >95% of generated schedules pass Salar on first upload (vs. current 85%)

---

## 5. IMPLEMENTATION ROADMAP

### Phase 1: Quick Wins (Weeks 1-4) - Focus on C001, C002, C008, C009
**Target:** Reduce manual HR effort 50%, improve schedule rejection rate

| Task | Owner | Duration | Inputs | Outputs | Success Metric |
|------|-------|----------|--------|---------|----------------|
| **QW001:** Labor Law Formula | Nicolas / Maria Laura | 1-2 wks | Excel schedule template | Validation formula (≤48h male, ≤40h female, ≥1 day off) | 100% of schedules pass validation |
| **QW002:** Attendance Variance Flagging | Maria Laura / Amaya | 2-3 wks | Salar export + Biometric export | Excel discrepancy report (flagged exceptions) | 4 days → <4 hours review time |
| **QW004:** Restaurant Demand Template | Nicolas | 2-3 wks | Maitre data + Historical sales | Demand forecast template (covers, staff needed) | Demand linked to scheduling |
| **QW005:** Payroll Calc Formula | Finance / Maria Laura | 2-3 wks | Validated hours + Rate table | Locked payroll formula | <2 hours to generate payroll |

**Expected Outcome:**
- HR review time reduced 60-70%
- Schedule rejection rate improved from 85% to 92%
- Payroll errors reduced 80%

### Phase 2: Medium Wins (Weeks 5-12) - Focus on C005, C006 automation
**Target:** Reduce planning time 40%, enable daily occupancy updates

| Task | Owner | Duration | Inputs | Outputs | Success Metric |
|------|-------|----------|--------|---------|----------------|
| **QW003:** Occupancy Standardization | Housekeeping Mgr | 2 wks | Opera export | Daily occupancy template | Daily data vs. Friday-only |
| **QW006:** Exception Auto-Approval | Maria Laura | 3-4 wks | Medical cert DB + Absence list | Exception list reduced 30% | Reduce manual review 30% |
| **QW007:** Cost Alert Prioritization | Diego / Nicolas | 2-3 wks | SAP prices + Recipe costs + Volumes | Priority-ranked alert email | Chef focuses on critical alerts |
| **QW008:** Template Standardization | All Managers | 2-3 wks | Current Excel templates | Standard template v1.0 | 100% template usage |

**Expected Outcome:**
- Restaurant planning time: 3-4 hrs → 2-2.5 hrs per week
- Housekeeping: Daily occupancy data available
- Cost alerting: Chef action rate improved 40%

### Phase 3: Strategic Wins (Weeks 13+) - Focus on C006 full automation, forecasting
**Target:** Enable AI-driven scheduling, 2-week advance forecasting

| Task | Owner | Duration | Inputs | Outputs | Success Metric |
|------|-------|----------|--------|---------|----------------|
| **QW009:** Occupancy Forecasting | Housekeeping Mgr + Analytics | 4-6 wks | 12-month historical Opera data | 2-week occupancy forecast | Schedule finalized 2 wks ahead |
| **QW010:** Salar Pre-Validation | Nicolas + Salar Admin | 4-5 wks | Salar business rules documentation | Pre-validation engine in Excel | >95% first-time upload success |
| **C006 Full Automation:** AI Schedule Engine | Development Team | 8-12 wks | Demand forecast + Constraints + Staff | AI-optimized schedule | <30 min manual review |

**Expected Outcome:**
- Restaurant planning time: <30 minutes per week
- AI system handles demand-to-schedule optimization
- 1 FTE cost reduction per location achieved
- Salar rejection rate <5%

---

## 6. SUMMARY & RECOMMENDATIONS

### Current State Pain Points (Annual Effort)

| Process | Annual Hours | Key Issue | Severity |
|---------|--------------|-----------|----------|
| Restaurant Schedule Planning | 156-208 hrs | Manual 3-4 hr weekly process | **HIGH** |
| Housekeeping Schedule Planning | 104-156 hrs | Manual Excel + daily Opera checks | **HIGH** |
| Payroll Validation | 384-480 hrs | 4 days/month manual review of 70+ people | **CRITICAL** |
| Cost Monitoring | 104-208 hrs | No SAP alerts, manual chef monitoring | **HIGH** |
| Supplier Coordination | 156-234 hrs | Manual quote consolidation | **MEDIUM** |
| Daily Opera Checks | 130-260 hrs | Occupancy lag, reactive scheduling | **MEDIUM** |
| **TOTAL MANUAL EFFORT** | **1,034-1,540 hrs/year** | Avg. 25-39 FTE-weeks per year | **CRITICAL** |

### Quick Win Implementation Priority

1. **QW002 (Attendance Variance Flagging):** Biggest direct ROI - 4 days → <4 hours per month
2. **QW001 (Labor Law Validation):** Enables all scheduling downstream
3. **QW004 (Demand Template):** Bridges gap between Maitre and scheduling
4. **QW005 (Payroll Automation):** Reduces calculation errors

### Recommended Next Steps

1. **Week 1:** Finalize this conciliation matrix with stakeholders (Nicolas, Maria Laura, Housekeeping Mgr)
2. **Week 2:** Document Salar validation rules in detail (required for pre-validation engine)
3. **Week 3:** Create standard Excel templates with embedded validation formulas
4. **Week 4:** Pilot attendance variance flagging with May 2025 biometric data
5. **Week 5:** Measure baseline (hours spent, error rate, rejection rate)
6. **Week 6-8:** Implement Phase 1 quick wins
7. **Week 9:** Measure Phase 1 impact
8. **Week 10+:** Begin Phase 2 medium wins

---

## APPENDIX: Field Mapping Reference

### C001 - Schedule vs. Attendance

**Salar Schedule Export:**
- Employee ID (primary key)
- Employee Name
- Date (primary key)
- Shift Type
- Scheduled Start Time
- Scheduled End Time
- Scheduled Hours (calculated)

**Biometric Attendance Export:**
- Employee ID (primary key)
- Date (primary key)
- Punch-in Time
- Punch-out Time
- Hours Worked (calculated)
- Department
- Gate/Reader ID

**Matching Key:** Employee ID + Date

---

### C005 - Occupancy to Staffing

**Opera Occupancy Export:**
- Room Number (primary key)
- Room Status (Occupied/Vacant/Maintenance)
- Guest Name
- Checkout Date
- Checkout Time
- Checkin Date
- Checkin Time
- Room Type
- Expected Stay Days

**Salar Staff Export:**
- Employee ID (primary key)
- Employee Name
- Position (Housekeeping Staff, Apartment Staff, Supervisor)
- Hours Available (max 40/week)
- Days Off Needed
- Availability Constraints

**Derived Calculation:**
- Vacant Rooms Count = Total Rooms - Occupied Rooms
- Staff Hours Needed = (Vacant Rooms × Time per room) ÷ 60
- Daily Staff Assignment = Distribute hours across available staff

---

### C004 - Cost Alerts

**SAP Price Master:**
- Product ID (primary key)
- Product Name
- Unit
- Supplier ID
- Current Price (or list from supplier)
- Last Update Date
- Previous Price (for variance calculation)

**Excel Recipe Master:**
- Recipe ID (primary key)
- Recipe Name
- Ingredient ID (foreign key to SAP)
- Ingredient Quantity
- Unit
- Unit Cost (from SAP)
- Total Cost (calculated)
- Monthly Usage Volume

**Supplier Communication:**
- Email Subject (unstructured)
- Email Body (mentions Product, New Price)
- Effective Date
- Supplier Name

**Reconciliation Logic:**
- Match Recipe Ingredient ID to SAP Product ID
- Calculate Impact = (New Price - Old Price) / Old Price × Monthly Volume
- Classify priority based on impact amount
- Send alert to Jefe de Cocina with priority

---

**Document Status:** COMPLETE
**Last Updated:** February 3, 2026
**Analyst:** CONCILIATION_ANALYST Agent
**Ready for:** Automation prioritization, phased implementation planning
