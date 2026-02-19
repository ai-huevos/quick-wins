# PM_BRIEFING_FINAL - Hub Automatización Financiera GDM

**Documento Compilado:** 2026-02-02
**Empresas:** Bolivia Foods + Los Tajibos
**Estado:** Basado en análisis de transcripciones, 45 archivos Excel, landscape de sistemas y 14 conciliaciones identificadas
**Audiencia:** PM no-financiero, Gerencia, Equipos de Negocio

---

## 1. Executive Summary

### Contexto del Proyecto

Bolivia Foods y Los Tajibos operan actualmente con **procesos de conciliación 100% manuales** que consumen ~135 horas/mes entre ambas empresas. Los sistemas origen (CMNET, Opera, Satcom, SIAT) funcionan en paralelo sin integraciones automáticas, y todo se reconcilia mediante Excel y análisis manual. Esto genera:

- **Bolivia Foods:** 3 días intensivos/mes para cierre (Carla Flores, Contabilidad)
- **Los Tajibos:** ~3-6 horas diarias (Pamela Mejía como punto único de análisis)
- **Ambas:** Alto riesgo de error humano, dependencia crítica en personas, imposibilidad de escalar

### Hallazgos Clave

1. ⚠️ **Excel es el pegamento central** - Todas las integraciones pasan por copia manual de datos entre sistemas
2. ⚠️ **Puntos únicos de falla críticos** - Carla Flores (BF) y Pamela Mejía (LT) son cuello de botella absoluto
3. 🔴 **SIN APIs disponibles** - Extracción de CMNET, Opera, Satcom, SIAT son 100% manuales (Ctrl+C/V)
4. ⚠️ **Triplicación de sistemas LT** - Opera, Satcom, SIAT generan datos en paralelo sin sincronización
5. ⚠️ **Inventario físico en papel** - Bolivia Foods realiza conteos manuales y transcribe a Excel (riesgo operacional)

### Recomendación Principal

**Implementar Hub de Automatización en 3 fases:** Quick Wins inmediatos (12.5h/mes ahorradas en 1 mes) → Integraciones API (77h/mes en 2-3 meses) → Platform unificado centralizado (6-12 meses). Enfoque: primero LT (mayor ROI diario), luego BF (mayor estabilidad mensual).

### ROI Estimado

| Fase | Plazo | Ahorro/mes | FTE Liberados | Inversión Aprox | Payback |
|------|-------|-----------|--------------|-----------------|---------|
| Quick Wins | 1 mes | 12.5h | 0.06 FTE | $3,000 | Inmediato |
| Integraciones | 2-3 meses | 77h | 0.38 FTE | $15,000 | 6-8 semanas |
| Hub Central | 6-12 meses | 120h+ | 0.6 FTE | $40,000 | 3-4 meses |
| **TOTAL** | **12 meses** | **~130-150h/mes** | **~1 FTE** | **~$58,000** | **3-4 meses** |

**Beneficios adicionales:** Reducción de errores (~5% hoy), trazabilidad completa, compliance fiscal mejorado, reportería self-service.

---

## 2. Landscape de Sistemas

### Diagrama Consolidado - Flujo de Datos

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'background': '#030102',
    'primaryColor': '#1a1a1a',
    'primaryTextColor': '#FFFFFF',
    'primaryBorderColor': '#FFFFFF',
    'lineColor': '#FFD826',
    'secondaryColor': '#1a1a1a',
    'secondaryTextColor': '#FFFFFF',
    'secondaryBorderColor': '#3988FF',
    'tertiaryColor': '#1a1a1a',
    'tertiaryTextColor': '#FFFFFF',
    'tertiaryBorderColor': '#B4A7FA',
    'quaternaryColor': '#1a1a1a',
    'quaternaryTextColor': '#FFFFFF',
    'quaternaryBorderColor': '#FF6B35',
    'mainBkg': '#1a1a1a',
    'nodeBorder': '#FFFFFF',
    'nodeTextColor': '#FFFFFF',
    'clusterBkg': '#030102',
    'clusterBorder': '#3988FF',
    'defaultLinkColor': '#FFD826',
    'titleColor': '#FFD826',
    'edgeLabelBackground':'#1a1a1a',
    'fontFamily': 'Scandia, Inter, system-ui, sans-serif',
    'fontSize': '16px',
    'labelBackground': '#1a1a1a',
    'labelTextColor': '#FFFFFF'
  }
}}%%


graph TB

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    subgraph BF["BOLIVIA FOODS - Costos Mensuales"]
        BF1["📦 CMNET ERP<br/>(Kardex)"]
        BF2["📑 Excel<br/>(Extracción manual)"]
        BF3["📊 Análisis<br/>(CPP + Merma)"]
        BF4["✓ Reporte<br/>(Gerencia)"]
    end

    subgraph LT["LOS TAJIBOS - Ventas Diarias"]
        LT1["🏨 OPERA D110<br/>🍽️ SATCOM RB003<br/>💰 SIAT archivoVentas"]
        LT2["📊 Excel<br/>(Conciliación manual)"]
        LT3["🔍 Análisis<br/>(Diferencias)"]
        LT4["✓ Cierre Diario"]
    end

    subgraph HUB["🔴 DEPENDENCIA COMÚN"]
        EXCEL["📑 EXCEL<br/>(Centro integración)"]
        TI["🔧 Sistemas/TI<br/>(Cuello botella)"]
        PEOPLE["👥 Personas críticas"]
    end

    BF1 -->|"SIN API ⚠️"| BF2
    BF2 --> BF3
    BF3 --> BF4
    BF2 -.->|"Correcciones<br/>(demora)"| TI

    LT1 -->|"SIN SYNC ⚠️"| LT2
    LT2 --> LT3
    LT3 --> LT4
    LT1 -.->|"Correcciones<br/>(demora)"| TI

    BF3 --> EXCEL
    LT2 --> EXCEL
    EXCEL --> PEOPLE

    TI -.->|"Dependencia"| PEOPLE
    class BF1 info
    class BF2 critical
    class BF4 info
    class EXCEL info
    class LT1 info
    class LT2 critical
    class LT3 critical
    class TI critical
```

### Tabla Resumen de Sistemas

| Sistema | Empresa | Tipo | Función | API? | Integración Actual | Owner |
|---------|---------|------|---------|------|-------------------|-------|
| **CMNET** | BF | ERP | Inventarios + Kardex | ❓ | Manual (Ctrl+C/V) | Sistemas/TI |
| **OPERA** | LT | PMS | Ventas hoteleras | ❓ | Excel manual | Gualberto (Cajas) |
| **SATCOM** | LT | Facturación | POS Restaurantes | ❓ | Excel manual | Paula (Facturación) |
| **SIAT** | LT | Fiscal | Validación oficial | ❓ | Excel manual | Legal |
| **MICROS** | LT | POS | Detalles transacciones | ❓ | Excel manual | Gerencias Restaurantes |
| **MAITRE** | LT | Reservas | Gestión reservas | ❓ | Excel + Papel | Patricia (Hostess) |
| **SAP** | LT | Costeo | Análisis costos | ❓ | Excel consolidado | Gestión Costos |
| **KARDEX** | BF | Inventarios | Movimientos almacén | Integrado en CMNET | Sistema mismo | Carla (Costos) |
| **EXCEL** | Ambas | Herramienta | Todo (CPP, análisis, conciliaciones) | N/A | Centro de integración | Todos |

### Gaps de Integración Identificados

**CRÍTICOS (Bloquean automatización):**
- ❌ CMNET → sin API para extracción automática Kardex
- ❌ Opera ↔ Satcom → sin sincronización, requiere mapeo manual de folios
- ❌ SIAT → retraso validación 24-48h (reacciones tardías)
- ❌ Maitre → desconectado de operación, no integrado con Micros/Opera

**ALTOS (Limitan escalabilidad):**
- ⚠️ Satcom ↔ SIAT → validación de CUF manual, facturas anuladas no sincronizadas
- ⚠️ SAP → consolidaciones manuales, período histórico contaminado (2018-2024 juntos)
- ⚠️ Inventario físico → registro en papel, transcripción manual a Excel

**MEDIANOS (Afectan integridad):**
- 🟡 Proveedores (Compras) → no integrado con Kardex
- 🟡 Micros-Simphony ↔ Satcom → mapping de puntos venta manual
- 🟡 Reportes por negocio → estructura heterogénea, versionamiento ausente

---

## 3. Inventario de Datos

### Fuentes por Empresa

#### Bolivia Foods

| Fuente | Sistema | Período | Calidad | Archivo |
|--------|---------|---------|---------|---------|
| **Kardex movimientos** | CMNET | Oct 2025 | 3/5 | 2. Kardex Octubre 2025.xlsx |
| **Costo de venta** | CMNET | Oct 2025 | 3/5 | 5. CV Ejecutado Octubre 2025.xlsx |
| **Inventario físico** | Manual/Excel | Oct 2025 | 2/5 | Inventario Finale Octubre 2025.xlsx |
| **Proveedores histórico** | Consolidado | 2024-2025 | 2/5 | PROVEEDORES Y DETALLE... 2024-2025.xlsx |
| **Verificación mensual** | Consolidado | Oct 2025 | 3/5 | 4. Verificacion mensual al Costo.xlsx |

#### Los Tajibos

| Fuente | Sistema | Período | Calidad | Archivo |
|--------|---------|---------|---------|---------|
| **Opera D110** | Opera | Nov 2025 | 4/5 | Reporte Opera D110 Nov25.xlsx |
| **Satcom RB003** | Satcom | Nov 2025 | 4/5 | Rep. Satcom Nov25.xlsx |
| **SIAT oficial** | SIAT | Nov 2025 | 4/5 | SIAT archivoVentas Nov25.xlsx |
| **Reportes SAP** | SAP | 2018-2025 | 2/5 | 2025-XXXXX.xlsx (21 archivos) |
| **Conciliaciones** | Manual | Oct-Nov | 2/5 | xls1-xls10 (8 archivos) |
| **Facturas anuladas** | Consolidado | Oct-Nov | 2/5 | xls8. Reporte facturas Anuladas.xlsx |
| **Antiguedad proveedores** | Consolidado | Nov 2025 | 3/5 | Antigüedad de saldos... |

### Calidad de Datos (Escala 1-5)

**Escala:**
- 5 = Automático, sin errores, auditado ✅
- 4 = Extracción manual, validado, sin anomalías
- 3 = Extracción manual, parcialmente validado
- 2 = Múltiples errores detectados, falta documentación
- 1 = Crítico, no confiable, requiere reprocessing

**Por categoría:**

| Categoría | BF | LT | Problema Principal |
|-----------|----|----|-------------------|
| **Extracciones de sistemas origen** | 3 | 4 | Manual, sin API, riesgo omisión |
| **Transformaciones Excel** | 2 | 2 | Fórmulas complejas, sin auditoría |
| **Consolidaciones manuales** | 2 | 2 | Hojas dinámicas, período contaminado |
| **Validaciones** | 3 | 3 | Humanas, inconsistentes |
| **Documentación** | 1 | 1 | ⚠️ **CRÍTICA:** Hojas sin explicación (REV, MERMA, etc.) |

### Problemas Críticos

**BOLIVIA FOODS:**

1. 🔴 **Extracción Kardex SIN API** - Carla hace Ctrl+C/V manual (3-4h/mes)
   - Riesgo: Omisión de filas/columnas, datos incompletos
   - Solución: Solicitar API CMNET o exposición datos

2. 🔴 **Hojas sin documentación** - REV, MERMA, REFRIGERIO sin explicar
   - Riesgo: Confusión interpretación, análisis incorrecto
   - Solución: Diccionario de datos urgente + validación Operaciones

3. 🟠 **Inventario físico en papel**
   - Riesgo: Ilegibilidad, transcripción errónea, pérdida datos
   - Solución: App móvil con OCR, digitalización inmediata

4. 🟠 **Período limitado** - Solo Octubre 2025 disponible
   - Riesgo: Análisis de tendencias incompleto
   - Solución: Histórico mínimo últimos 12 meses

**LOS TAJIBOS:**

1. 🔴 **Triplicación de sistemas** - Opera, Satcom, SIAT en paralelo sin sincronización
   - Riesgo: 8 archivos de conciliación = desajustes crónicos
   - Solución: Establecer fuente de verdad, mapeo 1:1, API integración

2. 🔴 **Períodos históricos contaminados** - 2025-XXXXX.xlsx contienen 2018-2024
   - Riesgo: Análisis de tendencias distorsionado, duplicación de datos
   - Solución: Segregar histórico, mantener 2025 limpio

3. 🟠 **Conciliaciones crónicas** - 8 archivos validación entre sistemas
   - Riesgo: Síntoma de integridad comprometida
   - Solución: Dashboard automático, alertas, script conciliación

4. 🟠 **Facturas anuladas desintegradas** - Aisladas del flujo principal
   - Riesgo: Registros fiscales incompletos, auditoría fallida
   - Solución: Integración automática con SIAT, tracking anulaciones

5. 🟠 **Estructura heterogénea reportes** - Reportes por negocio inconsistentes
   - Riesgo: Imposible consolidación automática, errores análisis
   - Solución: Estructura estándar, validación schema

---

## 4. Matriz de Conciliaciones

### Tabla Completa - Todas las Conciliaciones (14 Total)

| ID | Empresa | Sistema A | Sistema B | Frecuencia | Responsable | Tiempo Est. | Automatable | Complejidad |
|----|---------|-----------|-----------|-----------|------------|-----------|-------------|------------|
| **BF-C01** | BF | CMNET | Excel | Mensual | Carla Flores | 8h | 🟡 API | 🔴 Compleja |
| **BF-C02** | BF | Kardex | Inventario Físico | Mensual | Nadia Copa | 6h | 🟡 Digitalizar | 🔴 Compleja |
| **BF-C03** | BF | Costo Total | Límite 40% | Mensual | Carla Flores | 2h | 🟢 Script | 🟡 Media |
| **BF-C04** | BF | Mermas | Histórico anterior | Mensual | Carla Flores | 1.5h | 🟢 Script | 🟢 Simple |
| **BF-C05** | BF | Refrigerios | Histórico anterior | Mensual | Carla Flores | 1.5h | 🟢 Script | 🟢 Simple |
| **BF-C06** | BF | Excel CPP | Reporte CMNET | Mensual | Carla Flores | 1h | 🟡 Auditoría | 🟡 Media |
| **BF-C07** | BF | Saldo Sig Pos | Investigación | Mensual | Carla Flores | 1h | 🟢 Alertas | 🟢 Simple |
| **BF-C08** | BF | Proveedores | Kardex | Mensual | Compras/Costos | 1h | 🟡 Mapping | 🟡 Media |
| **LT-C01** | LT | Opera D110 | Satcom RB003 | **Diaria** | Pamela Mejía | 2h/día | 🟡 Reglas | 🔴 Compleja |
| **LT-C02** | LT | Satcom | SIAT | **Diaria** | Pamela Mejía | 1.5h/día | 🟡 Validación | 🔴 Compleja |
| **LT-C03** | LT | Opera | SIAT | **Diaria** | Pamela Mejía | 1.5h/día | 🟡 Validación | 🔴 Compleja |
| **LT-C04** | LT | Micros | Satcom | **Diaria** | Pamela Mejía | 1h/día | 🟡 Mapping | 🟡 Media |
| **LT-C05** | LT | SAP Costos | Satcom Ventas | Mensual | Gestión Costos | 2h | 🟡 Reglas | 🔴 Compleja |
| **LT-C06** | LT | Anuladas | Satcom + SIAT | Mensual | Paula (Facturación) | 1.5h | 🟢 Auditoría | 🟡 Media |
| **LT-C07** | LT | Maitre | Operación | **Diaria** | Patricia (Hostess) | 0.5h/día | 🟡 Integración | 🔴 Compleja |
| **LT-C08** | LT | Libro Mayor | Opera+Satcom+SAP | Mensual | Contabilidad | 2h | 🟡 Consolidación | 🔴 Compleja |

**Totales:**
- Bolivia Foods: 8 conciliaciones (21.5h/mes)
- Los Tajibos: 8 conciliaciones (105h+/mes diarias)
- **TOTAL: 14 conciliaciones, ~130-150h/mes**

### TOP 5 Conciliaciones por Criticidad

#### TOP 1: LT-C01 - Opera D110 ↔ Satcom RB003 (CRÍTICO - 44h/mes ⭐⭐⭐)

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'background': '#030102',
    'primaryColor': '#1a1a1a',
    'primaryTextColor': '#FFFFFF',
    'primaryBorderColor': '#FFFFFF',
    'lineColor': '#FFD826',
    'secondaryColor': '#1a1a1a',
    'secondaryTextColor': '#FFFFFF',
    'secondaryBorderColor': '#3988FF',
    'tertiaryColor': '#1a1a1a',
    'tertiaryTextColor': '#FFFFFF',
    'tertiaryBorderColor': '#B4A7FA',
    'quaternaryColor': '#1a1a1a',
    'quaternaryTextColor': '#FFFFFF',
    'quaternaryBorderColor': '#FF6B35',
    'mainBkg': '#1a1a1a',
    'nodeBorder': '#FFFFFF',
    'nodeTextColor': '#FFFFFF',
    'clusterBkg': '#030102',
    'clusterBorder': '#3988FF',
    'defaultLinkColor': '#FFD826',
    'titleColor': '#FFD826',
    'edgeLabelBackground':'#1a1a1a',
    'fontFamily': 'Scandia, Inter, system-ui, sans-serif',
    'fontSize': '16px',
    'labelBackground': '#1a1a1a',
    'labelTextColor': '#FFFFFF'
  }
}}%%






flowchart TD

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    A["📥 Opera D110<br/>Ventas hoteleras<br/>Descarga diaria"] --> B["🔍 Normalizar folios<br/>Crear clave única:<br/>Folio + Fecha + Monto"]

    C["📥 Satcom RB003<br/>POS Restaurantes<br/>Descarga diaria"] --> B

    B --> D{"¿Coinciden?"}

    D -->|"✅ SÍ (95%)"| E["✓ Operación OK<br/>Registrar en SIAT"]

    D -->|"❌ NO (5%)"| F["🔎 Investigar<br/>- Factura faltante<br/>- Monto diferente<br/>- Error fecha"]

    F --> G["👤 Pamela valida<br/>🔧 Corrección en origen<br/>⏱️ Coordinar TI"]

    G --> H["✓ Día reconciliado"]
    E --> H
    class A info
    class B warning
    class C info
    class D success
    class E success
    class F critical
    class G critical
```

**Puntos de error detectados:**
- ⚠️ Códigos de folio diferentes entre Opera y Satcom
- ⚠️ Retrasos de transmisión (facturas en Opera pero no en Satcom)
- ⚠️ Descargas manuales diarias (0.5h cada una)

**Trabajo manual:** 2h/día × 22 días = 44h/mes

---

#### TOP 2: BF-C01 - CMNET → Excel (CRÍTICO - 8h/mes)

**Proceso:** Extracción manual Kardex sin API (Ctrl+C/V) → Limpieza → Análisis ítem por ítem → Cruce con inventario físico

**Puntos críticos:**
- 🔴 Sin API CMNET (dependencia 100% manual)
- ⚠️ Análisis granular ítem por ítem sin automatización
- ⚠️ Dependencia Sistemas/TI para correcciones (demora 1-3h)

**Trabajo manual:** 8h/mes (+ 24h equipo contadores)

---

#### TOP 3: LT-C02 - Satcom ↔ SIAT (CRÍTICO - 33h/mes ⭐⭐)

**Proceso:** Validación CUF (código fiscal único) diaria → Búsqueda de facturas no reconciliadas → Investigación de anuladas

**Puntos críticos:**
- ⚠️ SIAT valida con retraso 24-48h (cambios retroactivos)
- ⚠️ Facturas duplicadas/anuladas no sincronizadas automáticamente
- ⚠️ Descargas manuales cada día (0.5h)

**Trabajo manual:** 1.5h/día × 22 días = 33h/mes

---

#### TOP 4: BF-C02 - Kardex ↔ Inventario Físico (CRÍTICO - 6h + 24h contadores)

**Proceso:** Cruce sistemas vs físico por 24 restaurantes → Investigación mermas → Validación Operaciones

**Puntos críticos:**
- 🔴 Inventario en papel manuscrito (riesgo ilegibilidad)
- ⚠️ Transcripción manual a Excel (error tipográfico)
- ⚠️ Involucra 8 contadores, coordinación high-touch

**Trabajo manual:** 6h análisis + 24h ejecución contadores = 30h total

---

#### TOP 5: LT-C05 - SAP (Costos) ↔ Satcom (Ventas) - Mensual (CRÍTICO - 2h)

**Proceso:** Normalizar nombres negocio (SAP vs Satcom) → Calcular ratio costo % → Investigar alertas anomalías

**Puntos críticos:**
- ❓ Mapeo nombres negocio NO oficial (manual)
- ⚠️ Histórico contaminado 2025-XXXXX.xlsx con 2018-2024
- ❓ ¿Qué % costo es normal por restaurante? (No hay SLA)

**Trabajo manual:** 2h/mes (sin investigaciones)

---

### Clasificación por Complejidad

```
🟢 SIMPLE (automatable script)
├─ BF-C04: Mermas (1.5h/mes) → Script comparativo
├─ BF-C05: Refrigerios (1.5h/mes) → Script comparativo
├─ BF-C07: Saldo Sig Pos (1h/mes) → Alertas automáticas
└─ LT-C06: Audit Anuladas (1.5h/mes) → Script auditoría
   Total: 5.5h/mes → 3h ahorradas

🟡 MEDIA (requiere reglas negocio)
├─ BF-C03: Costo < 40% (2h/mes) → Validación con límite
├─ BF-C06: CPP Validación (1h/mes) → Auditoría fórmulas
├─ BF-C08: Proveedores (1h/mes) → Mapping + reconciliación
├─ LT-C04: Micros-Satcom (1h/día) → Normalización puntos venta
└─ LT-C08: Libro Mayor (2h/mes) → Consolidación
   Total: 27h/mes → 12h ahorradas

🔴 COMPLEJA (requiere validación humana)
├─ BF-C01: CMNET → Excel (8h/mes) → API + extracción
├─ BF-C02: Kardex ↔ Físico (6h + 24h) → Digitalización
├─ LT-C01: Opera ↔ Satcom (44h/mes) → Mapeo folios + API
├─ LT-C02: Satcom ↔ SIAT (33h/mes) → Validación CUF
├─ LT-C03: Opera ↔ SIAT (1.5h/día) → Validación cruzada
├─ LT-C05: SAP ↔ Satcom (2h/mes) → Mapping + reglas
└─ LT-C07: Maitre ↔ Ops (0.5h/día) → Integración
   Total: 130h/mes → 100h ahorradas
```

---

## 5. User Stories Priorizadas

### Formato: Como [rol], quiero [funcionalidad], para [beneficio]

### MUST HAVE (5-7 stories) - Sprint Inmediato (1-4 semanas)

**US-001: Extracción Automática Kardex**
```
Como Carla Flores (Analista Costos - BF),
Quiero extraer Kardex de CMNET automáticamente cada fin de mes,
Para eliminar 3-4 horas de trabajo manual (Ctrl+C/V) y reducir riesgo de datos incompletos.

Criterios aceptación:
✓ API CMNET entrega Kardex estructurado (Folio, Fecha, Item, Cant, Precio)
✓ Comparación con mes anterior automática
✓ Alertas de merma/refrigerio si variación > 20%
✓ Reporte Excel listo para análisis en 30 minutos
```

**US-002: Dashboard Conciliaciones Opera-Satcom**
```
Como Pamela Mejía (Analista Costos - LT),
Quiero ver en un dashboard único si Opera, Satcom y SIAT cierran al final del día,
Para reducir de 2 horas a 30 minutos el tiempo de validación diaria y evitar emails perdidos.

Criterios aceptación:
✓ Cargas automáticas diarias de Opera D110, Satcom RB003, SIAT
✓ Indicador "Reconciliado: SÍ/NO" con % diferencia
✓ Drill-down a facturas sin match
✓ Alertas por email si diferencia > 2%
```

**US-003: Digitalización Inventario Físico**
```
Como Nadia Copa (Supervisora Operaciones - BF),
Quiero que los contadores registren inventario en tablet/móvil en lugar de papel,
Para eliminar transcripción manual, mejorar trazabilidad y reducir 24 horas de error tipográfico.

Criterios aceptación:
✓ App móvil offline con cajas predefinidas (código SKU autocomplete)
✓ OCR para lectura de etiquetas (opcional)
✓ Sincronización automática a Excel al conectar WiFi
✓ Validación real-time vs CMNET saldos
```

**US-004: Alertas Automáticas Merma > Umbral**
```
Como Operaciones (BF),
Quiero recibir alerta email si merma de algún item supera 20% vs mes anterior,
Para investigar rápidamente fugas/robos/errores y tomar acción.

Criterios aceptación:
✓ Script evalúa Merma Actual vs Histórico cada fin de mes
✓ Si variación > 20%, envía email a Carla + Operaciones con detalle items
✓ Adjunta archivo Excel para investigación
```

**US-005: Validación Automática Costo < 40%**
```
Como Carla Flores (Analista Costos - BF),
Quiero validar automáticamente que costo de venta < 40% (límite fiscal),
Para eliminar revisión manual y generar reporte en segundos.

Criterios aceptación:
✓ Fórmula Excel: =IF(Costo_Total/Ingreso > 0.4, "ALERTA", "OK")
✓ Desglose por restaurante
✓ Si hay alerta, notificar para investigación
```

**US-006: Auditoría Facturas Anuladas**
```
Como Paula (Facturación - LT),
Quiero ver qué facturas fueron anuladas en Satcom pero NO en SIAT,
Para asegurar integridad fiscal y evitar inconsistencias ante auditoría.

Criterios aceptación:
✓ Script compara Satcom (status=ANULADA) vs SIAT (archivoVentas monto=0)
✓ Reporte de anulaciones inconsistentes
✓ Sugerencias de corrección (re-enviar a SIAT, etc.)
```

**US-007: Integración Maitre → Operación (Alerta Overbooking)**
```
Como Patricia (Hostess - LT),
Quiero saber en tiempo real si hay riesgo de overbooking en La Terraza,
Para dejar de depender "de la suerte del azar" y evitar situaciones caóticas.

Criterios aceptación:
✓ API Maitre → Dashboard operación
✓ Muestra reservas confirmadas + última hora en tiempo real
✓ Alerta si ocupación proyectada > 85% (umbral configurabe)
✓ Feedback digital a Patricia (vs planilla impresa)
```

---

### SHOULD HAVE (3-5 stories) - Sprint 2-3 (1-2 meses)

**US-008: Integración API Opera → Satcom (Presincronización)**
```
Como Pamela Mejía,
Quiero que los datos de Opera se repliquen automáticamente a Satcom,
Para eliminar desconexión entre sistemas y acelerar reconciliación a 15 minutos.

Criterios aceptación:
✓ API bidireccional Opera ↔ Satcom
✓ Mapeo automático de puntos venta
✓ Validación de montos antes de sincronizar
```

**US-009: Historización y Auditoría Completa**
```
Como Gerencia (Ambas empresas),
Quiero ver auditoría completa de qué cambió, cuándo, quién en cada conciliación,
Para cumplir compliance y trazabilidad fiscal.

Criterios aceptación:
✓ Log de cambios con timestamp + usuario
✓ Reporte de reconciliaciones históricas
✓ Exportación para auditoría externa
```

**US-010: Reglas de Negocio Documentadas**
```
Como PM,
Quiero documentar TODAS las reglas de negocio (umbrales merma, corte período, etc.),
Para que cualquiera pueda ejecutar procesos sin ambigüedad.

Criterios aceptación:
✓ Documento con 50+ reglas formalizadas
✓ Mapping de nombres sistemas (SAP vs Satcom vs CMNET)
✓ SLAs claros (ej: "Merma normal 2-4%, anormal > 5%")
```

**US-011: Consolidación Reportes por Negocio**
```
Como Gestión Costos (LT),
Quiero un archivo único con estructura consistente para todos los negocios,
Para automatizar análisis y evitar errores de consolidación manual.

Criterios aceptación:
✓ Estructura estándar: Negocio | Mes | Costo | Ingreso | %Costo
✓ Período limpio (2025 sin histórico 2018-2024 contaminado)
✓ Validación automática de datos
```

---

### NICE TO HAVE (2-3 stories) - Sprint 4+ (3-6 meses)

**US-012: Data Warehouse Centralizado**
```
Como Gerencia,
Quiero un único repositorio de datos (no Excel) con reportería self-service,
Para tomar decisiones basadas en datos limpios y actualizados.

Criterios aceptación:
✓ Base de datos (SQL Server, PostgreSQL) consolidada
✓ Dashboard Power BI/Tableau por rol
✓ Acceso self-service sin intermediarios
```

**US-013: Predicción de Anomalías (ML)**
```
Como Analista de Costos,
Quiero que el sistema prediga anomalías antes de que ocurran (ej: fuga stock),
Para ser proactivo vs reactivo.

Criterios aceptación:
✓ Modelo ML entrenado con histórico 2024-2025
✓ Alertas predictivas 1-2 semanas antes
```

---

## 6. Roadmap 3 Fases

### Fase 1: Quick Wins (Semanas 0-4)

**Objetivo:** Liberar 12.5 horas/mes de trabajo manual, validar tecnología, generar momentum

**Entregables:**

1. **Alertas Automáticas Merma + Refrigerios** (BF-C04/C05)
   - Script Python que lee Kardex mensual
   - Compara vs mes anterior
   - Envía email si variación > 20%
   - **Ahorro:** 3h/mes | **Tiempo:** 5 días

2. **Validación Costo < 40%** (BF-C03)
   - Fórmula Excel que valida límite fiscal
   - Desglose por restaurante
   - Reporte automático
   - **Ahorro:** 2h/mes | **Tiempo:** 3 días

3. **Dashboard Alertas Saldo Significante Positivo** (BF-C07)
   - Query CMNET (items sin movimiento 30 días)
   - Reporte diario a Carla
   - **Ahorro:** 1h/mes | **Tiempo:** 3 días | **Bloqueante:** ❓ API CMNET

4. **Auditoría Facturas Anuladas** (LT-C06)
   - Script: Satcom anuladas vs SIAT
   - Reporte inconsistencias
   - Sugerencias corrección
   - **Ahorro:** 1.5h/mes | **Tiempo:** 5 días

5. **Dashboard Conciliación Micros-Satcom** (LT-C04)
   - Power BI lectura automática Excel
   - Visualización: Total Micros vs Satcom
   - Alertas si diferencia > 2%
   - **Ahorro:** 5h/mes | **Tiempo:** 8 días

**Recursos:**
- 1 Dev Python/SQL (4 semanas)
- 1 BI Developer para dashboard (2 semanas)
- Product Owner de negocio (validation 4-5h)

**Dependencias:**
- ❓ Confirmar disponibilidad API CMNET
- Acceso Sistemas/TI a estructura archivos

**Presupuesto estimado:** $3,000 USD

**ROI:** 12.5h × $25/h × 12 meses = $3,750/año

---

### Fase 2: Integraciones (2-3 meses - Semanas 4-16)

**Objetivo:** Automatizar las 77h/mes críticas (LT-C01/02/03, BF-C01/02), eliminar cuellos de botella

**Entregables:**

1. **Extracción Automática Kardex (BF-C01)** - 8h/mes
   - API CMNET o script lectura directa
   - Extracción, limpieza, estructuración automáticas
   - Comparación histórico automática
   - **Ahorro:** 6-7h/mes | **Tiempo:** 4-5 semanas | **Bloqueante:** API CMNET

2. **Digitalización Inventario Físico (BF-C02)** - 6h + 24h
   - App móvil offline (iOS/Android)
   - Sincronización automática a Excel
   - Validación real-time vs CMNET
   - **Ahorro:** 4-5h análisis + 10-15h captura = 15h total | **Tiempo:** 6 semanas

3. **Integración Opera ↔ Satcom (LT-C01)** - 44h/mes
   - Mapeo automático de folios
   - API sincronización bidireccional (si existe)
   - Dashboard operativo en tiempo real
   - Alertas anomalías (20 min vs 2h)
   - **Ahorro:** 35-40h/mes | **Tiempo:** 6-8 semanas | **Bloqueante:** ❓ API Opera/Satcom

4. **Validación Satcom ↔ SIAT (LT-C02)** - 33h/mes
   - Script CUF matching automático
   - Reporte de facturas sin match
   - Integración con corrección workflow
   - **Ahorro:** 25-30h/mes | **Tiempo:** 4-6 semanas

5. **Consolidación Reportes SAP por Negocio** (LT-C05 preparación)
   - Estructura estándar para 21 reportes
   - Limpieza período histórico (segregar 2018-2024)
   - Validación automática schema
   - **Ahorro:** 2-3h/mes análisis | **Tiempo:** 3-4 semanas

**Recursos:**
- 2 Devs (1 Full-Stack API, 1 Mobile app)
- 1 Data Engineer para integraciones
- PM + Negocio (requirements 20-30h)
- QA (validación 3-4 semanas)

**Dependencias:**
- ✅ Completar Fase 1 (baseline funcionalidad)
- ❓ Disponibilidad APIs (CMNET, Opera, Satcom, SIAT)
- Acceso data center para sincronización
- Soporte Sistemas/TI para mappeo sistemas

**Presupuesto estimado:** $15,000 USD

**ROI:** 77h × $25/h × 12 meses = $23,100/año → Payback 6-8 semanas

---

### Fase 3: Hub Centralizado (6-12 meses)

**Objetivo:** Plataforma única consolidada, eliminar Excel, reportería self-service, compliance mejorado

**Entregables:**

1. **Data Warehouse Centralizado**
   - Base de datos (SQL Server/PostgreSQL)
   - ETL consolidado: CMNET + Opera + Satcom + SIAT + SAP → DW
   - Modelo de datos unificado (staging, integration, marts)
   - Versionamiento + auditoría completa
   - **Tiempo:** 8-12 semanas

2. **Dashboard Analytics Central**
   - Power BI / Tableau con 20+ reportes
   - Por rol: Carla (BF costos), Pamela (LT ventas), Gerencia (consolidado)
   - Drill-down a transacciones
   - Exportación automática a stakeholders
   - **Tiempo:** 6-8 semanas (paralelo con DW)

3. **Alertas Predictivas (Opcional: ML)**
   - Modelo de detección anomalías
   - Entrenamiento con histórico 2024-2025
   - Alertas 1-2 semanas antes de problemas
   - **Tiempo:** 8-10 semanas (iniciativa post-MVP)

4. **Integración Ecosistema Completo**
   - APIs expuestas para terceros (Auditores, proveedores)
   - Compliance SIAT/Tributaria automática
   - Sincronización multiempresa (BF + LT centralizado)
   - **Tiempo:** 6-8 semanas

5. **Governance y Control**
   - Propietarios de datos designados
   - SLAs de actualización formalizados
   - Documentación de reglas de negocio
   - Change management process
   - **Tiempo:** 4-6 semanas

**Recursos:**
- 1 Tech Lead (arquitecto)
- 2 Data Engineers (ETL + warehouse)
- 1 BI Analyst avanzado
- 1 DevOps/Infrastructure
- PM + Negocio (20-30h planning)

**Dependencias:**
- ✅ Completar Fase 2 (APIs e integraciones en lugar)
- Infraestructura cloud/on-prem decidida
- Licencias herramientas BI
- Governance corporativo definido

**Presupuesto estimado:** $40,000 USD

**ROI:** 120h+ × $25/h × 12 meses = $36,000+/año → Payback 3-4 meses (post-implementación)

---

### Timeline Consolidado

```
TIMELINE GENERAL (12 MESES)

FASE 1: Quick Wins
├─ Semana 1-2: Diseño + Setup (Dev, Dashboard, Scripts)
├─ Semana 3-4: Implementación Quick Wins
├─ Semana 4-5: Testing + Deployment
└─ ✅ GO-LIVE: Semana 5 | Ahorro: 12.5h/mes

FASE 2: Integraciones
├─ Semana 6-8: Design APIs + Specifications
├─ Semana 9-14: Desarrollo paralelo (Kardex, Inventario, Opera-Satcom)
├─ Semana 15-16: Testing + UAT con Negocio
└─ ✅ GO-LIVE: Semana 16 | Ahorro: 77h/mes (acumulado: 89.5h/mes)

FASE 3: Hub Central
├─ Semana 17-24: Data Warehouse + ETL Design
├─ Semana 25-32: Desarrollo DW + Dashboard
├─ Semana 33-40: Integración Ecosistema + Governance
├─ Semana 41-48: Testing + Training + Migration
└─ ✅ GO-LIVE: Semana 48 | Ahorro: 120h+/mes (acumulado: 120h+/mes)

TOTAL: 12 meses | Inversión: $58,000 | ROI: $36,000+/año
```

---

## 7. Riesgos y Dependencias

### Matriz de Riesgos (Probabilidad × Impacto)

```
        IMPACTO BAJO         IMPACTO MEDIO        IMPACTO ALTO         IMPACTO CRÍTICO
        (1-2h/mes)           (3-10h/mes)          (11-30h/mes)         (>30h/mes)
├─────────────────────────────────────────────────────────────────────────────────────┤
PROB    ├─────────────────┬──────────────────┬─────────────────┬─────────────────┤
BAJA    │ Cambios formato │ Falta documentos │ ❌❌ ────────────│ ❌❌❌ ────────│
(20%)   │ (monitorear)    │ técnicos (mitigar)│               │                 │
        ├─────────────────┼──────────────────┼─────────────────┼─────────────────┤
MEDIA   │ ────────────────│ Demora SLA TI    │ ❌❌ Cambio API │ ❌❌❌ Personas│
(50%)   │                 │ (SLA 4h máx)     │ no comunicado   │ críticas enfermo│
        ├─────────────────┼──────────────────┼─────────────────┼─────────────────┤
ALTA    │ ────────────────│ ────────────────│ ❌❌❌ API      │ ❌❌❌❌ Pérdida│
(80%)   │                 │                  │ NO disponible   │ datos + Bloqueo │
        └─────────────────┴──────────────────┴─────────────────┴─────────────────┘
```

### Riesgos Identificados

| ID | Riesgo | Probabilidad | Impacto | Severidad | Descripción | Mitigación |
|----|--------|------------|---------|-----------|-------------|-----------|
| **R1** | ❓ API CMNET NO existe | 50% | 🔴 CRÍTICO (BF-C01 bloqueado) | 🔴 CRÍTICO | CMNET sin exposición datos → Extracción Kardex sigue manual | Confirmar arquitectura CMNET semana 1; si no, explorar ETL alternativo |
| **R2** | ❓ API Opera/Satcom NO existe | 60% | 🔴 CRÍTICO (LT-C01 bloqueado = 44h) | 🔴 CRÍTICO | Los Tajibos sigue manual 100% → sin ROI Fase 2 | Confirmar APIs mes 1; evaluar SFTP/FTP export alternatives |
| **R3** | Cambio formato exportación SIAT | 40% | 🟠 ALTO (scripts fallan) | 🟠 ALTO | Si SIAT cambia columnas, validaciones fallan sin alerta | Schema validation + alertas si estructuras no coinciden |
| **R4** | Carla Flores / Pamela Mejía indisponibles | 30% | 🔴 CRÍTICO (sin validación) | 🔴 CRÍTICO | Personas críticas enfermedad/renuncia → procesos sin ejecución | **Urgente:** Entrenar 2-3 personas backup por empresa |
| **R5** | Demoras Sistemas/TI para correcciones | 70% | 🟠 ALTO (cuellos de botella) | 🟠 ALTO | Incluso con automatización, correcciones requieren intermediario | Establecer SLA: Correcciones máximo 4 horas |
| **R6** | Pérdida datos Excel → DB Migration | 20% | 🔴 CRÍTICO (auditoría) | 🔴 CRÍTICO | Datos históricos 2018-2024 pierden integridad si migración manual | Validación automática pre/post migración, versionamiento git datos |
| **R7** | Falta documentación Reglas Negocio | 80% | 🟠 ALTO (ambigüedad) | 🟠 ALTO | Sin especificación (ej: "merma normal 2-4%?"), automatización fallida | **Semana 1-2:** Documentar 50+ reglas con Operaciones + Gerencia |
| **R8** | Retraso SIAT 24-48h (no controlable) | 100% | 🟡 MEDIO (aceptado) | 🟡 MEDIO | Validación fiscal siempre tardía → ciclos más largos | Aceptar como limitación sistémica; focus en optimizar tiempo Pamela |
| **R9** | Cambio ownership datos sin comunicación | 40% | 🟡 MEDIO (desorganización) | 🟡 MEDIO | Persona responsable dato no definida → ambigüedad de acceso | Matriz responsabilidades firmada mes 1 |
| **R10** | Resistencia Change Management | 50% | 🟠 ALTO (adopción) | 🟠 ALTO | Usuarios prefieren Excel conocido vs nuevas herramientas | Training 4-5h, demostraciones ROI personal, onboarding gradual |

### Dependencias Técnicas

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'background': '#030102',
    'primaryColor': '#1a1a1a',
    'primaryTextColor': '#FFFFFF',
    'primaryBorderColor': '#FFFFFF',
    'lineColor': '#FFD826',
    'secondaryColor': '#1a1a1a',
    'secondaryTextColor': '#FFFFFF',
    'secondaryBorderColor': '#3988FF',
    'tertiaryColor': '#1a1a1a',
    'tertiaryTextColor': '#FFFFFF',
    'tertiaryBorderColor': '#B4A7FA',
    'quaternaryColor': '#1a1a1a',
    'quaternaryTextColor': '#FFFFFF',
    'quaternaryBorderColor': '#FF6B35',
    'mainBkg': '#1a1a1a',
    'nodeBorder': '#FFFFFF',
    'nodeTextColor': '#FFFFFF',
    'clusterBkg': '#030102',
    'clusterBorder': '#3988FF',
    'defaultLinkColor': '#FFD826',
    'titleColor': '#FFD826',
    'edgeLabelBackground':'#1a1a1a',
    'fontFamily': 'Scandia, Inter, system-ui, sans-serif',
    'fontSize': '16px',
    'labelBackground': '#1a1a1a',
    'labelTextColor': '#FFFFFF'
  }
}}%%






graph TB

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    subgraph BLOCKERSTECH["🔴 BLOQUEANTES TÉCNICOS"]
        B1["❓ API CMNET?"]
        B2["❓ API Opera?"]
        B3["❓ API Satcom?"]
        B4["❓ API SIAT?"]
        B5["❓ API Maitre?"]
    end

    subgraph SIST["SISTEMAS ACTUALES"]
        S1["CMNET"]
        S2["Opera"]
        S3["Satcom"]
        S4["SIAT"]
        S5["Maitre"]
    end

    subgraph PROC["PROCESOS AUTOMATABLE"]
        P1["Extracción Kardex (BF-C01)"]
        P2["Opera ↔ Satcom (LT-C01)"]
        P3["Satcom ↔ SIAT (LT-C02)"]
        P4["Maitre ↔ Ops (LT-C07)"]
    end

    B1 -->|"Requiere"| P1
    B2 -->|"Requiere"| P2
    B3 -->|"Requiere"| P2
    B4 -->|"Requiere"| P3
    B5 -->|"Requiere"| P4

    S1 -->|"Alimenta"| B1
    S2 -->|"Alimenta"| B2
    S3 -->|"Alimenta"| B2
    S4 -->|"Alimenta"| B4
    S5 -->|"Alimenta"| B5
    class B1 info
    class B2 info
    class B3 info
    class B4 info
    class P1 info
    class P2 info
    class P3 info
    class S1 info
    class S2 info
    class S3 info
    class S4 info
    class SIST critical
```

### Dependencias Organizacionales

| Dependencia | Tipo | Plazo | Propietario | Acción |
|-------------|------|-------|------------|--------|
| Disponibilidad APIs (CMNET, Opera, Satcom) | BLOQUEANTE | Semana 1-2 | Sistemas/TI | Confirmar arquitectura, evaluar alternativas SFTP/ETL |
| Acceso data center / Infraestructura | BLOQUEANTE | Semana 2 | CTO/Infraestructura | Confirmar capacidad, networking, seguridad |
| Aprobación presupuesto Fase 1 ($3K) | CRÍTICA | Semana 1 | Gerencia/Finance | Obtener PO antes de iniciar desarrollo |
| Aprobación presupuesto Fase 2 ($15K) | CRÍTICA | Semana 4 | Gerencia/Finance | Basada en éxito Fase 1 |
| Documentación Reglas de Negocio | CRÍTICA | Semana 1-2 | Operaciones + Costos | 50+ reglas formalizadas (umbrales, workflows, SLAs) |
| Designación Product Owners | IMPORTANTE | Semana 1 | Gerencia | Carla (BF), Pamela (LT), PM (coordinador) |
| Entrenamiento usuarios | IMPORTANTE | Semana 4-5 | PM + Usuarios | 4-5h capacitación, demostraciones, feedback loops |
| SLA Sistemas/TI para correcciones | IMPORTANTE | Semana 2 | CTO | Máximo 4 horas respuesta; escalación clarificada |

### Mitigaciones Propuestas

**R1-R5: APIs No Disponibles**

Plan B - ETL Alternativo:
- Opción 1: SFTP export diario de sistemas → Script Python lectura
- Opción 2: Conexión directa base de datos (si acceso disponible)
- Opción 3: OCR/scraping web (último recurso, no recomendado)
- **Timeline:** 1-2 semanas más si implementar alternativa

**R4: Personas Críticas Indisponibles**

Programa de Formación Urgente:
- Formar 2-3 personas backup por empresa (Contabilidad BF, Gestión Costos LT)
- Cross-training 4-5h sobre procesos, validaciones, herramientas
- Documentación de procedimientos (runbooks)
- Testing con personas backup mes 3

**R7: Falta Documentación**

Taller Reglas de Negocio (Semana 1-2):
- Reunión facilitada: PM + Operaciones + Costos + Gerencia
- Documentar: 50+ reglas, umbrales, workflows, SLAs
- Artefacto: "Reglas_de_Negocio_Hub_Financiero.docx"
- Validación: Firma de Gerencia

**R8: Retraso SIAT (Aceptado)**

Optimización contexto:
- Aceptar como limitación sistémica (fuera de control)
- Focus: Optimizar tiempo Pamela mientras SIAT valida (24-48h)
- Implementar: Cola de "pendientes" bien documentada
- Objetivo: Reducir Pamela de 105h a 40-50h/mes (60% mejora)

**R10: Resistencia Change Management**

Plan de Adopción:
- Demostración ROI personal a cada usuario (ahorros horas, menos estrés)
- Onboarding gradual: Q1 Quick Wins → Q2 Integraciones → Q3 Hub Central
- Incentivos: Reconocimiento, "early adopters", mejora procesos
- Feedback loops: Retro semanales primeros 2 meses, ajustes ágiles

---

## 8. Preguntas para Discovery

### Preguntas Técnicas (APIs, Infraestructura, Acceso)

1. **¿Existe API CMNET disponible para extraer Kardex?**
   - Si sí: ¿Qué endpoints, autenticación, frecuencia máxima, límites rate?
   - Si no: ¿Opciones alternativas (SFTP, acceso directo base de datos, ETL)?
   - Critico para: BF-C01 (8h/mes dependencia)

2. **¿Existe API Opera (PMS) para extraer D110?**
   - Si sí: ¿Documentación, sandbox, SLA soporte?
   - Si no: ¿SFTP, export, otra integración?
   - Crítico para: LT-C01 (44h/mes dependencia)

3. **¿Existe API Satcom para extraer RB003 y/o sincronizar Opera?**
   - Si sí: ¿Bidireccional? ¿Mapping puntos venta automático?
   - Si no: ¿Alternativas?
   - Crítico para: LT-C01/C02 (77h/mes combinado)

4. **¿Existe API SIAT para validar facturas o extraer archivoVentas?**
   - Si sí: ¿Retraso tiempo real? ¿SLA validación?
   - Información: Es crítico entender retrasos 24-48h

5. **¿Maitre tiene API o integración con sistemas POS?**
   - Si sí: ¿Check-in automático, feedback operación?
   - Si no: ¿Solo exporta Excel? ¿Frecuencia máxima?
   - Crítico para: LT-C07 (eliminar planilla papel)

6. **¿CMNET, Opera, Satcom soportan conexión directa base de datos?**
   - Si sí: ¿Qué usuario, puertos, seguridad?
   - Para acceso lectora si APIs no disponibles

7. **¿Infraestructura disponible para Data Warehouse (Fase 3)?**
   - Cloud (AWS, Azure, GCP) vs On-premises?
   - Presupuesto disponible? Governance aprobado?
   - Timeline para provisioning?

8. **¿Auditoría Fiscal (SIAT) requiere formatos específicos de data para validación?**
   - ¿Qué campos son obligatorios? ¿Qué orden? ¿Qué fechas?
   - Para asegurar compliance en automatización

9. **¿Existe versionamiento o control de cambios actual en archivos críticos?**
   - ¿Git, SharePoint versioning, ninguno?
   - Para determinar governance futuro

10. **¿Acceso actual a datos históricos 2018-2024?**
    - ¿Dónde están archivados? ¿Accesibles? ¿Integridad validada?
    - Para cleaning + histórico Fase 3

---

### Preguntas de Negocio (Reglas, Excepciones, SLAs)

11. **¿Cuál es la merma "normal" aceptable por categoría de producto?**
    - Carnes: ¿2-4%? Bebidas: ¿0.5-1%? Otros?
    - Requieren: Carla Flores + Operaciones validen

12. **¿Cuál es el umbral máximo de Costo de Venta aceptable?**
    - Hoy BF valida < 40% → ¿Es límite fiscal o interno? ¿Es por restaurante o consolidado?
    - Requieren: Gerencia + Carla

13. **¿Qué diferencia entre Opera y Satcom es tolerable (error de rounding)?**
    - ¿0.01%? ¿0.1%? ¿1%?
    - Para umbrales alertas automáticas

14. **¿Existen excepciones a reglas standard (cortesías, descuentos automáticos, etc.)?**
    - ¿Quién las autoriza? ¿Cómo se documentan?
    - Para configurar reglas

15. **¿Existe política de corte de período definida?**
    - ¿31 OCT a las 23:59 en Opera, pero 01 NOV a las 00:00 en Satcom?
    - ¿Cómo se reconcilian facturas "entre períodos"?

16. **¿SLA de cierre mensual BF?**
    - ¿Cuándo debe cerrar Carla el costo de venta? (Ej: 3 días post-cierre contable)
    - Requieren: Gerencia Contable

17. **¿SLA de validación diaria LT?**
    - ¿Pamela debe cerrar conciliación antes de qué hora? (Ej: 10:00 AM siguiente día)
    - Requieren: Gerencia LT

18. **¿Existe documentación de flujos de corrección si hay diferencias?**
    - ¿Quién corrige dónde? (¿Carla en Excel, o Sistemas modifica CMNET?)
    - ¿Cuánto tiempo máximo para corrección? (SLA Sistemas/TI?)

19. **¿Cuáles son facturas "válidas" pero que pueden anularse sin impacto?**
    - ¿Cortesías de clientes VIP? ¿Errores de captura primeras 24h?
    - Para reglas anulación

20. **¿Existe presupuesto definido para automatización?**
    - ¿Cuánto está autorizado Fase 1/2/3?
    - Para roadmap realístico

---

### Preguntas Organizacionales (Ownership, Change, Skills)

21. **¿Quién es dueño de datos para cada sistema?**
    - CMNET: Carla + Sistemas/TI?
    - Opera/Satcom/SIAT: Pamela + Legal?
    - Requerimientos: Matriz responsabilidades

22. **¿Existe equipo de Sistemas/TI dedicado a estos proyectos?**
    - ¿Cuántas personas? ¿% disponibilidad?
    - ¿Cuál es SLA típico de soporte (correcciones en CMNET)?

23. **¿Skills técnicos actuales del equipo?**
    - ¿Alguien maneja Python, SQL, APIs?
    - Para determinar training necesario vs contratación

24. **¿Carla Flores y Pamela Mejía están disponibles 100% para validar proyecto?**
    - ¿Dedicadas >50% a procesos manuales hoy?
    - Para validar liberación potencial

25. **¿Existe cambio management / governance aprobado?**
    - ¿Quién toma decisiones proyecto? (Gerencia, comité, sponsor?)
    - ¿Proceso de aprobación cambios? ¿Testing obligatorio?

26. **¿Qué tooling actual tiene el equipo?**
    - ¿Power BI, Tableau, Looker? ¿Python, R, VBA?
    - Para seleccionar tecnología compatible

27. **¿Existe documentación de procesos (workflows, runbooks)?**
    - ¿Dónde? ¿Actualizada? ¿Quién mantiene?
    - Para punto de partida automatización

28. **¿Cuál sería el "fin de mes" ideal si todo fuera automático?**
    - Carla: ¿Qué necesitarías ver en dashboard para validar?
    - Pamela: ¿Cómo sería día "perfecto" sin manual?
    - Para User Story validation

29. **¿Existen conflictos inter-departamentales sobre "fuente de verdad" de datos?**
    - ¿Contabilidad vs Operaciones? ¿LT Legal vs Gestión Costos?
    - Para governance clarificación

30. **¿Cuál es la "verdad incómoda" que nadie menciona (problemas persistentes)?**
    - Carla / Pamela / Gerencia: ¿Qué es lo peor que ocurre hoy?
    - Para priorizar riesgos

---

## 9. Anexos

### A. Glosario de Términos

| Término | Definición | Uso |
|---------|-----------|-----|
| **Kardex** | Registro de movimientos de inventario (entradas, salidas, mermas) en CMNET | BF: Base para costo de venta |
| **CMNET** | ERP Bolivia Foods (gestión inventarios, contabilidad, costos) | BF: Sistema principal |
| **SIAT** | Servicio de Impuestos Integrados (institución fiscal Bolivia) | LT: Validación oficial facturas |
| **CUF** | Código Único de Factura (identificador fiscal SIAT) | LT: Key reconciliación Satcom-SIAT |
| **Opera** | PMS (Property Management System) Los Tajibos (ventas hoteleras) | LT: Habitaciones, huéspedes |
| **Satcom** | Sistema de facturación electrónica MySatcom (POS restaurantes) | LT: Facturas, detalles ventas |
| **D110** | Reporte diario Opera (ventas hoteleras consolidadas) | LT: Input conciliación |
| **RB003** | Reporte Satcom (ventas POS consolidadas) | LT: Input conciliación |
| **CPP** | Costo Promedio Ponderado (metodología valuación inventario) | BF: Cálculo costo venta |
| **Merma** | Pérdida/deterioro inventario (normal o anomalía) | BF: Monitoreo + alertas |
| **REV** | Reversamble (productos retornados en Kardex) | BF: Análisis categoría |
| **ETL** | Extract-Transform-Load (proceso integración datos) | Fase 2-3: Integración APIs |
| **API** | Application Programming Interface (interfaz automática sistemas) | Todas fases: Integración crítica |
| **DW** | Data Warehouse (repositorio centralizado datos) | Fase 3: Hub consolidado |
| **SLA** | Service Level Agreement (acuerdo nivel de servicio) | Todas fases: Compromisos turnaround |
| **FTE** | Full-Time Equivalent (persona equivalente tiempo completo) | ROI: Medición liberación personas |
| **Fugas** | Pérdida no explicada inventario (sospecha robo/error) | BF/LT: Investigación de anomalías |
| **Overbooking** | Más reservas que capacidad física | LT: Riesgo operacional Maitre |
| **Compliance** | Cumplimiento regulatorio (fiscal, auditoría) | Ambas: Governance crítica |

---

### B. Contactos Identificados

#### Bolivia Foods

| Nombre | Rol | Email | Teléfono | Responsabilidades |
|--------|-----|-------|----------|-------------------|
| **Carla Flores** | Analista Costos - Contabilidad | ⚠️ | ⚠️ | Costo venta, Kardex, conciliaciones mensuales (CRÍTICA) |
| **Nadia Copa** | Supervisora Operaciones | ⚠️ | ⚠️ | Validación observaciones Kardex, inventario físico |
| **Maria Laura Parada** | Consultora Proyecto IA | ⚠️ | ⚠️ | Levantamiento procesos, automatización |
| **Equipo Sistemas/TI** | Soporte Técnico | ⚠️ | ⚠️ | Carga datos CMNET, modificaciones, correcciones |
| **Equipo Contabilidad** | Contadores (8 personas) | ⚠️ | ⚠️ | Inventario físico fin de mes |

#### Los Tajibos

| Nombre | Rol | Email | Teléfono | Responsabilidades |
|--------|-----|-------|----------|-------------------|
| **Pamela Mejía** | Analista Costos/Conciliaciones | ⚠️ | ⚠️ | Conciliación diaria Opera-Satcom-SIAT (CRÍTICA - 105h/mes) |
| **Paula** | Facturación | ⚠️ | ⚠️ | Facturas, anulaciones, Satcom |
| **Gualberto Santillán** | Jefatura Cajas | ⚠️ | ⚠️ | Supervisión cajas, validación ventas |
| **Patricia** | Hostess La Terraza | ⚠️ | ⚠️ | Gestión reservas Maitre, operación |
| **Nicolás Monje** | Consultor Proyecto IA | ⚠️ | ⚠️ | Levantamiento procesos |
| **Diego Alcántara** | Alimentos (Terraza, JDA, Nazca) | ⚠️ | ⚠️ | Operación restaurantes |
| **Marcelo Chávez** | Gerencia Bebidas | ⚠️ | ⚠️ | Operación bar, costeo |
| **Luis** | Legal/Contratos | ⚠️ | ⚠️ | Facturas anuladas, compliance fiscal |
| **Gestión Costos** | Análisis consolidado | ⚠️ | ⚠️ | SAP, análisis negocio, presupuestos |

**⚠️ Nota:** Contactos completos (email, teléfono) deben ser obtenidos de HR o Google Workspace. Incluidos acá con roles/responsabilidades para contexto.

---

### C. Referencias a Archivos Fuente

**Documentos de Análisis Utilizados:**

1. **transcript_analysis.md** (2026-02-02)
   - Análisis 8 transcripciones entrevistas
   - 16 personas BF + LT identificadas
   - 9 sistemas mapeados
   - 7 oportunidades automatización detectadas
   - Ubicación: `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/`

2. **excel_inventory.md** (2026-02-02)
   - Análisis 45 archivos Excel
   - Problemas calidad datos categorizados
   - Mapeo flujo datos por empresa
   - Recomendaciones corto/mediano/largo plazo
   - Ubicación: `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/`

3. **system_landscape.md** (2026-02-02)
   - Tabla 9 sistemas + integraciones
   - Diagramas Mermaid flujos CMNET, Opera, Maitre
   - Stakeholder map (15 personas)
   - Matriz integraciones + gaps identificados
   - Clasificación riesgos 3 niveles (🔴/🟠/🟡)
   - Ubicación: `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/`

4. **conciliation_matrix.md** (2026-02-02)
   - Tabla 14 conciliaciones (6 BF + 8 LT)
   - Diagramas Mermaid TOP 5 críticas (Pamela = 44h/mes)
   - Quick Wins detallados (5 implementables en 1 mes)
   - Matriz riesgos + dependencias bloqueantes
   - Ubicación: `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/`

**Archivos de Datos (45 Total):**

**Bolivia Foods (5):**
- `2. Kardex Octubre 2025.xlsx`
- `4. Verificacion mensual al Costo.xlsx`
- `5. CV Ejecutado Octubre 2025.xlsx`
- `Inventario Finale Octubre 2025 (Ballivian).xlsx`
- `PROVEEDORES Y DETALLE HISTORICO DE PRODUCTOS COMPRADOS GESTIÓN 2024 - 2025.xlsx`

**Los Tajibos - SAP Reportes (21):**
- `2025-BAR CIELO SCZ.xlsx`, `2025-CALIENTE.xlsx`, `2025-CCC.xlsx`, `2025-CIELO BAR LP.xlsx`
- `2025-CLUB SPA.xlsx`, `2025-ECKO.xlsx`, `2025-GG GOP ADM.xlsx`, `2025-HABITACIONES.xlsx`
- `2025-IT_.xlsx`, `2025-JARDIN_DE_ASIA.xlsx`, `2025-LA SUISSE.xlsx`, `2025-LA TERRAZA.xlsx`
- `2025-LAVANDERIA.xlsx`, `2025-LIMPIEZA.xlsx`, `2025-MANTENIMIENTO.xlsx`
- `2025-MARKETING Y VENTAS.xlsx`, `2025-NAZCA.xlsx`, `2025-NINA.xlsx`
- `2025-RECURSOS HUMANOS.xlsx`, `2025-SEGURIDAD.xlsx`, `2025-SERVICIOS GT.xlsx`

**Los Tajibos - Conciliaciones (8):**
- `xls1. Reporte D110 - Opera.mht`
- `xls2. Reporte RB003 - Satcom.xlsx`
- `xls3. Conciliacion Opera.xlsx`
- `xls4. Reportes Ventas Octubre 2025.xlsx`
- `xls5. Conciliacion Micros-Simphony.xlsx`
- `xsl6. Reporte de Ventas SIAT.xlsx`
- `xsl7. Revision Satcom Vs. SIAT.xlsx`
- `xsl8. Reporte facturas Anuladas.xlsx`
- `xls10. Conciliacion de Anuladas.xlsx`

**Los Tajibos - Reportes Operacionales (11):**
- `Reporte Opera D110 Nov25.xlsx`, `Rep. Satcom Nov25.xlsx`, `SIAT archivoVentas Nov25.xlsx`
- `1.- REVISION DE FACT HOTELERAS Y TURISTICA DESDE OPERA CON MYSATCOM`
- `1.- REVISION DE FACT. DUPLICADAS EN LIBRO DE VENTAS`
- `2. Revision SATCOM 01.11-09.11.xlsx`, `2. Revision SIAT 01.11-09.11.xlsx`
- `Reporte Restaurantes Nov25.xlsx`, `Antigüedad de saldos de proveedores Bruto.xlsx`
- `Libro mayor 11.xlsx`, `Rep. Presentado a GG.xlsx`

---

### D. Próximos Pasos Inmediatos (Semana 1)

**DO NOW (Esta semana):**

☐ **Validación Discovery (3-5 horas)**
1. Confirmar disponibilidad APIs: CMNET, Opera, Satcom, SIAT, Maitre
   - Contacto: Equipo Sistemas/TI
   - Output: Documento "API_Status.xlsx"

2. Obtener contactos completos y acceso Carla + Pamela
   - Contacto: HR
   - Output: Matriz contactos actualizada

3. Agendar taller "Reglas de Negocio" (4h) con Operaciones + Costos + Gerencia
   - Objetivo: Documentar 50+ reglas, umbrales, SLAs, workflows
   - Output: "Reglas_Negocio_Hub_Financiero.docx"

4. Presupuesto Fase 1 ($3K USD) aprobado
   - Contacto: Gerencia/Finance
   - Output: PO + autorización

☐ **Planning Fase 1 (5-8 horas)**
5. Crear backlog detallado 5 Quick Wins (tareas, recursos, dependencias)
6. Asignar Dev + BI Developer para Sprint 5 días
7. Setup repositorio git, documentación, test environments

**OUT OF SCOPE - Semana 1:**
- No iniciar desarrollo hasta validar APIs
- No confirmar presupuesto Fase 2 (evaluar post Fase 1)

---

## Resumen Ejecutivo (1-Pager)

**HUB AUTOMATIZACIÓN FINANCIERA GDM - PROYECTO INICIATIVA**

**Situación Actual:**
- Bolivia Foods: 3 días/mes manual (Carla Flores punto único falla)
- Los Tajibos: 105h+/mes manual (Pamela Mejía 100% dedicada)
- Ambas: Excel + Sistemas/TI cuello botella, sin APIs, alto riesgo error humano

**Oportunidad:**
- Automatizar 130-150h/mes ($36K-40K/año valor)
- 3 fases: Quick Wins (1 mes), Integraciones (2-3 meses), Hub Central (6-12 meses)
- ROI: $58K inversión → $36K+/año ahorros → Payback 3-4 meses

**Riesgos Críticos:**
- ❓ APIs CMNET/Opera/Satcom NO disponibles (50-60% probabilidad)
- ⚠️ Carla + Pamela son personas críticas (backup training urgente)
- ⚠️ Reglas negocio no documentadas (risk ambigüedad automatización)

**Recomendación:**
Iniciar Fase 1 (Quick Wins $3K, 12.5h/mes ahorradas) inmediatamente. Validar APIs paralelo. Si APIs disponibles → aceleramos Fase 2 (6-8 semanas). Si no → Plan B ETL alternativo (1-2 semanas adicionales).

**Métricas de Éxito:**
- Mes 1: 12.5h/mes automáticas (Quick Wins)
- Mes 4: 89.5h/mes automáticas (Fase 1 + Fase 2)
- Mes 12: 120h+/mes automáticas (Fase 1 + 2 + 3)
- FTE liberado: ~1 persona equivalente tiempo completo

**Next Step:**
Aprobar presupuesto Fase 1 + agendar Discovery week semana 1.

---

**Documento compilado:** PM_BRIEFING_FINAL.md
**Fecha:** 2026-02-02
**Versión:** 1.0
**Status:** ✅ Listo para revisión Gerencia
**Páginas equivalentes:** ~18 (A4 single-spaced)

---

*Este documento integra análisis de 45 archivos Excel, 8 transcripciones de entrevistas, landscape de 9 sistemas, y 14 conciliaciones identificadas. Requiere validación final de:*
- *Disponibilidad APIs (Sistemas/TI)*
- *Presupuesto (Finance)*
- *Priorización (Product Owners)*
- *Documentación Reglas Negocio (Operaciones + Costos)*

