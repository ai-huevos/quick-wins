# Workflow de Cierre Turístico

## Calendario

| Día | Acción | Responsable |
|-----|--------|-------------|
| 1-2 del mes | Descargar reportes Opera del mes anterior | Paula / Trigger |
| 2-5 del mes | Ejecutar cruces automatizados | Script |
| 5-10 del mes | Completar pasaportes faltantes (manual) | Paula |
| 10-15 del mes | Validar con SIAT | Paula |
| 15 del mes | Presentación bimestral (meses impares) | Paula |

---

## Proceso Detallado

### Paso 1: Descarga de Reportes Opera

**Trigger:** Día 2-3 de cada mes

**Archivos a descargar:**
1. **P112** - In-House Guests del mes cerrado
2. **D110** - Guest Registration del mes cerrado
3. **AD154** - Billing del mes cerrado

**Ruta de descarga:** Local server → Carpeta proceso mensual

**Comando futuro (cuando trigger esté implementado):**
```
Opera → Scheduled Reports → Monthly → P112, D110, AD154
```

---

### Paso 2: Análisis de Completitud

**Script:** `analizar_completitud.py`

```bash
python analizar_completitud.py D110.csv --output calidad_d110.md
python analizar_completitud.py "Reporte p112.csv" --output calidad_p112.md
```

**Validar:**
- D110 tiene >95% Nationality
- D110 tiene >95% IdentificationNumber
- P112 cubre todas las fechas del mes

**Si completitud < 90%:** Verificar que el export de Opera esté completo.

---

### Paso 3: Cruce P112 ↔ D110

**Script:** `cruce_p112_d110.py`

```bash
python cruce_p112_d110.py "Reporte p112.csv" "D110.csv" "cruce_nov2025.csv"
```

**Output:**
- `cruce_nov2025.csv` - Resultado completo
- `cruce_nov2025_sin_match.csv` - Registros para búsqueda manual

**Métricas esperadas:**
- Tasa de match > 90%
- Si < 90%, verificar:
  - Formatos de fecha
  - Período de D110 cubre todo el mes
  - Números de habitación consistentes

---

### Paso 4: Enriquecimiento con Facturación

**Script:** `generar_reporte13.py`

```bash
python generar_reporte13.py cruce_nov2025.csv AD154.csv Reporte13_Nov2025.xlsx
```

**Hojas generadas:**
1. `Reporte13` - Datos consolidados
2. `Pendientes_Manual` - Registros sin pasaporte/nacionalidad

---

### Paso 5: Completar Datos Faltantes (Manual)

**Para cada registro en `Pendientes_Manual`:**

1. Abrir Opera
2. Buscar por: Room + Fecha de Ingreso
3. Abrir perfil del huésped
4. Copiar:
   - Nationality → NACIONALIDAD
   - Document Number → CARNET/PASAPORTE
5. Validar que factura coincida

**Tiempo estimado:** ~2-3 segundos por registro

---

### Paso 6: Validación SIAT

**Manual (sin automatización actual):**

1. Acceder a portal SIAT
2. Para cada factura con CUF:
   - Verificar estado
   - Confirmar NIT beneficiario
3. Actualizar columnas:
   - CUF O NRO DE AUTORIZACION
   - NIT O CI DEL BENEFICIARIO

---

### Paso 7: Presentación

**Frecuencia:** Bimestral

**Formato:** Excel con hojas por mes

**Entrega:** Upload a portal SIAT o envío a contabilidad

---

## Troubleshooting

### Error: Tasa de match < 50%

**Causas posibles:**
1. D110 no cubre el período completo
2. Formatos de fecha incompatibles
3. Habitaciones con formato diferente (101 vs 0101)

**Solución:**
```bash
# Verificar período de D110
python -c "import pandas as pd; d=pd.read_csv('D110.csv'); print(d['ArrivalDate'].min(), d['ArrivalDate'].max())"
```

### Error: Muchos registros sin FiscalBillNo

**Causa:** AD154 contiene transacciones internas sin factura fiscal

**Solución:** Es normal que ~70% no tenga FiscalBillNo. Solo huéspedes con factura fiscal tendrán este campo.

### Error: Nacionalidad vacía en D110

**Causas:**
1. Adriscan no leyó el documento
2. Front Desk no completó el campo

**Solución:** Búsqueda manual en perfil Opera o solicitar a Front Desk que complete.
