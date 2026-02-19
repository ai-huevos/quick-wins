# ⚖️ CONCILIATION MATRIX - Agent 4: CONCILIATION_ANALYST

---

## 1. MATRIZ DE CONCILIACIONES

| ID | Nombre | Sistema A | Sistema B | Campo A | Campo B | Frecuencia | Owner | Tiempo Actual | ¿Automatizable? |
|----|--------|-----------|-----------|---------|---------|------------|-------|---------------|-----------------|
| C01 | Cruce Huéspedes P112-D110 | Opera P112 | Opera D110 | Room + Arrival | RoomNo + ArrivalDate | Mensual | Paula | ~30 min | ✅ Simple |
| C02 | Enriquecimiento Pasaportes | Opera D110 | Opera Perfiles | RoomNo + Arrival | Perfil individual | Mensual | Paula | 4-6 hrs | ⚠️ Alta (manual 1x1) |
| C03 | Cruce Facturas-Huéspedes | Excel Consolidado | Opera AD154 | NUMERO DE FACTURA | FiscalBillNo | Mensual | Paula | ~1 hr | ✅ Media |
| C04 | Validación SIAT | Excel Consolidado | SIAT | CUF | Número autorización | Bimestral | Paula | ~2 hrs | ❓ Depende API |
| C05 | Validación Nacionalidad | Opera Perfil | Adriscan | Country/Region | OCR Documento | Por check-in | Front Desk | 2-5 min/huésped | 🔴 Muy Alta |

---

## 2. FLUJOS DETALLADOS - TOP 5 CONCILIACIONES CRÍTICAS

### C01: Cruce P112 ↔ D110

```mermaid
flowchart LR
    subgraph INPUT
        P112[P112.csv<br/>5,596 rows<br/>Room, Arrival, GuestName]
        D110[D110.csv<br/>90 rows<br/>RoomNo, ArrivalDate, Nationality, ID]
    end

    subgraph PROCESO
        T1[Normalizar fechas<br/>DD/MM/YY → ISO]
        T2[JOIN ON<br/>Room = RoomNo AND<br/>Arrival = ArrivalDate]
        T3[Validar matches]
    end

    subgraph OUTPUT
        O1[Registro cruzado<br/>con Nacionalidad + Pasaporte]
        O2[❌ No matches<br/>requieren búsqueda manual]
    end

    P112 --> T1
    D110 --> T1
    T1 --> T2
    T2 --> T3
    T3 --> O1
    T3 --> O2
```

**Complejidad:** 🟢 Simple
- Mismos identificadores (Room + Fecha)
- Solo requiere normalización de formato fecha

---

### C02: Enriquecimiento Pasaportes (CRÍTICO)

```mermaid
flowchart TB
    subgraph INPUT
        E1[Excel con huéspedes<br/>SIN pasaporte]
    end

    subgraph PROCESO_ACTUAL["❌ PROCESO ACTUAL (MANUAL)"]
        M1[Abrir Opera]
        M2[Buscar por Room + Fecha]
        M3[Entrar a perfil huésped]
        M4[Copiar nacionalidad]
        M5[Copiar pasaporte]
        M6[Pegar en Excel]
        M7{¿Más registros?}
    end

    subgraph OUTPUT
        O1[Excel con pasaportes<br/>~1,700 rows/mes]
    end

    E1 --> M1
    M1 --> M2
    M2 --> M3
    M3 --> M4
    M4 --> M5
    M5 --> M6
    M6 --> M7
    M7 -->|Sí| M2
    M7 -->|No| O1

    style PROCESO_ACTUAL fill:#ffcccc
```

**Complejidad:** 🔴 Muy Alta
- Requiere acceso individual a cada perfil
- No existe reporte que consolide pasaportes
- ~1,700 iteraciones por mes
- **Tiempo estimado:** 4-6 horas/mes (2-3 segundos por registro)

---

### C03: Cruce Facturas AD154 ↔ Excel

```mermaid
flowchart LR
    subgraph INPUT
        AD154[AD154.csv<br/>20,000 trx<br/>BillNo, Room, FiscalBillNo]
        EXC[Excel Consolidado<br/>NUMERO DE FACTURA, Room]
    end

    subgraph PROCESO
        T1[GROUP BY BillNo<br/>en AD154]
        T2[MATCH ON<br/>FiscalBillNo ↔ NUMERO DE FACTURA]
        T3[Validar montos]
    end

    subgraph OUTPUT
        O1[Facturas validadas]
        O2[⚠️ 73% sin FiscalBillNo<br/>en AD154]
    end

    AD154 --> T1
    T1 --> T2
    EXC --> T2
    T2 --> T3
    T3 --> O1
    T3 --> O2

    style O2 fill:#ffeecc
```

**Complejidad:** 🟡 Media
- AD154 tiene solo 27% con FiscalBillNo
- Requiere lógica para transacciones sin factura fiscal

---

### C04: Validación SIAT

```mermaid
flowchart LR
    subgraph INPUT
        EXC[Excel Consolidado<br/>CUF, NIT, Factura]
    end

    subgraph SIAT["🏛️ SIAT (Manual)"]
        S1[Portal web SIAT]
        S2[Buscar por CUF]
        S3[Verificar estado]
    end

    subgraph OUTPUT
        O1[✅ Factura válida]
        O2[❌ Factura observada]
    end

    EXC -->|Manual| S1
    S1 --> S2
    S2 --> S3
    S3 --> O1
    S3 --> O2

    style SIAT fill:#e0e0e0
```

**Complejidad:** ❓ Desconocida
- No hay visibilidad de API SIAT
- Proceso 100% manual actualmente
- **Dependencia:** Disponibilidad API gobierno Bolivia

---

### C05: Validación Nacionalidad (Adriscan)

```mermaid
flowchart TB
    subgraph CHECK_IN
        CI1[Huésped llega]
        CI2[Front desk solicita ID]
    end

    subgraph ADRISCAN
        A1[Escanea documento]
        A2{¿Plantilla existe?}
        A3[OCR extrae datos]
        A4[❌ Falla lectura]
    end

    subgraph OPERA
        O1[Llena perfil automático]
        O2[Front desk llena manual]
        O3[⚠️ Errores de tipeo<br/>BO en vez de nacionalidad real]
    end

    CI1 --> CI2
    CI2 --> A1
    A1 --> A2
    A2 -->|Sí| A3
    A2 -->|No| A4
    A3 --> O1
    A4 --> O2
    O2 --> O3

    style A4 fill:#ffcccc
    style O3 fill:#ffcccc
```

**Complejidad:** 🔴 Muy Alta
- Depende de proveedor externo (Adriscan)
- Plantillas de documentos desactualizadas
- Errores humanos en entrada manual
- **Acción requerida:** Solicitar actualización a Adriscan

---

## 3. CLASIFICACIÓN DE COMPLEJIDAD

| Clasificación | Criterios | Conciliaciones |
|---------------|-----------|----------------|
| 🟢 **Simple** | Mismo formato, mismo identificador, lógica directa | C01 |
| 🟡 **Media** | Requiere transformación de datos | C03 |
| 🟠 **Alta** | Lógica de negocio compleja, múltiples condiciones | C02 |
| 🔴 **Muy Alta** | Excepciones frecuentes, juicio humano requerido | C02, C05 |
| ❓ **Desconocida** | Dependencia externa no mapeada | C04 |

---

## 4. QUICK WINS 🎯

| ID | Quick Win | Esfuerzo | Impacto | Prerequisitos |
|----|-----------|----------|---------|---------------|
| QW1 | Automatizar C01 (cruce P112-D110) | 2-4 hrs | Ahorra 30 min/mes | Script Python/SQL |
| QW2 | Normalizar formatos fecha en exports | 1-2 hrs | Elimina errores de cruce | Configuración Opera |
| QW3 | Trigger descarga mensual Opera | 4 hrs | Elimina paso manual | Acceso server Opera |
| QW4 | Template Excel estandarizado | 2 hrs | Reduce errores formato | Definición Paula |
| QW5 | Reporte D110 con TODOS los campos | ❓ | Potencial game-changer | Verificar en Opera |

---

## 5. DEPENDENCIAS CRÍTICAS

```mermaid
flowchart TD
    subgraph BLOQUEADORES
        B1[🔴 Adriscan no actualizado]
        B2[🔴 Sin API SIAT]
        B3[⚠️ D110 solo muestra parcial]
    end

    subgraph IMPACTO
        I1[C05 no automatizable]
        I2[C04 permanece manual]
        I3[C02 depende de data incompleta]
    end

    B1 --> I1
    B2 --> I2
    B3 --> I3
```

---

## 6. RESUMEN EJECUTIVO

| Métrica | Valor |
|---------|-------|
| **Total conciliaciones identificadas** | 5 |
| **Automatizables inmediatamente** | 1 (C01) |
| **Requieren desarrollo** | 2 (C02, C03) |
| **Dependencias externas** | 2 (C04-SIAT, C05-Adriscan) |
| **Tiempo manual actual estimado** | ~8-10 hrs/mes |
| **Tiempo potencial post-automatización** | ~1-2 hrs/mes |
| **ROI potencial** | 75-80% reducción tiempo |

---

*Generado por Agent 4: CONCILIATION_ANALYST*
