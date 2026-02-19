# Manual Process Validation Protocol (Pre-SAP)
**Objective**: Validate the logic and integrity of current manual artifacts (Excel files, Conciliation Matrix) to ensure the "Rules of the Game" are clear before automating with SAP.
**Scope**: All 14 identified conciliaciones, focusing on the 5 Critical Workflows.

---

## 1. The "Paper Trail" Audits (Physical vs Excel)

Before automating, we must prove the current manual data is trustworthy.

### Audit A: The Inventory Workflow (BF-C02)
*Context: Physical counts on paper -> Excel -> Comparison.*
**Validation Step**:
1.  **Select**: 5 random items from `Inventario Finale Octubre 2025.xlsx`.
2.  **Trace**: Ask for the source photograph/scan of the *handwritten* paper sheet for these 5 items.
3.  **Verify**: Does the handwritten number match the Excel number exactly?
    *   *Goal*: Quantify transcription error rate.
    *   *If Fail*: The automation needs a "Double Blind" entry on the app (two people count/enter).

### Audit B: The "Lost" Folios (LT-C01)
*Context: Opera vs Satcom manual matching.*
**Validation Step**:
1.  **Select**: The `xls7. Revision Satcom Vs. SIAT.xlsx` file.
2.  **Trace**: Pick 3 "Red" (unmatched) rows.
3.  **Verify**: manually finding these IDs in the raw `Reporte Opera D110` and `Rep. Satcom` source files.
    *   *Goal*: Confirm if the "missing" data is truly missing or just a format mismatch (e.g., `F-001` vs `F001`).

---

## 2. Logic Stress Tests (The "Excel Glue")

We need to verify the formulas and logic currently used by Carla and Pamela.

### Test C: The Cost Ratio Logic (BF-C03)
*Current Rule*: "Costo < 40%".
**Validation Step**:
1.  **Scenario**: Apply this rule to the historical data in `2025-XXXXX.xlsx` (SAP Export).
2.  **Check**: How many times in 2024 did we *actually* exceed 40%?
    *   *If 0%*: The rule is too loose.
    *   *If 50%*: The rule is ignored/broken.
    *   *Target*: Establish a realistic baseline (e.g., "Alert if > 34%").

### Test D: The "Merma" Threshold (BF-C04)
*Current Rule*: "Compare vs previous month".
**Validation Step**:
1.  **Scenario**: Calculate standard deviation of Merma for Top 10 ingredients over 6 months (if available).
2.  **Check**: Is a flat "% vs last month" valid?
    *   *Hypothesis*: Seasonality might make "Dec vs Nov" naturally vary by >20%.
    *   *Outcome*: Define distinct thresholds per Category (Meat vs Veg vs Dry Grid).

---

## 3. Data Structure Readiness (The "Schema Check")

Can the current Excel snapshots actually feed an automation?

### Check E: Consistency Monitor
**Validation Step**:
1.  **Compare**: `Reporte Opera D110 Nov25.xlsx` vs `Reporte Opera D110 Oct25.xlsx`.
2.  **Verify**:
    *   Are column headers IDENTICAL?
    *   Is the "Total" cell in the same coordinates?
    *   Are dates formatted `DD/MM/YYYY` in both?
    *   *Goal*: If headers shift monthly, simple scrapers will fail. We need dynamic header search.

### Check F: The "Dirty Data" Scan
**Validation Step**:
1.  **Scan**: `2. Kardex Octubre 2025.xlsx`.
2.  **Verify**:
    *   Rows with `NULL` or `Blank` Item IDs?
    *   Negative quantities where impossible (e.g., "Sales" of -5 steaks)?
    *   Mixed text/numbers in Price columns (e.g., "1,000" vs "1000")?

---

## 4. Execution Checklist for Tomorrow

Before the SAP API arrives, we need "Green Lights" on these basics:

- [ ] **Inventory**: Proven that paper-to-excel transcription error is < 1%.
- [ ] **Formulas**: Validated that the "40% Cost" rule triggers meaningful alerts.
- [ ] **Formatting**: Confirmed that source reports (Opera/Satcom) have stable column structures.
- [ ] **Mapping**: Mapped the "Unknown" Table Names in SAP to our business terms (e.g., `OINV` = "Factura Cliente").
