<p align="center">
  <img src="https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.9+"/>
  <img src="https://img.shields.io/badge/Status-Phase%201%20Completed-00ff9d?style=for-the-badge" alt="Phase 1 Completed"/>
  <img src="https://img.shields.io/badge/Conciliations-15%20Active-FF6B6B?style=for-the-badge" alt="Conciliations"/>
</p>

<h1 align="center">🏦 Finance Automation Hub</h1>

<p align="center">
  <strong>Automating Financial Reconciliation for Grupo Doria Medina</strong><br/>
  <em>Transforming 135+ hours/month of manual work into intelligent automation</em>
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Quick Start](#-quick-start)
- [Conciliation Status](#-conciliation-status)
- [Architecture](#-architecture)
- [Project Structure](#-project-structure)
- [Testing](#-testing)

---

## 🎯 Overview

**Finance Automation Hub** is the central platform for automating financial reconciliations between CMNET, Opera, Satcom, and SIAT systems.

**Key Achievements (Phase 1):**
- ✅ **15 Automated Conciliations** (8 Bolivia Foods, 7 Los Tajibos)
- ✅ **High ROI Automation**: Automated LT-C01 (Opera↔Satcom) & LT-C02 (Satcom↔SIAT) saving ~77h/month.
- ✅ **Autonomous Cross-Reference**: Full field-level matching (CUF, Folio, Amount) between disjoint systems.
- ✅ **58 Passing E2E Tests**: Comprehensive test suite ensuring data integrity.

---

## 🚀 Quick Start

### 1. Run Quick Wins (5 scripts)
Calculates costs, mermas, refrigerios, and simple audits.
```bash
python3 run_conciliation.py --quick-wins
```

### 2. Run High-ROI Conciliations (Daily Work)
Performs complex cross-system matching (Opera, Satcom, SIAT).
```bash
python3 run_conciliation.py --high-roi
```

### 3. Run Specific Conciliation
```bash
python3 run_conciliation.py --id LT-C01
python3 run_conciliation.py --id BF-C03
```

---

## 📊 Conciliation Status

| ID | Name | System A | System B | Frecuency | Status | ROI |
|----|------|----------|----------|-----------|--------|-----|
| **BF-C01** | Kardex Excel | CMNET | Excel | Monthly | 🟢 Ready | 8h |
| **BF-C02** | Kardex Físico | Kardex | Físico | Monthly | 🟢 Ready | 6h |
| **BF-C03** | Costo Límite | Costo | KPI | Monthly | 🟢 Automated | Quick Win |
| **BF-C04** | Merma Alertas | Merma | Histórico | Monthly | 🟢 Automated | Quick Win |
| **BF-C05** | Refrigerios | Refri | Histórico | Monthly | 🟢 Automated | Quick Win |
| **BF-C06** | CPP Valid. | CPP | CMNET | Monthly | 🟢 Ready | 1h |
| **BF-C07** | Saldo Positivo | Saldo | 0 | Monthly | 🟢 Automated | Quick Win |
| **BF-C08** | Proveedores | Prov | Kardex | Monthly | 🟢 Ready | 1h |
| **LT-C01** | **Opera-Satcom** | Opera | Satcom | **Daily** | 🟢 **Automated** | **44h/mo** |
| **LT-C02** | **Satcom-SIAT** | Satcom | SIAT | **Daily** | 🟢 **Automated** | **33h/mo** |
| **LT-C03** | Opera-SIAT | Opera | SIAT | Daily | 🟢 Ready | 1.5h/d |
| **LT-C04** | Micros-Satcom | Micros | Satcom | Daily | 🟢 Ready | 1h/d |
| **LT-C05** | SAP Costos | SAP | Satcom | Monthly | 🟢 Ready | 2h |
| **LT-C06** | Anuladas | Anuladas | SIAT | Monthly | 🟢 Automated | Quick Win |
| **LT-C07** | Maitre Ops | Maitre | Ops | Daily | 🟡 On Hold | 0.5h/d |
| **LT-C08** | Libro Mayor | Contab | Varios | Monthly | 🟢 Ready | 2h |

---

## 🏗️ Architecture

### Modular Design
Each conciliation is an independent class inheriting from `BaseConciliation`.

```python
class LTC01OperaSatcom(BaseConciliation):
    @property
    def id(self) -> str: return "LT-C01"
    
    def _execute(self) -> ConciliationResult:
        # Load Raw Files
        # Normalize Data
        # Perform Matching
        # Return Result
```

### Data Flow
1. **Input**: Raw Excel/Text files in `data/raw/{company}/`
2. **Process**: Python scripts in `src/conciliations/` use `pandas` for ETL and matching.
3. **Output**: CLI Summary + JSON detailed results (future: HTML/Excel dashes).

---

## 📁 Project Structure

```
finance_hub/
├── run_conciliation.py             # CLI Runner
├── src/
│   ├── conciliations/              # Source Code
│   │   ├── base.py                 # Base Class
│   │   ├── registry.py             # Central Registry
│   │   ├── bolivia_foods/          # BF Scripts
│   │   └── los_tajibos/            # LT Scripts
│   └── utils/
│       └── excel_parser.py         # Robust Excel Loader
├── tests/
│   └── e2e/                        # End-to-End Tests
├── data/
│   └── raw/                        # Input Data
└── config/                         # Configuration
```

---

## 🧪 Testing

The project maintains a rigorous E2E test suite.

```bash
# Run all tests
python3 -m pytest tests/e2e/test_conciliations_e2e.py -v
```

**Current State**: 58/58 tests passing.

---

<p align="center">
  <strong>Finance Automation Hub</strong><br/>
  <em>Built for Grupo Doria Medina</em>
</p>
