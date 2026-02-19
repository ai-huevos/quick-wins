# Transcript Analysis Report: Schedule Management System Projects
## Análisis de Transcripciones: Gestión de Horarios

**Date:** 2026-02-03
**Analysis Scope:** Three VTT transcripts from AI Schedule Management (Gestión de Horarios) projects
**Language:** Spanish with some English segments

---

## EXECUTIVE SUMMARY

Three separate schedule management system projects were analyzed:
1. **Restaurantes (LTH)** - Los Tajibos Hotel restaurants
2. **Restaurantes (BF)** - Bolivia Foods restaurants
3. **Habitaciones (LTH)** - Los Tajibos Hotel housekeeping

All projects involve implementing AI-driven scheduling systems to optimize personnel allocation, reduce labor costs, and improve operational efficiency while maintaining compliance with labor regulations.

---

## 1. PEOPLE & ORGANIZATIONAL STRUCTURE

### Key Personnel Identified

#### Core Project Team
- **Nicolas Monje** - Project Lead/Chief Strategist
  - Role: Driving the AI project, explaining requirements and business logic
  - Department: Operations/Management
  - Responsibility: Overall project direction, system design requirements

- **Maria Laura Parada** - HR Director
  - Role: Human Resources representative from the group
  - Department: Human Resources
  - Responsibility: Staff welfare, labor law compliance ⚠️ (inferred)

- **Amaya** - HR/HR Operations
  - Role: Secondary HR team member
  - Department: Human Resources
  - Status: Technical difficulties during call (audio/connection issues)

#### Restaurant Operations
- **Marcelo** - Restaurant Manager (Jardín de Asia)
- **Sila** - Restaurant Manager (Jardín de Asia)
- **Samuel** - Historical role in menu management
- **Dani** - ❓ (appears to be operations/technical contributor)

#### Administrative Support
- **Christian** - Data entry personnel/SAP operator
- **Harold** - Data entry personnel/SAP operator
- **Gualberto** - Centralization coordinator (sends consolidated Excel files)

#### Kitchen Operations
- **Diego** - Chef/Food Cost Manager
- **Jefe de Cocina** (Head Chef) - Receives price alert alerts

### Organizational Hierarchy
```
Management (Nicolas Monje)
├── HR Director (Maria Laura Parada)
│   └── HR Operations (Amaya)
├── Restaurant Managers (Marcelo, Sila, etc.)
│   └── Kitchen Staff (Jefe de Cocina, Diego)
└── Administrative (Christian, Harold, Gualberto)
```

---

## 2. SYSTEMS & TECHNOLOGY INFRASTRUCTURE

### Core Systems Identified

#### 1. **SAP (Enterprise Resource Planning)**
- **Purpose:** Central cost management and ingredient tracking
- **Users:** Economato, restaurants, kitchen heads
- **Key Functions:**
  - Product price management
  - Purchase order coordination
  - Cost alert generation
  - Inventory distribution
- **Limitations:**
  - ⚠️ Does not send automatic price increase alerts to restaurant managers
  - ⚠️ Requires manual monitoring and update process
  - ⚠️ Doesn't distinguish between critical (high-volume) vs. minor (low-volume) cost changes

#### 2. **Salar (Payroll/Attendance System)**
- **Purpose:** Attendance tracking, schedule management, payroll processing
- **Users:** All restaurant staff, housekeeping personnel
- **Key Functions:**
  - Biometric attendance recording
  - Schedule programming and tracking
  - Hour validation
  - Individual schedule assignment
- **Limitations:**
  - ⚠️ Specific to fixed-schedule environments
  - ⚠️ Not optimized for hotels or complex shift patterns
  - ⚠️ Requires manual schedule creation before loading

#### 3. **Opera (Hotel Management System)**
- **Purpose:** Room occupancy tracking and housekeeping planning
- **Users:** Hotel management, housekeeping staff
- **Key Functions:**
  - Occupancy forecasting
  - Checkout/checkin scheduling
  - Vacant room identification
  - Room status tracking (occupied vs. vacant)
- **Limitations:**
  - ⚠️ Data is consulted manually (once per week, typically Friday)
  - ⚠️ Changes requiring re-entry into planning system
  - ⚠️ Screen size issues noted after recent updates

#### 4. **Maitre (Reservation System)**
- **Purpose:** Restaurant reservations and guest management
- **Users:** Reservation staff, restaurant management
- **Key Functions:**
  - Guest reservation tracking
  - Table assignments
- **Integration:** Data downloaded to Excel for manual processing

#### 5. **Excel-Based Systems** ⚠️ (Multiple instances)
- **Excel 1:** Salar export with standard schedule template (2 days off)
- **Excel 2:** Occupation/occupancy data from Opera or historical records
- **Excel 3:** Custom assignment sheet (created by housekeeping staff)
- **Food Cost Excel:** Recipe/ingredient cost tracking with formulas
- **Reporting Excel:** User typology and demand analysis
- **Purpose:** Manual data consolidation, calculations, transformations
- **Workflow:** Multiple pass-throughs between systems
- **Limitations:**
  - ⚠️ Formula preservation issues when exporting to CSV
  - ⚠️ Date entry is often manual
  - ⚠️ Error-prone with complex calculations
  - ⚠️ No real-time updates

#### 6. **Network Access**
- **VPN:** Direct connection to corporate servers (Floor 27)
- **Remote Access:** Some staff work via external networks requiring VPN

---

## 3. PROCESSES & WORKFLOWS

### PROCESS 1: COST MANAGEMENT & PRICE ALERTS

**Process Name:** Gestión de Costos (Cost Management)
**Frequency:** Weekly/As needed
**Owner:** Nicolas Monje, Kitchen Heads
**Participants:** Economato, SAP operator, Kitchen staff

**Steps:**
1. Restaurant places purchase order via SAP
2. Economato centralizes all restaurant orders
3. Economato requests quotations from suppliers via SAP
4. Supplier responds with pricing
5. ❓ Approval process (unclear if automatic or manual)
6. Supplier sends invoice
7. Economato distributes goods and pricing to restaurants
8. ⚠️ **PROBLEM:** No automated alert to chef on price increases
9. Manual email communication from supplier to notify of price changes
10. Chef manually assesses if cost change requires menu modification

**Time Estimate:**
- Weekly/bi-weekly procurement cycle
- Manual monitoring creates 4+ days per month of review time (estimated from context)

**Complaints & Pain Points:**
- Quote: "parte del problema de costos es que tú no puedes tener el coste porque con un mato no ha subido" (part of the cost problem is you can't have the actual cost if one ingredient hasn't gone up)
- Quote: "¿cuál es el problema de que sube 200%? O sea, si sube 10% de algo que gasto 30 kg diarios" (what's the problem if it goes up 200% if it's only something I use a little of?)
- ⚠️ No mechanism to filter alerts by impact (cost importance vs. volume used)
- ⚠️ Missing real-time cost updates in SAP

**Data References:**
- SAP price updates
- Recipe costs
- Food cost percentages by restaurant
- Supplier price communications

---

### PROCESS 2: RESTAURANT SCHEDULE PLANNING (RESTAURANTS LTH & BF)

**Process Name:** Gestión de Horarios Restaurantes
**Frequency:** Weekly (planning happens Friday for next week)
**Owner:** Nicolas Monje
**Duration:** 3-4 hours per weekly cycle
**Current Timeline:**
- Enter Opera/Salar system
- Download schedule template (Excel from Salar)
- Manual modifications
- Entry back to Salar
- Testing and adjustments

**Key Business Rules:**
- Male staff: 48 hours/week maximum
- Female staff: 40 hours/week maximum
- Originally: 2 days off per week
- **Proposed:** Reduce to 1 day off per week (to potentially reduce staffing by 1 person)
- Goal: Optimize staffing around peak hours (apertura/opening, medio/mid-service, cierre/closing)

**Current Process Steps:**

1. **Preparation Phase**
   - Review historical sales data for the week
   - Identify high-traffic vs. low-traffic days
   - Determine staff requirements by meal period

2. **System Data Gathering**
   - Enter Salar system
   - Download current staff list with demographic data
   - Download historical schedule (Excel format)
   - Review occupancy from previous week

3. **Manual Planning** (in Excel)
   - Create schedule matching business rules
   - Allocate men at 48 hrs, women at 40 hrs
   - Assign single day off per person
   - Ensure coverage for apertura/medio/cierre shifts

4. **Validation**
   - Sum total hours per employee
   - Check compliance with labor regulations
   - Verify service coverage

5. **System Entry**
   - Upload schedule back to Salar
   - System validates against employee availability (⚠️ sometimes rejects valid schedules)

6. **Troubleshooting & Iterations**
   - Manual adjustments needed when Salar rejects schedules
   - Back-and-forth between Excel and Salar
   - Additional 2-3 hour iterations common

**Current Pain Points:**

- ⚠️ **3-4 hours of manual work per week**: Quote: "lo que los chicos demoraban 3-4 horas"
- ⚠️ **Inconsistent rule application**: Different restaurant locations have different management styles
- ⚠️ **Data fragmentation**: Information spread across Maitre, Salar, Excel, manual notes
- ⚠️ **Manual date entry**: Dates often entered by hand, prone to error
- ⚠️ **System rejections**: Salar sometimes rejects valid schedules requiring rework
- ⚠️ **No real-time adjustments**: If reservation/demand changes mid-week, schedule cannot adapt

**Proposed AI Solution Goal:**
- Automate schedule generation
- Reduce planning time from 3-4 hours to minimal
- Optimize for cost reduction (target: eliminate 1 FTE)
- Maintain service quality

---

### PROCESS 3: HOTEL HOUSEKEEPING SCHEDULE PLANNING (HABITACIONES LTH)

**Process Name:** Gestión de Horarios Habitaciones
**Frequency:** Weekly (planning typically Friday)
**Owner:** Housekeeping Manager
**Participants:** 16 total housekeeping staff, Opera data, Salar system
**Current Method:** Manual, Excel-based calculations

**Business Parameters:**
- Total available housekeeping staff: 16 people
- Department separation: 2 staff for apartment cleaning (separate inventory)
- Main housekeeping: 14 people for rooms
- Work hours: Max 40 hours per week (labor law requirement)
- Note: Only women staff in housekeeping (men tried but didn't sustain)
- Break schedule: 2 per-shift rotation
- Required output: 14 cleanings/week per person (target)

**Current Process Steps:**

1. **Occupancy Forecasting** (Weekly, Friday)
   - Enter Opera system
   - Download occupancy report showing:
     - Occupied rooms
     - Checkout schedule for next week
     - New arrivals/checkins expected
   - Manually calculate vacant rooms needing cleaning
   - Account for checkout cleanings vs. arrival cleanings

2. **Capacity Planning**
   - Count available housekeeping staff (14 main + 2 department)
   - Calculate rooms to be cleaned
   - Divide workload across available staff and days
   - **Constraint:** Cannot exceed 40 hours/week per employee

3. **Schedule Creation** (In Excel)
   - Pull staff list from Salar with names and availability
   - Create Excel sheet with:
     - Staff names
     - Room cleaning assignment
     - Daily hours
     - Days off (1 per week desired, recently 2)
   - Verify total hours per employee
   - Ensure department staff separated from room staff

4. **Data Validation**
   - Cross-reference rooms to clean vs. staff availability
   - Validate against occupancy changes
   - Adjust if last-minute group bookings occur

5. **Manual Tracking**
   - Monitor daily changes via physical schedule sheets
   - Track last-minute substitutions
   - Respond to unexpected checkout/checkin changes

**Current Pain Points:**

- ⚠️ **Manual Excel manipulation**: Everything in spreadsheets with manual calculations
- ⚠️ **Daily system checks**: Must enter Opera daily to catch same-day changes
- ⚠️ **Limited real-time responsiveness**: Changes discovered too late for adjustments
- ⚠️ **Paper-based backup**: Uses physical schedule sheets as backup (very manual)
- ⚠️ **Occupancy forecasting delay**: Data only checked once per week on Friday
- ⚠️ **No mobile access**: Field staff cannot see real-time assignments easily
- Quote: "Mira no voy a venir pasó esto tengo un problema o en caso puedo llegar más tarde" (I'm not going to come, this happened, I have a problem, or in case I can arrive later)
- Quote: "Tiene que ver manual en una hoja en una hoja en física" (It has to be done manually on a sheet, on a physical sheet)
- ⚠️ **Staff notification delays**: No automated notification system for schedule changes

**Proposed AI Solution Goal:**
- Automate occupancy-to-schedule conversion
- Reduce manual Excel work
- Provide real-time or near-real-time schedule updates
- Enable quick response to occupancy changes

---

### PROCESS 4: ATTENDANCE & PAYROLL VALIDATION

**Process Name:** Validación de Asistencia y Nómina
**Frequency:** Monthly (before salary payment)
**Owner:** HR/Finance team
**Participants:** Jefe de Cocina, HR department, All staff
**Duration:** 4+ days per month of manual review (estimated)

**Current Steps:**

1. **Biometric Data Collection**
   - Attendance recorded via biometric system throughout the month
   - Salar system captures punch-in/punch-out times

2. **Schedule Comparison**
   - HR reviews scheduled hours vs. actual biometric attendance
   - Identifies discrepancies:
     - Missing punch-ins (no mark)
     - Late arrivals
     - Early departures
     - Unauthorized absences

3. **Exception Handling**
   - For kitchen staff: must notify Jefe de Cocina who then notifies HR
   - For other departments: HR makes direct contact
   - Staff must explain discrepancies or accept financial penalties
   - Special cases: Meetings, room changes, different restaurants require different discipline rules

4. **Payroll Adjustment**
   - Automatic discounts applied for:
     - Unexplained absences
     - Tardiness beyond threshold (varies by position)
     - Unauthorized shift changes
   - Hours adjusting for validated absences (medical, company business)

5. **Dispute Resolution**
   - Staff inquiries: "Why wasn't I paid for this?"
   - Investigation required to determine if schedule change or attendance issue

**Current Pain Points:**

- ⚠️ **4 days per month** of manual review work
- ⚠️ **Manual data flow**: Jefe de Cocina intermediary role slows communication
- ⚠️ **Biometric as "truth"**: Source of truth is biometric system, but discrepancies difficult to resolve
- ⚠️ **Inconsistent rule application**: Different departments apply different standards
- ⚠️ **Staff disputes**: Frequent payroll questions requiring investigation
- ⚠️ **No middleware automation**: System-to-system discrepancy detection not automated
- Quote: "no puedo estar correteando a 70 personas a ver si marcaste, no marcaste, fichaste, no fichaste" (I can't be chasing after 70 people to see if you clocked in, didn't clock in, registered, didn't register)
- Quote: "porque digo tarde porque se fue una reunión" (because the person says they were late because they had a meeting)

**Data References:**
- Biometric attendance records
- Schedule assignments
- Manual notes of staff communications
- Payroll calculation sheets

---

## 4. PAIN POINTS & COMPLAINTS

### Priority 1: TIME (DEMORA - DELAYS)

❌ **"lo que los chicos demoraban 3-4 horas"** - Schedule planning takes 3-4 hours weekly
- Solution Impact: Automate schedule generation

❌ **"4 días al mes revisando asistencia"** - 4 days per month reviewing attendance
- Solution Impact: Automate attendance validation

❌ **"entro a muchas ocasiones"** - Frequent manual system entries needed
- Context: Housekeeping manager enters Opera multiple times per week

❌ **"un tiempo antes. Entonces no"** - Occupancy forecasting happens too late in the week
- Context: Friday planning is late for next week scheduling

### Priority 2: MANUAL PROCESSES (MANUAL)

❌ **"Manual en una hoja en una hoja en física"** - Everything is manual on physical sheets
- System: Housekeeping uses paper backup

❌ **"la fecha la ponía manual, pero"** - Dates are entered manually
- Risk: Data entry errors in Excel schedules

❌ **"cosas muy manuales, pueden tener sistemas"** - Observations that systems could automate manual work
- Implication: Staff aware of inefficiency

❌ **"movías el horario en el Excel anterior"** - Manual cutting and pasting between systems
- Current workflow: Download Excel → Modify → Re-upload

### Priority 3: ERRORS & VALIDATION (ERROR)

❌ **"no puedo estar correteando a 70 personas"** - Cannot manually verify 70 people's attendance
- Problem: Manual validation scale issue

❌ **"no me pagaron esto acá"** - Staff disputes about missing payments due to system errors
- Frequency: Recurring issue causing HR disputes

❌ **"el problema de costos es que tú no puedes tener el coste"** - No accurate real-time cost data
- Context: Cost management depends on outdated SAP information

### Priority 4: SYSTEM PROBLEMS (PROBLEMA)

❌ **"el problema del costo para que vos podás reaccionar"** - No alert system for cost changes
- SAP limitation: Price increases not automatically flagged to decision-makers
- Impact: Chef must manually monitor costs

❌ **"no entiendo esto para"** - System interface confusion/clarity issues
- Context: Multiple system interfaces (Salar, Opera, SAP, Excel)

❌ **"¿cuál es el problema acá?"** - Recurring operational questions about process flow
- Frequency: Asked multiple times, indicating process clarity issues

### Priority 5: TECHNOLOGY CONSTRAINTS (CONSTRAINTS)

❌ **"son más chicas la pantalla"** - Opera screen size decreased after update
- Frustration: "Yo chinga su madre, a la otra actualización va a cantar" (This frustrates everyone)

❌ **"la verdad está muy chistoso"** - Audio/connectivity issues during remote meetings
- Status: Technical difficulties prevent full participation

❌ **"fórmulas con las que yo estaba trabajando"** - Formula preservation lost when converting formats
- Context: Moving between systems loses calculation logic

---

## 5. DATA REFERENCES & INFORMATION FLOWS

### Reports Generated

1. **Opera Occupancy Report**
   - Data: Room occupancy, checkouts, arrivals
   - Frequency: Manual pull, typically Friday
   - Format: System download (details of conversion not provided)
   - Use: Occupancy-to-staffing conversion

2. **Salar Schedule Export**
   - Data: Staff names, current schedule, hours, days off
   - Frequency: Weekly pull
   - Format: Excel
   - Use: Baseline for schedule optimization

3. **Salar Availability Export**
   - Data: Availability by staff member
   - Frequency: As needed
   - Format: Excel
   - Use: Constraint checking

4. **Food Cost Summary** (From SAP/Chef tracking)
   - Data: Ingredient costs, price changes, food cost % by restaurant
   - Frequency: Variable, reactive to price changes
   - Format: Excel formulas
   - Use: Cost analysis and menu decisions

5. **User Typology Report**
   - Data: Breakdown of users (gender, role type)
   - Source: Salar or HR system
   - Format: Excel with formulas
   - Use: Staffing mix analysis

6. **Payroll Validation Report**
   - Data: Scheduled vs. actual attendance
   - Frequency: Monthly before payment
   - Format: Manual review + Excel
   - Use: Payment discrepancy identification

### Information Crossings & Validations

- **Schedule vs. Occupancy:** Excel schedule must align with Opera occupancy data (manual comparison)
- **Salar vs. Biometric:** Schedule assignment vs. actual attendance (monthly review)
- **SAP vs. Recipe:** Ingredient costs in SAP vs. recipe costs in Excel (manual update by chef)
- **Multiple Excel versions:** Excel 1, 2, 3 require manual consolidation

### Data Quality Issues ⚠️

- ⚠️ **Lag in occupancy data:** Friday pull, used for next week's planning (7+ day lag)
- ⚠️ **Manual data transfers:** Transcription errors between systems
- ⚠️ **Formula loss:** Converting between formats loses calculations
- ⚠️ **No real-time sync:** Systems don't communicate directly
- ⚠️ **Duplicate data sources:** Excel copies create version control problems

---

## 6. PROJECT OBJECTIVES & SUCCESS CRITERIA

### Restaurant Schedule Optimization (LTH & BF)

**Primary Goal:**
> "Hacer una eficiencia en el costo del punto de venta, teniendo en cuenta que si yo tengo mayor personal improductivo en el restaurante, estoy técnicamente perdiendo plata"

*Create cost efficiency at the point of sale, considering that if I have more unproductive staff in the restaurant, I'm technically losing money*

**Specific Target:**
- Reduce schedule from 2 days off to 1 day off per week
- Optimize male/female staffing ratio (48hr/40hr split)
- Reduce total FTE count by 1 person per location (inferred)
- Maintain service quality (apertura/medio/cierre coverage)

**AI System Requirements:**
- Auto-generate optimized weekly schedules
- Input: Occupancy, sales forecasts, staff availability
- Output: Schedule respecting labor law constraints
- Reduce planning time from 3-4 hours to near-zero

**Success Metrics:**
- ❓ FTE reduction achieved (1 person per location)
- ❓ Schedule acceptance rate (no Salar rejections)
- ❓ Planning time < 30 minutes per week
- ❓ Employee satisfaction (staff acceptance of 1-day off model)

### Housekeeping Schedule Optimization (LTH)

**Primary Goal:**
> "Tener la siguiente cantidad de camarera donde puedan producir ese día las habitaciones que tenemos para hacer como vacantes"

*Have the right amount of housekeeping staff to produce/clean the rooms we have as vacant that day*

**Specific Target:**
- Auto-calculate required staff based on occupancy
- Assign staff and room quotas daily
- Reduce manual Excel manipulation
- Enable real-time response to occupancy changes

**AI System Requirements:**
- Input: Opera occupancy data, room checkout/arrival times
- Output: Daily staffing requirements and assignments
- Constraint: 40 hours/week max per employee
- Alert: Flag insufficient staff for target room count

**Success Metrics:**
- ❓ Rooms cleaned per target met daily
- ❓ Reduction in staff over/under-utilization
- ❓ Response time to occupancy changes < 1 hour
- ❓ Elimination of paper-based backup sheets

### Broader Business Impact

**Cost Goals:**
- Reduce labor costs through optimized scheduling
- Benefit from reduced off-days (1 vs. 2 days per week)
- Reduce indirect costs (supervisor review time, HR dispute handling)

**Operational Goals:**
- Eliminate dependency on Excel for critical processes
- Reduce manual system entry work (estimated 4-6 hours/week per location)
- Improve data accuracy and real-time responsiveness

**Employee Impact:**
- ❓ Staff notification of schedule changes
- ❓ Fairness/consistency in day-off rotation
- ⚠️ Reduction from 2 to 1 day off (potential morale impact)

---

## 7. INFERRED ITEMS & PENDING CONFIRMATION

### ⚠️ Inferred Items

1. ⚠️ **Christian and Harold responsibilities**: Assumed to be SAP data entry based on context ("quién es el encargado de meter la información" - who is responsible for entering information)

2. ⚠️ **Gualberto's exact role**: Appears to be supply chain coordinator based on "Gualberto centraliza y te manda un Excel" (Gualberto centralizes and sends you an Excel) but exact title not stated

3. ⚠️ **Maria Laura Parada's location**: Appears to be coordinating across the group (both LTH and BF properties) but exact organizational structure unclear

4. ⚠️ **Schedule approval workflow**: Who approves schedules before Salar upload is not explicitly stated

5. ⚠️ **Supplier communication**: Whether supplier price changes are pushed to system or require manual inquiry

6. ⚠️ **Occupancy forecasting accuracy**: No mention of how far in advance occupancy is forecasted (1 week, 2 weeks?)

7. ⚠️ **Current FTE cost savings target**: "See if we can reduce one person" mentioned but no specific dollar amount stated

8. ⚠️ **Competing scheduling systems**: "Hay sistemas específicos para horarios" (there are specific systems for scheduling) mentioned but not named - possible consideration of other tools

### ❓ Pending Confirmation Needed

1. ❓ **Exact SAP alert configuration**: Can SAP be configured to send automated price change alerts, or is this a system limitation?

2. ❓ **Salar vs. custom Excel comparison**: Why is custom Excel used instead of native Salar functionality? (Feature gap or preference?)

3. ❓ **Employee reaction to 1-day-off policy**: Has this been communicated? What is the expected resistance level?

4. ❓ **Current FTE count**: Exact number of restaurant and housekeeping staff per location not provided

5. ❓ **Data sharing permissions**: Can Opera and Salar data be directly integrated, or are there security restrictions requiring manual export?

6. ❓ **Formula complexity**: What specific calculations in the Excel schedules would be hardest to automate?

7. ❓ **AI system scope**: Should the AI system integrate with Salar for direct upload, or provide Excel output for manual upload?

8. ❓ **Holiday/special event handling**: How are holidays, maintenance days, and special events (Father's Day breakfasts, etc.) handled in current scheduling?

---

## 8. SUMMARY OF KEY FINDINGS

### Critical Inefficiencies
1. **3-4 hours weekly** of manual schedule planning for restaurants
2. **4 days monthly** of manual attendance validation
3. **Multiple Excel versions** requiring manual consolidation
4. **No automated price alerts** for cost management
5. **Manual occupancy-to-staffing** conversion for housekeeping

### System Integration Gaps
- **Salar** → Cannot adapt to complex hotel/restaurant patterns
- **Opera** → Requires manual data extraction (Friday only)
- **SAP** → No automatic alert mechanism
- **Excel** → Central workaround for system limitations

### Labor Law Constraints (Bolivia)
- Male staff: 48 hours/week maximum
- Female staff: 40 hours/week maximum
- Minimum days off: 1 per week (project testing 1 vs. historical 2)

### Business Opportunity
- **Cost reduction:** 1 FTE elimination per location by optimizing 1-day off schedule
- **Time savings:** 3-4 hours/week per restaurant location
- **Quality improvement:** Real-time schedule responsiveness
- **Accuracy improvement:** Elimination of manual Excel errors

### AI Solution Should Address
1. ✓ Auto-generate schedules from occupancy + constraints
2. ✓ Integrate Opera occupancy data directly
3. ✓ Validate against Salar system rules
4. ✓ Reduce planning time to < 30 minutes
5. ✓ Support 1-day-off optimization
6. ✓ Enable real-time adjustments for occupancy changes

---

## APPENDIX: QUOTED PAIN POINTS (Original Spanish)

### Time/Delays
- "lo que los chicos demoraban 3-4 horas" (the boys were taking 3-4 hours)
- "4 días al mes revisando asistencia" (4 days per month reviewing attendance)
- "voy entrando a la ópera, es que todos los días entras a la ópera" (entering Opera, you're going in every day)

### Manual Work
- "Tiene que ver manual en una hoja en una hoja en física" (It has to be done manually on a sheet, on a physical sheet)
- "la fecha la ponía manual" (I was entering the date manually)
- "cosas muy manuales, pueden tener sistemas" (very manual things, could have systems)

### Cost Problems
- "parte del problema de costos es que tú no puedes tener el coste porque con un mato no ha subido" (part of the cost problem is you can't have the cost because one ingredient hasn't gone up)
- "el problema de costos es que te llega tu pedido y hasta no sabes si te subieron el precio" (the cost problem is that your order arrives and you don't even know if they raised the price)

### Process Challenges
- "no puedo estar correteando a 70 personas a ver si marcaste" (I can't be running after 70 people to see if you clocked in)
- "¿cuál es el problema acá?" (What is the problem here?) - asked multiple times

### System Issues
- "no puede ser un horario sin... consultar en ópera" (can't make a schedule without consulting Opera)
- "movías el horario en el Excel anterior en esta pestaña de aquí" (you were moving the schedule in the previous Excel in this sheet)
- "los botones, no lo había visto" (the buttons, I hadn't seen that)

---

## METHODOLOGY NOTES

- Analysis based on VTT (WebVTT) transcripts of business discussion/requirements gathering meetings
- Three separate meetings: LTH Restaurants, BF Restaurants, LTH Housekeeping
- Spanish language transcripts with occasional English segments
- Filtered for priority keywords: problema, tiempo, manual, error, demora, Excel
- Extracted people, systems, processes, pain points, and data flows
- Context-based inference used where explicit statements unavailable
- All inferred items marked with ⚠️
- All confirmation-needed items marked with ❓

---

**Document Generated:** 2026-02-03
**Status:** COMPLETE - Ready for Project Team Review
