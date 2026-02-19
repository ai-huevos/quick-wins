---
name: cierre-turistico
description: |
  Automatización del proceso de cierre turístico mensual para hoteles. Cruza reportes de Opera (P112, D110, AD154) para generar el Reporte 13 requerido por SIAT Bolivia.

  TRIGGERS:
  - "cierre turístico", "reporte turístico", "reporte 13"
  - Carpetas con archivos P112, D110, AD154 de Opera
  - Procesos de conciliación hotelera
  - Reportes para SIAT o impuestos hoteleros Bolivia
  - Cruces de huéspedes con nacionalidad/pasaporte
  - Archivos de Los Tajibos, Grupo Doria Medina, o similar
---

# Cierre Turístico

Automatiza el cierre turístico mensual: cruce de reportes Opera → Reporte 13 para SIAT.

## Proceso

```
P112 (In-House) + D110 (Registration) + AD154 (Billing)
    ↓
[cruce_p112_d110.py] → Cruce por Room + Fecha
    ↓
[generar_reporte13.py] → Excel formato SIAT
    ↓
Completar faltantes manualmente → Presentar a SIAT
```

## Ejecución Rápida

### 1. Analizar completitud
```bash
python scripts/analizar_completitud.py D110.csv --output calidad.md
```

### 2. Ejecutar cruce principal
```bash
python scripts/cruce_p112_d110.py "Reporte p112.csv" "D110.csv" "cruce_resultado.csv"
```

Output esperado:
- `cruce_resultado.csv` - Datos cruzados con nacionalidad/pasaporte
- `cruce_resultado_sin_match.csv` - Lista para búsqueda manual en Opera

### 3. Generar Reporte 13
```bash
python scripts/generar_reporte13.py cruce_resultado.csv AD154.csv Reporte13_MesAño.xlsx
```

Output:
- Hoja `Reporte13` - Formato SIAT completo
- Hoja `Pendientes_Manual` - Registros que requieren completar en Opera

## Referencias

- **Schemas de datos:** Ver [references/schemas.md](references/schemas.md) para estructura de campos y tipos
- **Workflow detallado:** Ver [references/workflow.md](references/workflow.md) para calendario y troubleshooting

## Campos Reporte 13

| Campo | Fuente | Obligatorio |
|-------|--------|-------------|
| PASAPORTE | D110.IdentificationNumber | ✅ |
| NACIONALIDAD | D110.Nationality | ✅ |
| FECHA INGRESO | P112.Arrival | ✅ |
| FECHA SALIDA | P112.Departure | ✅ |
| FACTURA | AD154.BillNo | ⚠️ |
| CUF | AD154.FiscalBillNo | ⚠️ |
| ROOM | P112.Room | ✅ |
| NOMBRE | P112.GuestName | ✅ |

## Métricas Esperadas

| Métrica | Valor Aceptable |
|---------|-----------------|
| Tasa de match P112↔D110 | >90% |
| Completitud pasaportes | >95% post-cruce |
| Registros para búsqueda manual | <10% del total |

## Troubleshooting

**Match rate bajo (<50%):** Verificar que D110 cubra el período completo del mes.

**Sin FiscalBillNo:** Normal - solo ~27% de transacciones tienen factura fiscal.

**Nacionalidad vacía:** Requiere búsqueda manual en perfil Opera o actualización de Adriscan.

## Sistemas Involucrados

| Sistema | Tipo | Archivos |
|---------|------|----------|
| Opera PMS | Core hotelero | P112, D110, AD154 |
| SIAT | Impuestos Bolivia | Destino final |
| Adriscan | Escáner documentos | (Upstream, no archivos) |
