# File Inventory

## Summary
- **Total files**: 11
- **By type**: Documents: 4, Data/CSV: 4, Data/XLSX: 3
- **Total size**: ~9.5 MB
- **Subfolders**: COMVERSA, LOS TAJIBOS

## Folder Structure
```
6. CALL CENTER/
├── COMVERSA/                               (1 file)
│   └── COMVERSA - Call Center.docx
└── LOS TAJIBOS/                            (10 files)
    ├── Call center - Información Indispensable Call Center.docx
    ├── EJEMPLO DE PREGUNTAS Y RESPUESTAS FRECUENTES JARDIN DE ASIA.docx
    ├── FLUJO DE ATENCIÓN DE HOSPEDAJE.docx
    ├── LISTA DE CLIENTES MEITRE - BAR CIELO LPZ.csv
    ├── LISTA DE CLIENTES MEITRE - BAR CIELO SANTA CRUZ.csv
    ├── LISTA DE CLIENTES MEITRE - JARDIN DE ASIA.csv
    ├── LISTA DE CLIENTES MEITRE - LA TERRAZA.csv
    ├── SIP SEPTIEMBRE PAGOS CALL CENTER.xlsx
    ├── SIP OCTUBRE PAGOS CALL CENTER.xlsx
    └── SIP NOVIEMBRE PAGOS CALL CENTER.xlsx
```

## Complete Inventory

### Documents (4 files)

| File | Path | Size | Type | Key Sections |
|------|------|------|------|--------------|
| COMVERSA - Call Center.docx | /COMVERSA/ | 20KB | Procedure | Volumen consultas, tipos consultas, flujos GT-SC |
| Call center - Información Indispensable Call Center.docx | /LOS TAJIBOS/ | 659KB | Procedure Master | FAQs múltiples restaurantes, procesos Meitre, volúmenes por canal |
| EJEMPLO DE PREGUNTAS Y RESPUESTAS FRECUENTES JARDIN DE ASIA.docx | /LOS TAJIBOS/ | 24KB | FAQ Script | 17+ preguntas frecuentes con respuestas estándar |
| FLUJO DE ATENCIÓN DE HOSPEDAJE.docx | /LOS TAJIBOS/ | 884KB | Process Flow | Cotización, pago QR/Link, confirmación vía Ventas |

### Data Files - CSV (4 files)

| File | Path | Rows | Columns | Date Range | Source System |
|------|------|------|---------|------------|---------------|
| LISTA DE CLIENTES MEITRE - JARDIN DE ASIA.csv | /LOS TAJIBOS/ | 35,150 | 22 | 2021-2025 | Meitre |
| LISTA DE CLIENTES MEITRE - BAR CIELO LPZ.csv | /LOS TAJIBOS/ | 16,713 | 22 | - | Meitre |
| LISTA DE CLIENTES MEITRE - LA TERRAZA.csv | /LOS TAJIBOS/ | 8,782 | 22 | - | Meitre |
| LISTA DE CLIENTES MEITRE - BAR CIELO SANTA CRUZ.csv | /LOS TAJIBOS/ | 7,795 | 22 | - | Meitre |

**Total Meitre records**: 68,440 clientes

**Meitre columns**: CLIENTE, PAÍS, EMAIL, TELÉFONO, CUMPLEAÑOS, ANIVERSARIO, RESERVAS, WALK IN, CANCELADAS, NO-SHOW, VISITAS, ÚLTIMA, AGENTE, BLACKLIST, VIP, OPT-IN EMAIL, REGULAR, GASTADOR, BLOQUEADO, NOTAS, NOTAS DEL USUARIO, NOTAS DEL ADMINISTRADOR

### Data Files - XLSX (3 files)

| File | Path | Rows | Columns | Period | Purpose |
|------|------|------|---------|--------|---------|
| SIP SEPTIEMBRE PAGOS CALL CENTER.xlsx | /LOS TAJIBOS/ | ~224 | 13 | Sept 2024 | QR Payment verification |
| SIP OCTUBRE PAGOS CALL CENTER.xlsx | /LOS TAJIBOS/ | ~224 | 13 | Oct 2024 | QR Payment verification |
| SIP NOVIEMBRE PAGOS CALL CENTER.xlsx | /LOS TAJIBOS/ | 224 | 13 | Nov 2024 | QR Payment verification |

**SIP columns**: ID QR, Alias, Estado Pago, Cuenta Ref., Fecha Proceso, Fecha Pago, Monto, Moneda, Titular Origen Pago, Comisión Porcentaje, Comisión, Nombre Servicio, Nombre Empresa

## Quality Flags
- ✅ All files readable and structured
- ⚠️ Large CSV files (Jardin de Asia: 4.3MB, 35K rows)
- ⚠️ COMVERSA doc has duplicated content (same text appears twice)

## Processing Notes
- Documents are procedure-heavy with embedded screenshots
- CSVs are full Meitre exports with customer history
- XLSX files are payment platform exports (SIP = Simple Payment)
- Spanish content throughout
