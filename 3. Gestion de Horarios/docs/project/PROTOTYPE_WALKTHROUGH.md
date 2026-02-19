# Phase 1: Quick Wins - Implementation Walkthrough

We have successfully implemented the core automation scripts for **Labor Law Compliance** and **Attendance Variance Checking**. These tools are ready to use on your Excel files to immediately reduce manual review time.

## 1. Labor Law Validator (`validate_schedule.py`)

This script scans restaurant weekly schedules to ensure they comply with Bolivian labor laws (max 48h/40h per week, at least 1 day off).

### Usage
Run the script passing the path to a schedule Excel file:

```bash
python3 scripts/validate_schedule.py "/path/to/HORARIO.xlsx"
```

### Verification Results (Sample)
Input: `HORARIO COCINA TERRAZA DEL 01 AL 07 DE SEPTIEMBRE 2025.xlsx`

| Employee | Total Hours | Status | Issues Found |
|----------|-------------|--------|--------------|
| EPIFANIA QUIROZ | 40.0 | PASS | ✅ Compliant (40h) |
| ALEXANDER ROJAS | 40.0 | PASS | ✅ Compliant (40h) |
| JOSÉ GUZMÁN | 48.0 | FAIL | ⚠️ Exceeds 40h (Check if Female) |
| BRENDA PEDRIEL | 42.0 | FAIL | ⚠️ Exceeds 40h (42h) |

> [!NOTE]
> The script currently flags anyone over 40h as a "Warning" to check gender, as gender is not explicitly in the file. Over 48h is a critical error.

---

## 2. Attendance Variance Checker (`check_attendance_variance.py`)

This script compares "Scheduled" vs "Actual" biometric logs to automatically flag late arrivals (>15 mins), early departures, and missing punches.

### Usage
Run the script passing the path to an attendance tracking Excel file:

```bash
python3 scripts/check_attendance_variance.py "/path/to/SeguimientoAsistencia.xlsx"
```

### Verification Results (Sample)
Input: `SeguimientoAsistencia - 2025 - 11 La Guardia.xlsx`

**Summary:**
- **Total Exceptions Found:** 124
- **Key Issues Identified:**
  - **Late Arrivals:** Detected significant delays (e.g., 42 min late).
  - **Early Departures:** Detected staff leaving before shift end (e.g., 97 min early).
  - **Missing Punches:** Automatically flagged missing In/Out records.

**Example Findings:**
```csv
Employee,Date,Type,Scheduled,Actual,Variance
CALLE PELAIZ GUIDO LUIS,2025-11-04,LATE ARRIVAL,17:00:00,17:42:32,42.5
CARRASCO VACA MIGUEL ANGEL,2025-11-13,EARLY DEPARTURE,23:00:00,21:22:11,97.8
```

## 3. Occupancy Automation (Phase 2)

We have prototyped the **Daily Housekeeping Calculator**. Since we don't have the live Opera API yet, we included a mock data generator.

### Usage

1. **Generate Mock Data** (Simulating Opera export):
   ```bash
   python3 scripts/mock_opera_export.py
   ```
   *Output: `mock_opera_daily_report.xlsx`*

2. **Calculate Staffing Needs**:
   ```bash
   python3 scripts/calculate_housekeeping_needs.py mock_opera_daily_report.xlsx
   ```

### Application Logic
The calculator applies specific productivity metrics to the room status:
- **Departure Clean** (Vacant Dirty): 45 mins
- **Stayover Clean** (Occupied Dirty): 25 mins
- **Productivity Goal**: ~12-14 rooms/shift

### Sample Output
```text
--- Calculating Housekeeping Needs: mock_opera_daily_report.xlsx ---
Vacant Dirty (Departures): 14
Occupied Dirty (Stayovers): 23

--- Staffing Recommendation ---
Total Service Hours Needed: 20.1 hours
Staff Required (8h shifts): 3 people
Average Rooms per Staff: 12.3
```

## 4. AI Schedule Optimization (Phase 2 - Manager)

We built the core engine that turns the "Staff Needed" numbers into a real Weekly Schedule, respecting labor limits.

### Usage
1. **Generate Mock Staff** (One-time setup):
   ```bash
   python3 scripts/mock_staff_db.py
   ```
   *Output: `mock_staff_db.xlsx`*

2. **Run Optimizer**:
   ```bash
   python3 scripts/generate_optimized_schedule.py mock_opera_daily_report.xlsx mock_staff_db.xlsx
   ```
   *Output: `optimized_weekly_schedule.xlsx`*

### How it Works
- Reads daily labor demand (hours needed).
- Sorts staff by "Least Hours Worked".
- Assigns 8-hour shifts to fill the demand.
- **Constraints**:
  - Checks if staff reached 6 days/week.
  - Checks max hours (40 for F).

### Sample Output
The tool produces an Excel file where you can pivot by Day:

| Employee | Monday | Tuesday | Total Hours |
|----------|--------|---------|-------------|
| Maria Perez | 08:00 - 16:00 | OFF | 40 |
| Ana Gomez | OFF | 08:00 - 16:00 | 40 |

## 5. WhatsApp Bot Simulator (Phase 1 - Employee)

We built a CLI-based simulator that interacts exactly like the real **Kapso (WhatsApp)** integration will. It uses the same JSON payload structure found in `system0`.

### Usage
1. **Start the Simulator**:
   ```bash
   python3 scripts/whatsapp_bot_sim.py
   ```
2. **Interact (Type commands)**:
   - `Ver horario`
   - `Reportar ausencia`
   - `Confirmar`

### Verified Scenarios
1. **Absence Reporting Flow**:
   - User: "Reportar ausencia"
   - Bot: "Indica fecha"
   - User: "Mañana"
   - Bot: "Indica motivo"
   - User: "Gripe"
   - Bot: "✅ Registrado. Supervisor notificado." -> *Triggers Manager Alert*

2. **Schedule Check**:
   - User: "Ver horario"
   - Bot: Returns formatted text schedule.

## Next Steps
1. **Connect**: Replace mock inputs with real Opera/Salar data (Phase 2 Core).
2. **Deploy**: Start Phase 1 (Communication) to send these schedules to WhatsApp.
