# 📖 User Guide - Finance Automation Hub

## Simple Step-by-Step Guide for End Users

This guide explains how to use the Finance Automation Hub to run conciliations (reconciliations) for Bolivia Foods or Los Tajibos.

---

## 🎯 What You Need to Know

**What is a conciliation?**  
A conciliation compares data from different systems (like CMNET, Opera, Satcom, SIAT) to find discrepancies, validate costs, or check inventory. Instead of doing this manually in Excel, the system does it automatically.

**What do you need?**  
- Your Excel/data files from the systems
- Python 3.9+ installed on your computer
- Access to the finance_hub folder

---

## 📁 Step 1: Prepare Your Files

Before running any conciliation, you need to place your input files in the correct folder.

### File Structure

```
finance_hub/
└── data/
    └── raw/
        ├── bolivia_foods/          ← For Bolivia Foods files
        │   └── BOLIVIAN FOODS/
        │       ├── 2. Kardex Octubre 2025.xlsx
        │       ├── 5. CV Ejecutado Octubre 2025.xlsx
        │       └── ... (other files)
        │
        └── los_tajibos/            ← For Los Tajibos files
            └── LOS TAJIBOS/
                └── Conciliaciones entre Sistemas (Pamela Mejia)/
                    ├── xls1. Reporte D110 - Opera .mht
                    ├── xls2. Reporte RB003 - Satcom.xlsx
                    └── ... (other files)
```

### What Files Go Where?

**For Bolivia Foods:**
- Place files in: `data/raw/bolivia_foods/BOLIVIAN FOODS/`
- Keep the exact folder name: `BOLIVIAN FOODS` (with capital letters)

**For Los Tajibos:**
- Place files in: `data/raw/los_tajibos/LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/`
- Keep the exact folder structure

---

## 🚀 Step 2: Run Conciliations

### Option A: Run a Single Conciliation

To run one specific conciliation (e.g., BF-C01, BF-C02, BF-C03, BF-C04):

```bash
python3 run_conciliation.py --id BF-C01
python3 run_conciliation.py --id BF-C02
python3 run_conciliation.py --id BF-C03
python3 run_conciliation.py --id BF-C04
```

**Example:** If you want to run conciliation BF-C03 (Costo de Venta < 40% Límite):
```bash
python3 run_conciliation.py --id BF-C03
```

### Option B: Run Multiple Conciliations

**Run all Quick Wins (5 conciliations):**
```bash
python3 run_conciliation.py --quick-wins
```

**Run all High-ROI conciliations (LT-C01, LT-C02):**
```bash
python3 run_conciliation.py --high-roi
```

**Run all conciliations for a company:**
```bash
python3 run_conciliation.py --company "Bolivia Foods"
python3 run_conciliation.py --company "Los Tajibos"
```

**Run ALL conciliations:**
```bash
python3 run_conciliation.py --all
```

### Option C: Validate Files Without Running (Dry Run)

To check if your files are in the right place without actually running the conciliation:

```bash
python3 run_conciliation.py --id BF-C03 --dry-run
```

This will tell you if files are missing or in the wrong location, but won't execute the conciliation.

---

## 📋 Step-by-Step Example: Running Conciliations 1, 2, 3, and 4

Let's say you need to run **BF-C01**, **BF-C02**, **BF-C03**, and **BF-C04** for Bolivia Foods.

### Step 1: Check What Files You Need

Each conciliation needs specific files:

- **BF-C01** (Kardex Excel): Needs `2. Kardex Octubre 2025.xlsx`
- **BF-C02** (Kardex Físico): Needs `2. Kardex Octubre 2025.xlsx` AND `Inventario Finale Octubre 2025 (Ballivian).xlsx`
- **BF-C03** (Costo Límite): Needs `5. CV Ejecutado Octubre 2025.xlsx`
- **BF-C04** (Mermas): Needs `2. Kardex Octubre 2025.xlsx`

### Step 2: Place Your Files

1. Navigate to the finance_hub folder
2. Make sure these files exist in `data/raw/bolivia_foods/BOLIVIAN FOODS/`:
   - `2. Kardex Octubre 2025.xlsx`
   - `5. CV Ejecutado Octubre 2025.xlsx`
   - `Inventario Finale Octubre 2025 (Ballivian).xlsx`

### Step 3: Validate Files (Optional but Recommended)

Before running, check that files are in place:

```bash
python3 run_conciliation.py --id BF-C01 --dry-run
python3 run_conciliation.py --id BF-C02 --dry-run
python3 run_conciliation.py --id BF-C03 --dry-run
python3 run_conciliation.py --id BF-C04 --dry-run
```

If you see "✅ SUCCESS" or "Dry run - inputs validated", you're good to go!

### Step 4: Run Each Conciliation

Run them one by one:

```bash
# Run BF-C01
python3 run_conciliation.py --id BF-C01

# Run BF-C02
python3 run_conciliation.py --id BF-C02

# Run BF-C03
python3 run_conciliation.py --id BF-C03

# Run BF-C04
python3 run_conciliation.py --id BF-C04
```

**Or run them all at once:**

Since BF-C03, BF-C04 are Quick Wins, you can run all Quick Wins together:

```bash
python3 run_conciliation.py --quick-wins
```

This will run: BF-C03, BF-C04, BF-C05, BF-C07, and LT-C06.

**To run BF-C01 and BF-C02 specifically**, run them individually:

```bash
python3 run_conciliation.py --id BF-C01
python3 run_conciliation.py --id BF-C02
```

---

## 📊 Understanding the Output

When you run a conciliation, you'll see output like this:

```
────────────────────────────────────────────────────────────
▶️  Running: BF-C03 - Costo de Venta < 40% Límite
   Company: Bolivia Foods
   Mode: EXECUTE
────────────────────────────────────────────────────────────

✅ SUCCESS
Análisis de costos completado: 150 items, mes 2025-10

📊 Metrics:
   Records Processed: 150
   Records Matched: 145
   Records Flagged: 5
   Execution Time: 2.34s

📋 Alerts (5):
   1. {'type': 'HIGH_COST_ITEM', 'marca': 'BK', 'item': 'ITEM-123', 'cost_value': 75000.0}
   ...
```

**What the statuses mean:**
- ✅ **SUCCESS**: Everything worked correctly
- ⚠️ **WARNING**: Found some issues that need attention (e.g., items exceeding thresholds)
- ❌ **ERROR**: Something went wrong (missing files, data errors)

---

## 🔍 List All Available Conciliations

To see all available conciliations and their details:

```bash
python3 run_conciliation.py --list
```

This shows:
- All Bolivia Foods conciliations (BF-C01 to BF-C08)
- All Los Tajibos conciliations (LT-C01 to LT-C08)
- Which ones are Quick Wins 🟢
- Which ones are High ROI ⭐
- Estimated time savings

---

## ❓ Troubleshooting

### Problem: "Missing required file(s)"

**Solution:** 
1. Check that your file is in the correct folder
2. Check that the file name matches exactly (including spaces and capitalization)
3. Check the folder structure matches what's expected

**Example:** For BF-C03, the file should be at:
```
data/raw/bolivia_foods/BOLIVIAN FOODS/5. CV Ejecutado Octubre 2025.xlsx
```

### Problem: "Unknown conciliation ID"

**Solution:**
- Use the `--list` command to see all available IDs
- Make sure you're using the correct format: `BF-C01`, `LT-C02`, etc. (with capital letters and hyphen)

### Problem: Python command not found

**Solution:**
- Make sure Python 3.9+ is installed
- Try `python` instead of `python3` (on Windows)
- Check your PATH environment variable

---

## 💡 Tips

1. **Always validate first**: Use `--dry-run` before running to check files are in place
2. **Check file names**: File names must match exactly (including spaces, periods, capitalization)
3. **Folder structure matters**: Keep the exact folder structure (`BOLIVIAN FOODS`, not `bolivian foods`)
4. **Run one at a time**: If you're new, run conciliations one at a time to see results clearly
5. **Save outputs**: Use `--output results.json` to save results to a file:
   ```bash
   python3 run_conciliation.py --id BF-C03 --output results.json
   ```

---

## 📞 Need Help?

If you encounter issues:
1. Check the file paths and names match exactly
2. Use `--dry-run` to validate inputs
3. Use `--list` to see all available conciliations
4. Check the README.md for more technical details

---

**Last Updated:** February 2026
