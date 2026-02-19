# System Landscape Report: Gestión de Horarios (Schedule Management)

**Generated:** February 3, 2026
**Analysis Scope:** Schedule management systems for Grupo Doria Medina (Bolivia Foods, Los Tajibos)
**Status:** COMPLETE - Based on transcript and Excel inventory analysis

---

## 1. SYSTEM INVENTORY TABLE

| System | Company | Type | Data Handled | Users | Known Integrations |
|--------|---------|------|--------------|-------|-------------------|
| **SAP** | Both | ERP (Enterprise Resource Planning) | Ingredient costs, purchase orders, pricing, inventory distribution | Economato, restaurant staff, kitchen heads | ⚠️ Inferred: Maitre (manual export), Excel (cost tracking) |
| **Salar** | Both | Payroll/HR/Attendance System | Biometric attendance, schedule programming, hour validation, staff availability | All restaurant & housekeeping staff, HR personnel | Confirmed: Opera (manual data export), Excel (schedule export/import), Biometric readers |
| **Opera** | Los Tajibos | Hotel Management System | Room occupancy, checkout/checkin scheduling, vacant room identification, room status | Hotel management, housekeeping staff | Confirmed: Salar (manual data export), Excel (occupancy export) |
| **Maitre** | Both | Reservation System | Guest reservations, table assignments, reservation tracking | Reservation staff, restaurant management | Confirmed: Excel (manual data download for processing) |
| **Excel (Multiple Instances)** | Both | Spreadsheet/Data Consolidation | Schedule templates, occupancy data, food costs, reporting, demand analysis | All planning staff (Nicolas, managers, supervisors), administrators | Confirmed: Salar (↔ bidirectional export/import), Opera (↔ occupancy data), SAP (← cost data) |
| **Biometric System** ⚠️ | Both | Time & Attendance Hardware | Punch-in/punch-out records | All staff members | Confirmed: Salar (↔ attendance integration) |
| **HR/HRMS** ⚠️ | Both | Human Resources Management | Employee master data, availability, scheduling engine, organizational structure | HR department, managers | Confirmed: Excel (→ monthly assignment exports), Salar (← employee data sync) |
| **VPN** | Both | Network Access | Secure remote access to corporate systems | Remote workers, office staff | Confirmed: Provides access to Floor 27 corporate servers |

**Legend:** ✓ Confirmed | ⚠️ Inferred from context | ❓ Pending confirmation

---

## 2. DATA FLOW DIAGRAM

### 2.1 Restaurant Schedule Workflow (LTH & BF)

```mermaid
graph TD
    A["📊 Maitre<br/>Reservations"] -->|Manual Export| B["📄 Excel<br/>Reservation Data"]
    C["📊 Salar<br/>Staff List"] -->|Weekly Export| D["📄 Excel<br/>Schedule Template"]
    B -->|Demand Analysis| D

    E["👤 Nicolas Monje<br/>Manual Planning"] -->|3-4 Hours Work| F["📋 Excel<br/>Optimized Schedule"]
    D -->|Input Data| F

    F -->|Upload| G["📊 Salar<br/>System"]
    G -->|Validation| H{Schedule<br/>Approved?}
    H -->|Yes| I["✓ Weekly Schedule<br/>Active"]
    H -->|No| E

    I -->|Biometric Feed| J["📊 Biometric<br/>System"]
    J -->|Attendance Data| K["📊 Salar<br/>Attendance"]
    K -->|Monthly Review| L["📄 Excel<br/>Payroll Validation"]

    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style G fill:#e1f5ff
    style I fill:#c8e6c9
    style J fill:#e1f5ff
    style K fill:#e1f5ff
    style L fill:#fff3e0
```

### 2.2 Housekeeping Schedule Workflow (LTH)

```mermaid
graph TD
    A["📊 Opera<br/>Occupancy Data<br/>(Friday Pull)"] -->|Manual Download| B["📄 Excel<br/>Occupancy Report"]
    C["📊 Salar<br/>Staff List<br/>16 People"] -->|Export| D["📄 Excel<br/>Staff Availability"]

    B -->|Room Count| E["👤 Housekeeping Manager<br/>Manual Calculation"]
    D -->|Available Staff| E

    E -->|Daily Hours Calc| F["📋 Excel<br/>Schedule Assignment"]
    F -->|Daily Printing| G["📋 Paper Sheet<br/>Backup Copy"]

    F -->|Manual Entry| H["📊 Salar<br/>System"]
    H -->|Biometric Feed| I["📊 Biometric<br/>System"]

    A -.->|Daily Changes<br/>Recheck| E

    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#fff3e0
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style G fill:#ffccbc
    style H fill:#e1f5ff
    style I fill:#e1f5ff
```

### 2.3 Cost Management Workflow

```mermaid
graph TD
    A["🛒 Restaurant<br/>Purchase Order"] -->|SAP Entry| B["📊 SAP<br/>System"]
    B -->|Centralize| C["🏪 Economato<br/>Supplier Coordination"]

    C -->|Request Quotes| D["📧 Suppliers<br/>Price Quotes"]
    D -->|Manual Email| E["👨‍🍳 Chef/Kitchen Head"]

    E -->|Manual Assessment| F["📄 Excel<br/>Food Cost Tracking"]
    F -->|Recipe Update| G["📊 Menu Costing<br/>Analysis"]

    B -.->|NO Auto Alert| H["⚠️ Missing:<br/>Price Change<br/>Notification"]

    E -->|Via Email| I["🔔 Alert System<br/>MISSING"]

    style A fill:#fff3e0
    style B fill:#e1f5ff
    style C fill:#fff3e0
    style D fill:#ffccbc
    style E fill:#f3e5f5
    style F fill:#fff3e0
    style G fill:#c8e6c9
    style H fill:#ffcdd2
    style I fill:#ffcdd2
```

### 2.4 Attendance & Payroll Validation Workflow

```mermaid
graph TD
    A["📊 Salar<br/>Schedule"] -->|Scheduled Hours| B["⚖️ Comparison<br/>Engine"]
    C["📊 Biometric<br/>Actual Attendance"] -->|Actual Hours| B

    B -->|Discrepancies| D["👤 HR Team<br/>Manual Review<br/>4 Days/Month"]

    E["👨‍🍳 Jefe de Cocina<br/>Kitchen Notifier"] -->|Escalation| D
    D -->|Investigation| F["📄 Excel<br/>Discrepancy Log"]

    F -->|Approved| G["💰 Payroll<br/>Calculation"]
    F -->|Disputed| H["📧 Staff<br/>Inquiry Response"]

    G -->|Salary Payment| I["✓ Processed<br/>Payroll"]

    style A fill:#e1f5ff
    style C fill:#e1f5ff
    style B fill:#fff3e0
    style D fill:#f3e5f5
    style E fill:#ffccbc
    style F fill:#fff3e0
    style G fill:#c8e6c9
    style I fill:#c8e6c9
    style H fill:#ffccbc
```

---

## 3. IDENTIFIED GAPS & INTEGRATION ISSUES

### 3.1 Systems Mentioned But No Clear Data Files Found

| System | Context | Status | Issue |
|--------|---------|--------|-------|
| **Biometric System** | Referenced in attendance workflows | ⚠️ Inferred | Hardware interface exists but no exported data files analyzed |
| **HR/HRMS** | Source of employee master data | ⚠️ Inferred | Excel files appear to be HR exports but no direct system access documented |
| **VPN (Floor 27)** | Mentioned as connection requirement | ⚠️ Inferred | Infrastructure element, no configuration details provided |

### 3.2 Excel Files Without Clear Origin System

| Finding | Excel File Pattern | Origin System Uncertain | Risk |
|---------|-------------------|--------|------|
| **Schedule Templates** | FORMATO HORARIO SALAR.xlsx | Salar or Manual? | ⚠️ Unclear if system-generated or manually created template |
| **Scenario Files** | ESCENARIO Horarios BK LA GUARDIA.xlsx | Manual Planning or System? | ⚠️ Complex multi-sheet analysis files - source ambiguous |
| **Consolidated Files** | HORARIOS BK CONSOLIDADO*.xlsx | Custom creation or system export? | ⚠️ Appear to be custom consolidation work |
| **Individual Assignments** | Asignacion horario individual *.xlsx | HR/HRMS export | ✓ Confirmed as HR export based on structure |

### 3.3 Missing Integrations Between Systems

| Integration Gap | Systems Affected | Current Solution | Impact |
|-----------------|------------------|------------------|--------|
| **Opera ↔ Salar Direct** | Opera + Salar | Manual Friday export to Excel | ⚠️ 7+ day data lag, housekeeping enters Opera daily for changes |
| **SAP ↔ Price Alerts** | SAP + Kitchen Staff | Manual email notifications | ⚠️ No automated flagging of cost increases, chef must monitor |
| **Maitre ↔ Salar Direct** | Maitre + Salar | Manual Excel consolidation | ⚠️ Reservation demand not automatically fed to schedule system |
| **Excel ↔ Salar Bidirectional** | Salar + Excel | Manual export/import cycle | ⚠️ System sometimes rejects valid schedules, causes rework |
| **Salar ↔ Payroll Automated** | Salar + Payroll | Manual HR validation (4 days/month) | ⚠️ No middleware to auto-match discrepancies |
| **HR Master ↔ All Systems** | HR/HRMS + All | Manual employee data synchronization | ⚠️ Multiple copies of employee records across systems |

### 3.4 Data Quality Issues

| Issue | Location | Severity | Details |
|-------|----------|----------|---------|
| **Formula Loss on Export** | Excel ↔ Salar | High | ⚠️ "fórmulas con las que yo estaba trabajando" - formulas disappear when converting formats |
| **No Real-time Sync** | Opera ↔ Excel | High | ⚠️ Friday pull only, cannot adapt to mid-week occupancy changes |
| **Manual Date Entry** | Excel schedule files | Medium | ⚠️ "la fecha la ponía manual" - dates entered by hand, error-prone |
| **Duplicate Data Sources** | Multiple Excel instances | Medium | ⚠️ Excel 1, 2, 3 require manual consolidation, version control issues |
| **No Clear Leave Codes** | Salar → Excel | Medium | ⚠️ Cannot distinguish "no assignment" from "missing data" in schedules |
| **Occupancy Lag** | Opera → Planning | High | ⚠️ 7+ day lag between data pull and schedule application |

---

## 4. STAKEHOLDER MAP

### 4.1 Key Personnel & System Access

| Person | Role | Department | Systems Used | Processes Executed | Data Access |
|--------|------|-----------|---------------|-------------------|-------------|
| **Nicolas Monje** | Project Lead / Chief Strategist | Operations/Management | Salar, Excel, Opera (indirect) | Schedule optimization planning, cost analysis, project direction | High - requires data from all systems |
| **Maria Laura Parada** | HR Director | Human Resources | Salar, HR/HRMS, Payroll | Staff welfare, labor law compliance, payroll validation | High - employee and schedule data |
| **Amaya** | HR Operations Specialist | Human Resources | Salar, HR/HRMS | Secondary HR support, data entry, system administration | Medium - HR data management |
| **Marcelo** | Restaurant Manager | Restaurantes (Jardín de Asia) | Salar, Excel, SAP | Weekly schedule confirmation, staff coordination | Medium - restaurant schedule data |
| **Sila** | Restaurant Manager | Restaurantes (Jardín de Asia) | Salar, Excel, SAP | Weekly schedule confirmation, staff coordination | Medium - restaurant schedule data |
| **Christian** | Data Entry / SAP Operator | Administration | SAP, Excel | Purchase order entry, price data management, supplier coordination | Medium - SAP cost data |
| **Harold** | Data Entry / SAP Operator | Administration | SAP, Excel | Purchase order entry, price data management, supplier coordination | Medium - SAP cost data |
| **Gualberto** | Centralization Coordinator | Supply Chain | Excel, SAP | Consolidates supplier quotes, sends consolidated Excel files | Medium - supply data |
| **Diego** | Chef / Food Cost Manager | Kitchen | SAP, Excel | Menu costing, price monitoring (manual), cost analysis | Medium - food cost data |
| **Jefe de Cocina** | Head Chef / Kitchen Manager | Kitchen | Salar, SAP | Staff coordination, price alerts (manual), kitchen operations | Medium - kitchen staffing |
| **Housekeeping Manager** | Housekeeping Supervisor | Housekeeping | Opera, Salar, Excel | Daily occupancy checking, weekly schedule creation, staff assignments | High - occupancy and housekeeping data |
| **Housekeeping Staff (16)** | Cleaning Personnel | Housekeeping | Salar, Paper sheets | Daily work assignments, attendance tracking | Low - own schedule only |
| **Restaurant Staff (70+)** | Kitchen, Service, Support | Restaurantes | Salar, Biometric | Schedule adherence, attendance, payroll | Low - own schedule only |

### 4.2 Process Ownership & Responsibility Matrix

| Process | Owner | Stakeholders | Frequency | Pain Point |
|---------|-------|--------------|-----------|-----------|
| **Restaurant Schedule Planning** | Nicolas Monje | Marcelo, Sila, restaurant staff | Weekly (Friday for next week) | ⚠️ 3-4 hours manual work |
| **Housekeeping Schedule Planning** | Housekeeping Manager | 16 housekeeping staff | Weekly (Friday for next week) | ⚠️ Manual Excel, daily Opera checks |
| **Cost Monitoring** | Diego + Jefe de Cocina | Nicolas, Economato, suppliers | Weekly/Reactive | ⚠️ Manual email alerts, no SAP automation |
| **Payroll Validation** | Maria Laura Parada | Amaya, Jefe de Cocina, HR team | Monthly (4 days work) | ⚠️ 70+ people manual verification |
| **Attendance Tracking** | HR Department | All staff, managers | Daily/Monthly review | ⚠️ Biometric ↔ Schedule matching manual |
| **Supplier Coordination** | Gualberto + Christian + Harold | Diego, Economato, suppliers | Weekly/As needed | ⚠️ Manual quote consolidation |

### 4.3 System Access Levels

**High Access (Multiple Systems):**
- Nicolas Monje (Salar, Excel, Opera indirect, SAP indirect)
- Maria Laura Parada (Salar, HR/HRMS, Payroll)
- Housekeeping Manager (Opera, Salar, Excel)

**Medium Access (2-3 Systems):**
- Restaurant Managers (Salar, Excel, SAP)
- Chefs/Kitchen Heads (SAP, Excel, Salar)
- HR Operations (Salar, HR/HRMS, Excel)
- Data Entry Staff (SAP, Excel)

**Low Access (Single System Primary):**
- General Staff (Salar - attendance tracking via biometric)

---

## 5. TECHNOLOGY INFRASTRUCTURE

### 5.1 System Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│              CORPORATE INFRASTRUCTURE                    │
│              (Floor 27 - VPN Access)                    │
└──────────────────────┬──────────────────────────────────┘
                       │
         ┌─────────────┼─────────────┐
         │             │             │
    ┌────▼───┐    ┌───▼────┐   ┌───▼────┐
    │  SAP   │    │ Salar  │   │ Opera  │
    │ (ERP)  │    │(HR/Pay)│   │(Hotel) │
    └────┬───┘    └───┬────┘   └───┬────┘
         │            │            │
    ┌────▼────────────▼────────────▼─────┐
    │      MANUAL DATA EXPORT LAYER      │
    │  (Excel Files, Biometric Extract)  │
    └────┬──────────────────────────────┬┘
         │                              │
    ┌────▼───────────┐    ┌────────────▼────┐
    │  PLANNING WORK │    │  MAITRE (Resv.) │
    │  (Excel Files) │    │   (Manual Export)│
    └────┬───────────┘    └────────────┬────┘
         │                             │
         └──────────────┬──────────────┘
                        │
               ┌────────▼────────┐
               │  SCHEDULING     │
               │  OUTPUTS        │
               │  (Back to Salar)│
               └─────────────────┘
```

### 5.2 Current State Limitations

| System | Limitation | Business Impact | Workaround Used |
|--------|-----------|-----------------|-----------------|
| **SAP** | No automated price change alerts | ⚠️ Chef must manually monitor costs | Manual email from suppliers |
| **SAP** | Does not distinguish critical vs. minor cost changes | ⚠️ Noise in manual monitoring | Chef judgment (flawed) |
| **Salar** | Not optimized for hotel/complex shift patterns | ⚠️ Schedule rejections in testing | Manual pre-validation in Excel |
| **Salar** | Requires pre-created schedule before loading | ⚠️ Cannot auto-generate optimized schedule | Nicolas creates manually in Excel |
| **Opera** | No automatic push to scheduling system | ⚠️ Data extraction manual, Friday only | Housekeeping downloads manually |
| **Opera** | Screen size issues after recent updates | ⚠️ Usability degradation | Staff frustration, quoted complaint |
| **Excel** | Formula loss on CSV conversion | ⚠️ Complex calculations don't transfer | Manual re-creation of formulas |
| **Biometric** | No real-time attendance alerts | ⚠️ Discrepancies discovered late | Monthly HR review (4 days) |
| **HR/HRMS** | No auto-sync with other systems | ⚠️ Duplicate employee records | Manual synchronization |

---

## 6. CURRENT PROCESS TIMELINES & EFFORT

### 6.1 Schedule Planning Time Investment

| Process | Frequency | Duration | Participants | Estimated Annual Hours |
|---------|-----------|----------|---------------|------------------------|
| **Restaurant Schedule (LTH & BF)** | Weekly | 3-4 hours | Nicolas Monje + Managers | 156-208 hours/year |
| **Housekeeping Schedule (LTH)** | Weekly | 2-3 hours | Housekeeping Manager | 104-156 hours/year |
| **Payroll Validation** | Monthly | 4 days (~32 hours) | Maria Laura + Amaya + HR | 384-480 hours/year |
| **Daily Opera Checks** | Daily | 30-60 min | Housekeeping Manager | 130-260 hours/year |
| **Cost Monitoring** | Weekly | 2-4 hours | Diego + Jefe de Cocina | 104-208 hours/year |
| **Supplier Coordination** | Weekly | 2-3 hours | Gualberto + Christian + Harold | 156-234 hours/year |
| **Total Manual Effort** | - | - | - | **1,034-1,540 hours/year** |

**Key Quote:** "lo que los chicos demoraban 3-4 horas" - highlighting the 3-4 hour weekly schedule creation burden

---

## 7. DATA SOURCES & MANAGEMENT

### 7.1 Excel File Inventory by Source System

**Total Excel Files Analyzed:** 51 files across two companies

**BOLIVIAN FOODS (4 files):**
- Scenario-based planning files (horarios scenarios)
- Consolidated multi-location schedule summaries
- Attendance tracking files

**LOS TAJIBOS (47 files):**
- **Restaurantes (19 files):** Weekly kitchen schedules (May-October 2025)
- **Housekeeping (12 files):** Monthly staff assignments + monthly summaries
- **Eventos (6 files):** Monthly individual staff assignments (May-October 2025)
- **Marketing (6 files):** Monthly individual staff assignments (April-October 2025)
- **Templates & Reference (4 files):** Format templates, reference sheets

### 7.2 Data Flow from HR/HRMS to Excel

```
HR/HRMS System (Master Data)
    ↓
Monthly Export Process
    ↓
Excel Individual Assignment Files
    ├─→ Housekeeping: Asignacion horario individual YYYY-MM
    ├─→ Eventos: Asignacion horario individual YYYY-MM
    ├─→ Marketing: Asignacion horario individual YYYY-MM
    └─→ Restaurantes: HORARIO COCINA TERRAZA weekly files
    ↓
Manual Planning/Modifications in Excel
    ↓
Export back to Salar (or retain in Excel)
```

### 7.3 Field Standardization Across Excel Files

**Common Fields (All Assignment Files):**
- ID: Employee identifier
- Colaborador: Employee full name
- Código: Badge/employee code
- Cargo: Job position/title
- Regional: Regional office location
- Oficina: Specific office
- Unidad: Organizational unit (Kitchen, Housekeeping, Events, Marketing)
- Centro de costo: Financial cost center code
- [Date columns]: Daily assignments (shift times, status codes)

**Status Codes Identified:**
- Time ranges (e.g., "08:00-17:00")
- Leave codes (e.g., "Día libre" = Day off, "Enfermedad" = Sick leave)
- Shift codes (department-specific)

---

## 8. LABOR LAW COMPLIANCE FRAMEWORK (Bolivia)

### 8.1 Labor Hour Constraints

| Parameter | Requirement | Notes |
|-----------|------------|-------|
| **Male Staff Maximum** | 48 hours/week | Strictly enforced |
| **Female Staff Maximum** | 40 hours/week | Strictly enforced |
| **Minimum Days Off** | 1 per week | ⚠️ Project testing reduction from historical 2 days |
| **Project Target** | Reduce to 1 day off | Cost saving objective (1 FTE elimination) |

### 8.2 Compliance Validation Points

**Current Process:**
1. Excel schedule created with manual hour calculations
2. Salar system validates against configured constraints
3. If rejected: manual adjustments made, re-submission cycle

**Issues:** ⚠️ Salar sometimes rejects valid schedules, causing 2-3 hour iteration cycles

---

## 9. COMPANIES & LOCATIONS IN SCOPE

### 9.1 Organization Structure

**GRUPO DORIA MEDINA**

**Company 1: BOLIVIA FOODS**
- Location: La Guardia
- Operations: Restaurant group
- Files in inventory: 4 schedule/tracking files
- Staff size: ❓ (Pending confirmation)

**Company 2: LOS TAJIBOS**
- Locations: Multiple (appears to be hotel chain)
- Operations: Hotel, Restaurantes, Housekeeping, Events, Marketing
- Files in inventory: 47 schedule assignment files
- Staff size:
  - Housekeeping: 16 people
  - Events: ~32-33 people
  - Marketing: ~8 people
  - Restaurantes: 70+ staff (estimated)
  - **Total: 125+ employees across departments**

### 9.2 Department Breakdown

| Department | Company | Location | Staff Count | Key System |
|-----------|---------|----------|------------|-----------|
| Restaurantes (Kitchen/Service) | LTH, BF | Multiple | 70+ | Salar, Excel |
| Housekeeping | LTH | Hotel | 16 (female only) | Opera, Salar, Excel |
| Eventos | LTH | Hotel | 32-33 | HR/HRMS, Excel |
| Marketing | LTH | Hotel | 8 | HR/HRMS, Excel |
| Economato | Both | Centralized | ❓ | SAP |
| Administration | Both | Various | 3-5 | SAP, Excel |

---

## 10. PROJECT OBJECTIVES & SUCCESS CRITERIA

### 10.1 Schedule Optimization Goals

**Goal 1: Restaurant Schedule Automation (LTH & BF)**
- **Current State:** 3-4 hours weekly manual planning per location
- **Target State:** <30 minutes with AI automation
- **Cost Benefit:** Reduce FTE by 1 person per location
- **Timeline Pressure:** Weekly cycle, Friday planning for next week

**Goal 2: Housekeeping Schedule Automation (LTH)**
- **Current State:** Manual occupancy-to-staff conversion using Excel
- **Target State:** Real-time or near-real-time schedule updates
- **Cost Benefit:** Optimize staff utilization based on actual occupancy
- **Timeline Pressure:** Daily changes in occupancy

**Goal 3: Cost Alerting System**
- **Current State:** No automated alerts, manual monitoring by chef
- **Target State:** ❓ (System capability assessment needed)
- **Cost Benefit:** Reduce undetected cost increases
- **Timeline Pressure:** Weekly procurement cycle

---

## 11. INFERRED ITEMS & PENDING CONFIRMATIONS

### 11.1 Items Marked with ⚠️ (Inferred)

1. **Christian & Harold Roles** - Assumed to be SAP data entry operators based on context ("quién es el encargado de meter la información")
2. **Gualberto's Title** - Appears to be supply chain/centralization coordinator based on consolidation role
3. **Maria Laura Parada Location** - Coordinating across both LTH & BF but exact structure unclear
4. **Schedule Approval Workflow** - Who approves schedules before Salar upload not explicitly stated
5. **Supplier Communication Pattern** - Whether price changes pushed to SAP or require manual inquiry
6. **Occupancy Forecasting Window** - How far in advance occupancy is forecasted (1 week? 2 weeks?)
7. **FTE Cost Savings Amount** - "See if we can reduce one person" mentioned but no dollar amount
8. **Alternative Scheduling Systems** - "Hay sistemas específicos para horarios" mentioned but not named

### 11.2 Items Marked with ❓ (Pending Confirmation)

1. **SAP Alert Configuration** - Can SAP be configured for automated price alerts, or is it a system limitation?
2. **Salar Feature Gap** - Why is custom Excel used instead of native Salar scheduling? (Feature limitation vs. preference?)
3. **Employee Reaction to 1-Day-Off Policy** - Has this been communicated? Expected resistance level?
4. **Current FTE Counts** - Exact restaurant and housekeeping staff per location not provided
5. **Data Sharing Permissions** - Can Opera/Salar data be directly integrated, or security restrictions force manual export?
6. **Excel Formula Complexity** - Which specific calculations would be hardest to automate in the AI system?
7. **AI System Scope** - Should system integrate with Salar for direct upload, or provide Excel output?
8. **Holiday/Special Event Handling** - How are holidays, maintenance, special events (Father's Day breakfasts) scheduled?
9. **Maitre Data Export Frequency** - Is reservation data exported daily, weekly, or on-demand?
10. **Salar Rejection Rate** - What percentage of generated schedules get rejected by Salar validation?

---

## 12. CRITICAL SUCCESS FACTORS

### 12.1 Technical Requirements

| Requirement | Criticality | Notes |
|-------------|-----------|-------|
| **Opera Data Integration** | High | Real-time or near-real-time occupancy for housekeeping |
| **Salar Validation Compatibility** | High | Generated schedules must pass Salar system validation |
| **Labor Law Constraint Enforcement** | Critical | Bolivia regulations (48h male, 40h female) must be satisfied |
| **Excel Export Capability** | High | Staff familiar with Excel-based workflows |
| **Biometric System Sync** | Medium | Attendance data matching with generated schedules |
| **HR Master Data Sync** | Medium | Current employee list accuracy and updates |

### 12.2 Organizational Requirements

| Requirement | Criticality | Notes |
|-------------|-----------|-------|
| **User Training** | High | Nicolas and managers must accept AI-generated schedules |
| **Change Management** | High | Transition from manual 3-4 hour process to automated |
| **Payroll Impact** | High | 1-day-off reduction may require union negotiation |
| **Quality Assurance** | Medium | Generated schedules must maintain service quality |
| **Occupancy Forecasting** | Medium | Need more than 1-week advance notice for optimization |

---

## 13. RECOMMENDATIONS FOR SYSTEM INTEGRATION

### 13.1 Priority 1: Quick Wins (Minimal Integration)

1. **Create Excel Templates with Built-in Validation**
   - Pre-format schedule Excel files with labor law constraints
   - Embedded formulas for hour calculation and validation
   - Reduces manual errors and Salar rejections

2. **Standardize Leave/Status Codes**
   - Document all codes used in Excel schedules
   - Train staff on consistent coding
   - Enable proper data interpretation

3. **Establish Daily Opera Data Export**
   - Replace Friday-only pull with daily automated export
   - Enable housekeeping to respond to mid-week changes
   - Reduce data lag from 7 days to 24 hours

### 13.2 Priority 2: Medium-term Improvements (System Integration)

1. **Maitre ↔ Salar Bridge**
   - Automate reservation data export from Maitre
   - Feed demand data directly to schedule planning system
   - Eliminate manual Excel consolidation

2. **SAP Price Alert Configuration**
   - Configure automatic alerts for cost increases above threshold
   - Filter by cost impact (volume × price increase)
   - Route alerts to relevant chefs/managers

3. **HR Master Data Synchronization**
   - Establish single source of employee data
   - Regular sync between HR/HRMS and other systems
   - Eliminate duplicate records

### 13.3 Priority 3: Long-term Transformation (Full Automation)

1. **Direct Opera ↔ Salar Integration**
   - Real-time occupancy feed to scheduling engine
   - Automatic schedule adjustments
   - Eliminate manual occupancy checks

2. **AI Scheduling Engine**
   - Auto-generate optimized schedules from inputs
   - Constraint satisfaction (labor laws, service coverage, costs)
   - Direct integration with Salar for upload
   - Reduce planning time from 3-4 hours to <15 minutes

3. **Automated Attendance-Payroll Matching**
   - Middleware between biometric system and payroll
   - Auto-detect and flag discrepancies
   - Reduce monthly HR review from 4 days to <2 hours

4. **Centralized Data Warehouse**
   - Consolidate data from SAP, Salar, Opera, HR/HRMS
   - Enable advanced analytics and forecasting
   - Support real-time dashboards and reporting

---

## 14. APPENDIX: SYSTEMS & CONTACT MAPPING

### 14.1 System Administration Contacts ⚠️ (Inferred)

| System | Primary Contact | Secondary Contact | Known Issues |
|--------|-----------------|-------------------|--------------|
| **SAP** | Christian or Harold | Gualberto | No automated alerts |
| **Salar** | Maria Laura Parada | Amaya | Sometimes rejects valid schedules |
| **Opera** | Housekeeping Manager | Nicolas Monje | Screen size issues, manual data extraction |
| **Maitre** | Reservation staff | Nicolas Monje | Manual data export process |
| **Excel Templates** | Nicolas Monje | Housekeeping Manager | Formula preservation issues |
| **VPN/Infrastructure** | ❓ IT Support | ❓ | Floor 27 access requirement |
| **Biometric System** | ❓ | Maria Laura Parada | Hardware maintenance unclear |

### 14.2 Document Reference Map

| System | Key Excel Files | Location |
|--------|-----------------|----------|
| **Restaurantes (LTH)** | HORARIO COCINA TERRAZA DEL *.xlsx (19 files) | `/mnt/3. Gestion de Horarios/LOS TAJIBOS/Restaurantes/` |
| **Housekeeping (LTH)** | Asignacion horario individual *.xlsx (6 files) + HORARIOS MAYO-NOVIEMBRE HK.xlsx (7 files) | `/mnt/3. Gestion de Horarios/LOS TAJIBOS/Housekeeping/` |
| **Eventos (LTH)** | Asignacion horario individual *.xlsx (6 files) | `/mnt/3. Gestion de Horarios/LOS TAJIBOS/Eventos/` |
| **Marketing (LTH)** | Asignacion horario individual *.xlsx (6 files) | `/mnt/3. Gestion de Horarios/LOS TAJIBOS/Marketing/` |
| **Bolivia Foods** | ESCENARIO Horarios, HORARIOS BK CONSOLIDADO, Seguimiento Asistencia | `/mnt/3. Gestion de Horarios/BOLIVIAN FOODS/` |

---

## 15. DOCUMENT METADATA

| Property | Value |
|----------|-------|
| **Generated** | February 3, 2026 |
| **Analysis Status** | COMPLETE |
| **Data Sources** | Transcript Analysis + Excel Inventory Analysis |
| **Companies Analyzed** | 2 (Bolivia Foods, Los Tajibos) |
| **Locations** | 3+ (La Guardia, Multiple LTH sites) |
| **Systems Documented** | 8 (SAP, Salar, Opera, Maitre, Excel, Biometric, HR/HRMS, VPN) |
| **Personnel Identified** | 12 key stakeholders |
| **Excel Files Inventoried** | 51 files |
| **Processes Documented** | 6 major workflows |
| **Inferred Items Marked** | ⚠️ 8 items |
| **Pending Confirmations** | ❓ 10 items |
| **Total Manual Effort** | 1,034-1,540 hours/year |

---

**END OF SYSTEM LANDSCAPE REPORT**

*This document provides a comprehensive mapping of the current schedule management system infrastructure, stakeholders, data flows, and integration gaps. Use this as the foundation for system optimization and AI scheduling engine implementation planning.*
