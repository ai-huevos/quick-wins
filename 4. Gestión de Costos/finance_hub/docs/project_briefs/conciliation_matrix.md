# MATRIZ DE CONCILIACIONES - Hub Automatización Financiera GDM

**Documento generado:** 2026-02-02
**Basado en:** transcript_analysis.md + excel_inventory.md + system_landscape.md
**Análisis de archivos Excel:** 8 conciliaciones (Pamela Mejía)
**Alcance:** Bolivia Foods + Los Tajibos

---

## TABLA DE CONTENIDOS

1. [Matriz de Conciliaciones](#matriz-de-conciliaciones)
2. [Diagramas de Flujo - TOP 5 Críticas](#diagramas-de-flujo---top-5-críticas)
3. [Clasificación por Complejidad](#clasificación-por-complejidad)
4. [Quick Wins - Oportunidades de Automatización](#quick-wins-oportunidades-de-automatización)
5. [Dependencias y Riesgos](#dependencias-y-riesgos)
6. [Matriz de Responsabilidades](#matriz-de-responsabilidades)

---

## MATRIZ DE CONCILIACIONES

### 1. BOLIVIA FOODS - Conciliaciones de Costos

| ID | Sistema A | Sistema B | Campos Cruce | Frecuencia | Responsable | Tiempo Est. | Automatable? | Complejidad |
|----|-----------|-----------|--------------|-----------|--------------|-----------|-------------|------------|
| **BF-C01** | CMNET (Kardex) | Excel | `Folio movimiento`, `Cantidad`, `Precio`, `Valor` | Mensual (post-cierre) | Carla Flores | 8 horas | 🟢 Sí (API) | 🔴 Compleja |
| **BF-C02** | Kardex Movimientos | Inventario Físico | `Item`, `Cantidad sistema`, `Cantidad física` | Mensual (fin mes) | Nadia Copa + Contabilidad | 6 horas | 🟡 Parcial (digitalizar) | 🔴 Compleja |
| **BF-C03** | Costo de Venta Bruto | Costo < 40% Límite | `Costo total`, `Límite fiscal` | Mensual | Carla Flores | 2 horas | 🟢 Sí (Excel fórmula) | 🟡 Media |
| **BF-C04** | Mermas | Histórico mes anterior | `Merma actual`, `Merma prev`, `Variación %` | Mensual | Carla Flores + Operaciones | 1.5 horas | 🟢 Sí (fórmula) | 🟢 Simple |
| **BF-C05** | Refrigerios | Histórico mes anterior | `Refrigerio actual`, `Refrigerio prev`, `Variación %` | Mensual | Carla Flores + Operaciones | 1.5 horas | 🟢 Sí (fórmula) | 🟢 Simple |
| **BF-C06** | Excel CPP | Reporte CMNET | `Reconciliación cálculos CPP` | Mensual | Carla Flores | 1 hora | 🟡 Parcial (auditoría) | 🟡 Media |

### 2. LOS TAJIBOS - Conciliaciones de Ventas (Diarias)

| ID | Sistema A | Sistema B | Campos Cruce | Frecuencia | Responsable | Tiempo Est. | Automatable? | Complejidad |
|----|-----------|-----------|--------------|-----------|--------------|-----------|-------------|------------|
| **LT-C01** | Opera D110 | Satcom RB003 | `Folio`, `Fecha`, `Monto total`, `Impuesto` | Diaria | Pamela Mejía | 2 horas | 🟡 Parcial (reglas) | 🔴 Compleja |
| **LT-C02** | Satcom RB003 | SIAT archivoVentas | `Folio`, `Fecha`, `Monto`, `NIT cliente` | Diaria | Pamela Mejía | 1.5 horas | 🟡 Parcial (validación) | 🔴 Compleja |
| **LT-C03** | Opera D110 | SIAT archivoVentas | `Folio`, `Monto`, `Impuesto fiscal` | Diaria | Pamela Mejía | 1.5 horas | 🟡 Parcial (validación) | 🔴 Compleja |
| **LT-C04** | Micros-Simphony | Satcom | `Transacción`, `Código punto venta`, `Monto` | Diaria | Pamela Mejía | 1 hora | 🟡 Parcial (mapping) | 🟡 Media |
| **LT-C05** | SAP (Costos) | Satcom (Ventas) | `Costo por restaurante`, `Venta por restaurante` | Mensual | Gestión Costos + Pamela | 2 horas | 🟡 Parcial (reglas) | 🔴 Compleja |
| **LT-C06** | Facturas Anuladas | Satcom + SIAT | `Folio anulado`, `Motivo`, `Impacto fiscal` | Mensual | Paula (Facturación) + Legal | 1.5 horas | 🟢 Sí (auditoría) | 🟡 Media |
| **LT-C07** | Maitre (Reservas) | Operación (Ocupación) | ❓ `Reserva`, `Confirmación`, `Check-in` | Diaria | Patricia + Operaciones | 0.5 horas | 🟡 Parcial (integración) | 🔴 Compleja |
| **LT-C08** | Libro Mayor | Opera + Satcom + SAP | `Cuentas contables`, `Monto`, `Período` | Mensual | Contabilidad | 2 horas | 🟡 Parcial (consolidación) | 🔴 Compleja |

### 3. BOLIVIA FOODS - Conciliaciones de Inventario (Relacionadas)

| ID | Sistema A | Sistema B | Campos Cruce | Frecuencia | Responsable | Tiempo Est. | Automatable? | Complejidad |
|----|-----------|-----------|--------------|-----------|--------------|-----------|-------------|------------|
| **BF-C07** | CMNET Saldo Significante Positivo | Investigación manual | `Item`, `Saldo anómalo`, `Justificación` | Mensual | Carla Flores + Operaciones | 1 hora | 🟢 Sí (alertas) | 🟢 Simple |
| **BF-C08** | Proveedores (Compras) | Kardex | `Proveedor`, `Producto`, `Cantidad`, `Costo` | Mensual | Compras + Costos | 1 hora | 🟡 Parcial (mapping) | 🟡 Media |

---

## DIAGRAMAS DE FLUJO - TOP 5 CRÍTICAS

### TOP 5 Conciliaciones Más Críticas (por impacto + complejidad + tiempo)

**Ranking:**
1. **LT-C01**: Opera ↔ Satcom (2h/día × 22 días = 44h/mes)
2. **BF-C01**: CMNET → Excel (8h/mes, cuello de botella)
3. **LT-C02**: Satcom ↔ SIAT (1.5h/día × 22 días = 33h/mes)
4. **BF-C02**: Kardex ↔ Físico (6h/mes, requiere coordinación)
5. **LT-C05**: SAP ↔ Satcom Costos (2h/mes mensual, requiere reglas)

---

### Diagrama 1: LT-C01 - Opera D110 ↔ Satcom RB003 (CRÍTICO - 44h/mes)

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











    A["📥 OPERA D110<br/>Descarga diaria<br/>Ventas hoteleras"] -->|"Formato: FOLIO_TYPE,<br/>BILL_NO, FISCAL_BILL_NO"| B["📊 Excel Temporal<br/>Carga Opera"]

    C["📥 SATCOM RB003<br/>Descarga diaria<br/>Ventas punto de venta"] -->|"Formato: SUCURSAL,<br/>PUNTO, TIPO_DOCUMENTO"| D["📊 Excel Temporal<br/>Carga Satcom"]

    B --> E["🔍 PASO 1: Normalizar<br/>- Convertir folios a formato único<br/>- Standardizar fechas (DD/MM/YY)<br/>- Agrupar por punto venta"]

    D --> E

    E --> F["📋 PASO 2: Cruce por clave<br/>Crear VLOOKUP:<br/>= Folio + Fecha + Monto"]

    F --> G{"PASO 3:<br/>¿Coinciden?"}

    G -->|"✅ SÍ (95% casos)"| H["✓ Operación correcta<br/>Registrar en SIAT"]

    G -->|"❌ NO (5% casos)<br/>Diferencia"| I["🔎 PASO 4: Investigar<br/>Opciones:<br/>- Folio en Opera pero NO en Satcom<br/>- Folio en Satcom pero NO en Opera<br/>- Folio existe pero MONTO diferente<br/>- Folio existe pero FECHA diferente"]

    I --> J{"PASO 5:<br/>¿Tipo de error?"}

    J -->|"Factura faltante<br/>en Satcom"| K["⚠️ PUNTO MANUAL 1:<br/>¿Error de captura?<br/>¿Falta integración POS?<br/>¿Reversión pendiente?"]

    J -->|"Factura faltante<br/>en Opera"| L["⚠️ PUNTO MANUAL 2:<br/>¿Cargo no registrado?<br/>¿Error de fecha?<br/>¿Cortesía/Anulada?"]

    J -->|"Monto diferente"| M["⚠️ PUNTO MANUAL 3:<br/>¿Descuento no sincronizado?<br/>¿Impuesto calculado distinto?<br/>¿Número de huéspedes?"]

    K --> N["🔧 PASO 6: Corrección<br/>Opciones:<br/>- Ajustar en Opera (si error PMS)<br/>- Ajustar en Satcom (si error POS)<br/>- Ingresar compensatorio"]

    L --> N
    M --> N

    N --> O["👤 Pamela Mejía validar<br/>corrección en sistema origen"]

    O --> P["📁 Registrar<br/>en archivo de auditoría"]

    H --> P
    P --> Q["✓ Día reconciliado"]
    class A info
    class B info
    class C info
    class D info
    class E warning
    class G success
    class H success
    class I warning
    class J critical
    class K critical
    class L critical
    class M critical
    class N critical
    class O warning
    class P info
```

**Puntos de Error Identificados:**
1. ⚠️ **Normalización de folios:** Opera usa `FOLIO_TYPE + BILL_NO`, Satcom usa `CODIGO_TIPO_DOCUMENTO + NUM`
2. ⚠️ **Diferencia de fechas:** Opera = `BILL_GENERATION_DATE`, Satcom = fecha del movimiento
3. ⚠️ **Descargas manuales:** Sin API, ambos requieren exportación manual diaria (0.5h)
4. ❓ **Punto de venta mapping:** ¿Cada punto en Opera se mapea 1:1 con Satcom?
5. ⚠️ **Facturas anuladas:** No hay flag automático, requiere búsqueda manual

**Trabajo Manual Actual:**
- Descarga/Carga: 30 min
- Normalización: 45 min
- Análisis de diferencias: 30 min
- Investigación/Corrección: 15 min
- **Total: 2 horas/día × 22 días = 44 horas/mes**

---

### Diagrama 2: BF-C01 - CMNET → Excel (CRÍTICO - 8h/mes)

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











    A["📦 CMNET ERP<br/>Kardex Base de datos"] -->|"Sin API disponible"| B["⚠️ PASO 1: Extracción Manual<br/>1. Acceder a CMNET (requiere credenciales TI)<br/>2. Ir a módulo Kardex<br/>3. Filtrar período mensual<br/>4. Seleccionar columnas necesarias<br/>5. Ctrl+C/V a Excel"]

    B -->|"Tiempo: 3-4 horas"| C["📊 Excel Bruto<br/>Archivos: 2. Kardex Octubre 2025.xlsx<br/>Hojas: REV, kardex MOV, MERMA"]

    C --> D["🧹 PASO 2: Limpieza<br/>1. Ordenar por columnas (FOLIO, FECHA, ITEM)<br/>2. Eliminar duplicados<br/>3. Standardizar formato de fechas<br/>4. Convertir textos a mayúsculas<br/>5. Validar celdas vacías"]

    D -->|"Tiempo: 1-2 horas"| E["📋 Excel Procesado<br/>Estructura:<br/>- Fecha | Item | Cantidad | Precio | Valor<br/>- Categoría (REV/MERMA/SALIDA)<br/>- Centro costo"]

    E --> F["🔍 PASO 3: Análisis por categoría<br/>REV (Reversamble): Productos retornados<br/>MERMA: Pérdida/Deterioro<br/>REFRIGERIO: Consumo empleados<br/>SALIDA: Venta normal"]

    F --> G{"PASO 4: Validar<br/>¿Valores normales?"}

    G -->|"❌ NO - Anomalía"| H["⚠️ PUNTO MANUAL 1:<br/>MERMA > 5% vs mes anterior?<br/>REFRIGERIO > 3% vs mes anterior?<br/>REVERSAMBLE > 10 items?"]

    G -->|"✅ SÍ - Normal"| I["✓ Continuar análisis"]

    H --> J["👥 Notificar a Operaciones<br/>Investigar causa<br/>Obtener justificación"]

    J --> K{"¿Operaciones<br/>valida?"}

    K -->|"❌ NO válido"| L["🔧 Solicitar corrección a Sistemas/TI<br/>Mod CMNET → Reextraer Kardex<br/>Tiempo: 1-3 horas espera"]

    L --> B

    K -->|"✅ Válido"| M["📦 PASO 5: Inventario Físico<br/>Contar stock físico por almacén<br/>Registrar en papel"]

    I --> M

    M -->|"Tiempo: 2-3 horas<br/>Involucra 8 contadores"| N["📋 Excel Físico<br/>Inventario Final Octubre 2025.xlsx"]

    N --> O["🔀 PASO 6: Cruce<br/>Comparar por ITEM:<br/>Cantidad sistema (Kardex)<br/>vs<br/>Cantidad física (Inventario)"]

    O --> P{"¿Diferencia?"}

    P -->|"✅ < 2%"| Q["✓ Diferencia aceptable<br/>Registrar variación"]

    P -->|"❌ > 2%"| R["⚠️ PUNTO MANUAL 2:<br/>Fuga? Robo? Error conteo?<br/>Reconciliar con Operaciones"]

    Q --> S["📊 PASO 7: 3 Reportes Verificación<br/>1. Costo Venta < 40% límite?<br/>2. Análisis CPP vs mes anterior<br/>3. Análisis USO por item"]

    R --> S

    S --> T{"¿Validaciones<br/>OK?"}

    T -->|"✅ SÍ"| U["✓ Preparar reportería"]

    T -->|"❌ NO"| V["🔍 Investigación adicional<br/>Volver a PASO 3"]

    U --> W["📈 Generar CPP + Análisis<br/>Consolidar en Excel"]

    V --> W

    W --> X["📋 Solicitar integración a Sistemas/TI<br/>Cargar datos oficiales a CMNET"]

    X -->|"Tiempo: 0.5-1 hora"| Y["✓ Reporte Final a Gerencia"]
    class A info
    class B critical
    class C info
    class D warning
    class E info
    class G warning
    class H critical
    class J warning
    class K warning
    class L critical
    class N success
    class O warning
    class P critical
    class Q critical
    class R critical
    class S info
    class T success
    class U info
    class W info
    class X critical
    class Y success
```

**Puntos de Error Identificados:**
1. 🔴 **SIN API CMNET:** Extracción 100% manual = 3-4 horas/mes
2. ⚠️ **Riesgo de pérdida de datos:** Ctrl+C/V puede omitir filas/columnas
3. ⚠️ **Hojas sin documentación:** ¿Qué es REV vs MERMA vs REFRIGERIO?
4. ⚠️ **Inventario físico en papel:** Transcripción manual = riesgo de error
5. ⚠️ **Dependencia Sistemas/TI:** Para correcciones en CMNET, demora 1-3 horas

**Trabajo Manual Actual:**
- Extracción: 3-4 horas
- Limpieza: 1-2 horas
- Análisis: 1 hora
- Inventario físico: 2-3 horas (8 personas)
- Cruce: 1 hora
- Reportería: 1 hora
- **Total: 8 horas/mes (24 horas si se cuenta Contabilidad)**

---

### Diagrama 3: LT-C02 - Satcom ↔ SIAT (CRÍTICO - 33h/mes)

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











    A["🍽️ SATCOM RB003<br/>Descarga diaria<br/>Facturas punto de venta"] -->|"Formato: SUCURSAL, PUNTO,<br/>TIPO_DOCUMENTO, CODIGO_CUF"| B["📊 Excel Temporal<br/>Carga Satcom<br/>~10,000+ filas diarias"]

    C["💰 SIAT archivoVentas<br/>Descarga diaria<br/>Validación fiscal oficial"] -->|"Formato: Nº FACTURA,<br/>CODIGO_CUF, MONTO, NIT"| D["📊 Excel Temporal<br/>Carga SIAT<br/>~11,000+ filas diarias"]

    B --> E["🔍 PASO 1: Normalizar CUF<br/>CUF = Código único de factura<br/>Satcom: Genera en formato interno<br/>SIAT: Descarga en formato oficial<br/>Necesario mapeo 1:1"]

    D --> E

    E --> F["🔀 PASO 2: VLOOKUP por CUF<br/>Buscar cada Satcom en SIAT<br/>= VLOOKUP(CUF_Satcom, SIAT, 3, 0)"]

    F --> G{"PASO 3:<br/>¿CUF existe<br/>en ambos?"}

    G -->|"✅ SÍ (95% casos)"| H["📋 PASO 4: Validar montos<br/>Satcom Monto = SIAT Monto?"]

    G -->|"❌ NO (5% casos)"| I["⚠️ PUNTO MANUAL 1:<br/>Factura en Satcom pero<br/>NO en SIAT después de 24h?<br/>- ¿Error de transmisión?<br/>- ¿Factura anulada?<br/>- ¿Falla de conectividad?"]

    H --> J{"¿Montos<br/>coinciden?"}

    J -->|"✅ SÍ"| K["✓ Factura validada"]

    J -->|"❌ NO"| L["⚠️ PUNTO MANUAL 2:<br/>Monto diferente:<br/>- Satcom: Monto bruto<br/>- SIAT: Monto con impuesto?<br/>- Diferencia en centavos (redondeo)?"]

    I --> M["📁 Archivo:<br/>xls7. Revision Satcom Vs. SIAT.xlsx<br/>Hojas: SIAT, Satcom, Reprocesar"]

    L --> M

    M --> N["🔧 PASO 5: Correcciones<br/>Si es error de Satcom:<br/>- Anular factura en Satcom<br/>- Emitir factura correcta<br/>- Re-transmitir a SIAT<br/><br/>Si es error de SIAT:<br/>- Verificar recepción<br/>- Re-submeter archivo"]

    N --> O["👤 Pamela Mejía + Paula (Facturación)<br/>Coordinar corrección"]

    O --> P["✓ Factura reconciliada"]

    K --> P

    P --> Q["📊 PASO 6: Consolidado diario<br/>Reporte Conciliación Diaria<br/>Total Satcom vs Total SIAT<br/>Variación % (debe ser < 0.1%)"]

    Q --> R{"¿Conciliación<br/>cerrada?"}

    R -->|"✅ SÍ"| S["✓ Día reconciliado<br/>Archivos: xls10. Conciliacion de Anuladas.xlsx"]

    R -->|"❌ NO - Pendientes"| T["📌 Casos pendientes<br/>Trasladar a siguiente día"]

    T --> U["📁 Registro de auditoría<br/>Documento: Revisión de Fact<br/>Duplicadas en Libro de Ventas"]

    S --> U
    class A info
    class B info
    class C warning
    class D info
    class E warning
    class F info
    class H warning
    class I critical
    class J success
    class K warning
    class L critical
    class M info
    class N critical
    class Q info
    class S critical
    class U warning
```

**Puntos de Error Identificados:**
1. ⚠️ **Retraso SIAT:** Tarda 24-48h en validar, luego CAMBIOS retroactivos
2. ❓ **Código CUF mapping:** ¿Existe 1:1 entre Satcom y SIAT?
3. ⚠️ **Facturas duplicadas:** Hojas "Fact. Oct en Nov" indican facturas re-procesadas
4. ⚠️ **Anulaciones no sincronizadas:** Archivo xls8 solo tiene 91 facturas anuladas
5. ⚠️ **Descargas manuales:** Sin API, requiere exportación diaria (0.5h)

**Trabajo Manual Actual:**
- Descargas/Cargas: 30 min
- Normalización CUF: 20 min
- VLOOKUP manual: 20 min
- Investigación diferencias: 20 min
- Correcciones: 10 min
- **Total: 1.5 horas/día × 22 días = 33 horas/mes**

---

### Diagrama 4: BF-C02 - Kardex ↔ Inventario Físico (CRÍTICO - 6h/mes)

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











    A["📦 CMNET Kardex<br/>Sistema: Saldo reportado<br/>Items en almacenes"] -->|"Por cada almacén<br/>Cantidad sistema"| B["📋 Excel Kardex Procesado<br/>Estructura:<br/>Item | Cantidad | Centro Costo"]

    C["📊 Inventario Físico<br/>Papel manuscrito<br/>Contadores en almacenes<br/>8 personas × 3 horas = 24h"] -->|"Por cada almacén<br/>Cantidad contada"| D["📋 Excel Inventario Final<br/>Archivo: Inventario Finale Octubre 2025.xlsx<br/>Item | Cantidad física"]

    B --> E["🔀 PASO 1: Preparar cruce<br/>Crear tabla:<br/>Item | Saldo Sistema | Saldo Físico | Diferencia"]

    D --> E

    E --> F["🔍 PASO 2: Análisis por restaurante<br/>Cruzar datos para cada una de 24 sucursales<br/>Buscar diferencias > 2%"]

    F --> G["📊 PASO 3: Clasificar diferencias<br/>1. Merma esperada (< 2%)<br/>2. Fuga/Robo (3-5%)<br/>3. Error conteo (> 5%, investigar)"]

    G --> H{"PASO 4:<br/>¿Diferencia<br/>esperada?"}

    H -->|"✅ SÍ (80% casos)"| I["✓ Registrar como merma<br/>Generar asiento contable"]

    H -->|"❌ NO (20% casos)"| J["⚠️ PUNTO MANUAL 1:<br/>Investigar causa<br/>- Proveedor entregó mal?<br/>- Error en entrada Kardex?<br/>- Robo/Fuga detectada?<br/>- Error en conteo físico?"]

    I --> K["📝 PASO 5: Generar reportería<br/>Por cada restaurante:<br/>- Cantidad sistema vs física<br/>- % variación<br/>- Clasificación merma"]

    J --> K

    K --> L["👥 PASO 6: Validar con Operaciones<br/>Nadia Copa valida observaciones<br/>Equipo contabilidad revisa<br/>Gerencia autoriza asientos"]

    L --> M{"¿Operaciones<br/>valida?"}

    M -->|"❌ NO"| N["🔧 Requerimiento a Sistemas/TI<br/>Ajustar Kardex o reversión"]

    M -->|"✅ SÍ"| O["✓ Diferencias aceptadas"]

    N --> B

    O --> P["📈 Reporte Final<br/>Costo de Venta por Sucursal<br/>Validación al 100%"]
    class A info
    class B info
    class D success
    class E critical
    class F critical
    class G critical
    class H critical
    class J critical
    class K info
    class L warning
    class M warning
    class N critical
    class O critical
    class P success
```

**Puntos de Error Identificados:**
1. ⚠️ **Inventario físico en papel:** Manuscrito manual, riesgo de ilegibilidad
2. ⚠️ **Transcripción Excel:** Datos en papel → Excel = riesgo de error tipográfico
3. ⚠️ **Sin validación inmediata:** Conteo finish, luego cruce manual días después
4. ⚠️ **Involucra 8 contadores:** Coordinación alta, diferencias de metodología
5. ❓ **¿% de merma aceptable?** ¿2%? ¿5%? ¿Por categoría?

**Trabajo Manual Actual:**
- Preparar cruce: 0.5 horas
- Análisis por restaurante: 2 horas
- Investigación diferencias: 2 horas
- Reportería: 1 hora
- Validación Operaciones: 0.5 horas
- **Total: 6 horas/mes + 24 horas contadores = 30 horas total**

---

### Diagrama 5: LT-C05 - SAP (Costos) ↔ Satcom (Ventas) - Mensual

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











    A["💰 SAP<br/>Costos por negocio<br/>Nómina, COGS, gastos<br/>Archivo: 2025-XXXXX.xlsx"] -->|"Datos: 2018-2025<br/>Período: mes actual"| B["📊 Excel SAP Costos<br/>Estructura:<br/>Negocio | Mes | Costo Unitario | Total"]

    C["🍽️ SATCOM<br/>Ventas punto de venta<br/>Ingreso bruto por restaurante"] -->|"Datos: transacciones diarias<br/>Período: mes actual"| D["📊 Excel Ventas Satcom<br/>Estructura:<br/>Negocio | Mes | Ingreso Bruto"]

    B --> E["🔀 PASO 1: Normalizar negocio<br/>Mapeo de nombres:<br/>SAP: 'LA TERRAZA', 'JARDIN_DE_ASIA'<br/>Satcom: 'La Suisse', 'Cielo LP'<br/>❓ Falta mapping oficial"]

    D --> E

    E --> F["📊 PASO 2: Calcular ratios<br/>Para cada negocio:<br/>- Costo %: Costo SAP / Ingreso Satcom<br/>- Ideal: 28-35%<br/>- Fuga si > 40%"]

    F --> G["📋 PASO 3: Crear tabla comparativa<br/>Negocio | Ingreso | Costo SAP | Costo % | Mes Anterior % | Variación"]

    G --> H{"PASO 4:<br/>¿Costo %<br/>normal?"}

    H -->|"✅ SÍ (85%)"| I["✓ Negocio bajo control"]

    H -->|"⚠️ ALERTA (10%)"| J["🔍 Investigar variación<br/>Costo % subió/bajó > 3%?"]

    H -->|"❌ CRÍTICO (5%)"| K["🚨 Costo % > 40%!<br/>⚠️ PUNTO MANUAL 1:<br/>- ¿Compras registradas incorrectamente?<br/>- ¿Merma no registrada?<br/>- ¿Corte de mes incorrecto?<br/>- ¿Error en SIAT/Facturas?"]

    J --> L["👥 Gestión Costos investigar<br/>Marcelo (Bebidas) o Diego (Alimentos)<br/>Revisar: Compras, Devoluciones, Merma"]

    K --> L

    L --> M{"¿Causa<br/>encontrada?"}

    M -->|"❌ NO"| N["📊 Escalar a Gerencia<br/>Posible anomalía sistémica"]

    M -->|"✅ SÍ"| O["🔧 Correcciones<br/>Si SAP: Ajuste contable<br/>Si Satcom: Reversión factura<br/>Si Compras: Nota crédito proveedor"]

    N --> P["✓ Reporte a Gerencia<br/>Con análisis de causa"]
    O --> P

    I --> Q["✓ Consolidado mensual OK"]
    Q --> P
    class A info
    class B info
    class C info
    class D info
    class E critical
    class F success
    class G info
    class J warning
    class K critical
    class L warning
    class O critical
    class P info
    class Q success
```

**Puntos de Error Identificados:**
1. ❓ **Mapeo negocio NO oficial:** SAP vs Satcom tienen nombres distintos
2. ⚠️ **Histórico contaminado:** 2025-XXXXX.xlsx contiene 2018-2024
3. ⚠️ **Consolidación manual:** Requiere buscar archivo correcto y extraer mes
4. ⚠️ **Sin regla de negocio clara:** ¿Qué % de costo es normal por restaurante?
5. ⚠️ **Corte de período:** ¿31 OCT vs 01 NOV? ¿En qué sistema se cierra?

**Trabajo Manual Actual:**
- Descarga/Extracción: 0.5 horas
- Normalización nombres: 0.5 horas
- Cálculos ratios: 0.5 horas
- Análisis anomalías: 0.5 horas
- Investigación: 0.5 horas (si hay alertas)
- **Total: 2 horas/mes (sin incluir investigaciones)**

---

## CLASIFICACIÓN POR COMPLEJIDAD

### Matriz de Complejidad vs Tiempo vs ROI

```
COMPLEJIDAD              EJEMPLOS                           AUTOMATIZABLE    ROI ESTIMADO
═════════════════════════════════════════════════════════════════════════════════════════

🟢 SIMPLE               BF-C04: Mermas (1.5h/mes)           ✅ Script        30 min/mes
(automatable           BF-C05: Refrigerios (1.5h/mes)      (Excel fórmula)   (1h ahorrada)
con scripts)           BF-C07: Saldo Sig Pos (1h/mes)
                       LT-C06: Facturas Anuladas (1.5h/mes) ✅ Auditoría      1h/mes

🟡 MEDIA                BF-C03: Costo < 40% (2h/mes)        ⚠️ Reglas         1h/mes
(requiere reglas       BF-C06: CPP Validación (1h/mes)     negocio           ahorrada
de negocio)            LT-C04: Micros-Satcom (1h/día)      ⚠️ Mapping
                       LT-C08: Libro Mayor (2h/mes)        ⚠️ Consolidación
                       BF-C08: Proveedores (1h/mes)

🔴 COMPLEJA             BF-C01: CMNET → Excel (8h/mes)      🟡 API + script   6-7h/mes
(requiere              BF-C02: Kardex ↔ Físico (6h/mes)    🟡 Digitalización  4-5h/mes
validación             LT-C01: Opera ↔ Satcom (44h/mes)    🟡 Reglas         35-40h/mes ⭐⭐⭐
humana)                LT-C02: Satcom ↔ SIAT (33h/mes)     🟡 Validación     25-30h/mes ⭐⭐⭐
                       LT-C03: Opera ↔ SIAT (1.5h/día)     🟡 Reglas + API   25-30h/mes ⭐
                       LT-C05: SAP ↔ Satcom (2h/mes)       🟡 Mapping        1.5h/mes ⭐
                       LT-C07: Maitre ↔ Ops (0.5h/día)     🟡 Integración    10h/mes
```

### Clasificación por Empresa

**BOLIVIA FOODS - Distribución:**
- 🟢 Simple: 3 conciliaciones (BF-C04, BF-C05, BF-C07) = 3.5h/mes
- 🟡 Media: 2 conciliaciones (BF-C03, BF-C06, BF-C08) = 4h/mes
- 🔴 Compleja: 2 conciliaciones (BF-C01, BF-C02) = 14h/mes
- **Total: 21.5 horas/mes (+ 24h contadores inventario)**

**LOS TAJIBOS - Distribución:**
- 🟢 Simple: 1 conciliación (LT-C06) = 1.5h/mes
- 🟡 Media: 2 conciliaciones (LT-C04, LT-C08) = 7h/mes (+ 22h diarias)
- 🔴 Compleja: 5 conciliaciones (LT-C01, LT-C02, LT-C03, LT-C05, LT-C07) = 105h/mes
- **Total: 113.5 horas/mes (casi 2.5 FTE dedicados)**

---

## QUICK WINS - OPORTUNIDADES DE AUTOMATIZACIÓN

### Criterios Quick Win
- ✅ Automatable en < 2 semanas
- ✅ ROI > 5 horas/mes ahorradas
- ✅ No requiere cambios en sistemas origen
- ✅ Impacto significativo en tiempo

---

### 1. 🏆 QUICK WIN - BF-C04 & BF-C05: Alertas de Merma + Refrigerios

**Status:** 🟢 SIMPLE | **Tiempo:** 5 días | **ROI:** 3 horas/mes

**Descripción:**
Automatizar la detección de mermas y refrigerios que excedan umbral vs mes anterior.

**Solución:**
- Script Python: Lee Excel mensual
- Compara `Merma_Actual` vs `Merma_Anterior`
- Si Variación > 20%, envía alerta email a Carla + Operaciones
- Se adjunta archivo con items anómalos

**Implementación:**
```python
# Pseudocódigo
merma_actual = df_kardex[df_kardex['Categoria']=='MERMA']['Valor'].sum()
merma_anterior = df_historico[df_historico['Mes']==mes-1]['Merma'].iloc[0]
variacion_pct = ((merma_actual - merma_anterior) / merma_anterior) * 100

if variacion_pct > 20:
    enviar_alerta_email(
        destinatarios=['carla@boliviafoods.com', 'operaciones@boliviafoods.com'],
        items=df_kardex[df_kardex['Merma']>umbral],
        variacion=variacion_pct
    )
```

**Responsable:** Carla Flores (validación), Sistemas/TI (implementación)
**Dependencias:** Kardex en formato consistente (requiere limpieza previa)

---

### 2. 🏆 QUICK WIN - BF-C07: Alertas Automáticas Saldo Significante Positivo

**Status:** 🟢 SIMPLE | **Tiempo:** 3 días | **ROI:** 1 hora/mes

**Descripción:**
Automatizar detección de items con saldo anómalo en CMNET.

**Solución:**
- Query automática a CMNET: Items con Qty > 100 unidades sin movimiento últimos 30 días
- Generar reporte Excel diario
- Enviar a Carla para validación manual

**Responsable:** Sistemas/TI
**Dependencias:** Acceso API CMNET (❓ pendiente confirmar disponibilidad)

---

### 3. 🏆 QUICK WIN - LT-C06: Auditoría de Facturas Anuladas

**Status:** 🟢 SIMPLE | **Tiempo:** 5 días | **ROI:** 1.5 horas/mes

**Descripción:**
Automatizar validación de facturas anuladas entre Satcom, SIAT y registro manual.

**Solución:**
- Script que compara archivo `xls10. Conciliacion de Anuladas.xlsx` con:
  - Satcom (buscar facturas con status = ANULADA)
  - SIAT (buscar en archivoVentas con monto = 0)
- Identificar anulaciones no registradas en algún sistema
- Generar reporte de inconsistencias para Paula (Facturación)

**Responsable:** Paula (Facturación), Sistemas/TI
**Dependencias:** Acceso a datos Satcom y SIAT

---

### 4. 🏆 QUICK WIN - LT-C04: Dashboard de Conciliación Micros-Satcom

**Status:** 🟡 MEDIA | **Tiempo:** 8 días | **ROI:** 5 horas/mes

**Descripción:**
Crear dashboard unificado que muestre estado conciliación Micros ↔ Satcom por punto de venta.

**Solución:**
- Power BI / Google Data Studio que lea archivos `xls5. Conciliacion Micros-Simphony.xlsx`
- Visualizar por punto venta:
  - Total Micros vs Total Satcom
  - Diferencia en % y Bs
  - Transacciones sin match
- Actualización diaria automática
- Alertas si diferencia > 2%

**Responsable:** Pamela Mejía (requisitos), Sistemas/TI (desarrollo)
**Dependencias:** Automatización lectura Excel diaria

---

### 5. 🏆 QUICK WIN - BF-C03: Validación Costo < 40% (Automática)

**Status:** 🟢 SIMPLE | **Tiempo:** 3 días | **ROI:** 2 horas/mes

**Descripción:**
Automatizar validación mensual: Costo de Venta < 40% del límite fiscal.

**Solución:**
- Fórmula Excel automática: `=IF(Costo_Total/Ingreso_Total > 0.4, "ALERTA", "OK")`
- Desglose por restaurante
- Generar reporte que va a Carla automáticamente

**Responsable:** Carla Flores (validación)
**Dependencias:** Archivo CV Ejecutado estructurado consistentemente

---

### Resumen Quick Wins

| ID | Conciliación | Complejidad | Días | ROI/mes | Responsable | Dependencia |
|----|--------------|-----------|------|---------|------------|------------|
| **QW1** | BF-C04/05: Alertas Merma | 🟢 Simple | 5 | 3h | Sistemas | Kardex API ❓ |
| **QW2** | BF-C07: Saldo Sig Pos | 🟢 Simple | 3 | 1h | Sistemas | CMNET API ❓ |
| **QW3** | LT-C06: Audit Anuladas | 🟢 Simple | 5 | 1.5h | Sistemas | Satcom/SIAT acceso |
| **QW4** | LT-C04: Dashboard Micros | 🟡 Media | 8 | 5h | Sistemas | Estructura Excel |
| **QW5** | BF-C03: Costo < 40% | 🟢 Simple | 3 | 2h | Sistemas | Archivo estructurado |
| **TOTAL** | | | **24 días** | **12.5h/mes** | | |

**Impacto:** 12.5 horas/mes ahorradas en ~1 mes de implementación

---

## DEPENDENCIAS Y RIESGOS

### Matriz de Dependencias

#### Dependencias Técnicas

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











    subgraph APIs["❓ APIs PENDIENTES"]
        API1["CMNET API"]
        API2["Satcom API"]
        API3["SIAT API"]
        API4["Maitre API"]
    end

    subgraph SIST["SISTEMAS"]
        S1["CMNET"]
        S2["Opera"]
        S3["Satcom"]
        S4["SIAT"]
        S5["Micros"]
        S6["SAP"]
    end

    subgraph PROC["PROCESOS"]
        P1["Extracción Kardex"]
        P2["Conciliación Opera-Satcom"]
        P3["Validación SIAT"]
        P4["Inventario Físico"]
    end

    subgraph PEOPLE["PERSONAS CRÍTICAS"]
        PE1["Carla Flores"]
        PE2["Pamela Mejía"]
        PE3["Nadia Copa"]
    end

    API1 -->|"Depende"| P1
    API1 -->|"Requiere"| S1
    API2 -->|"Depende"| P2
    API3 -->|"Depende"| P3

    P1 -->|"Clave para"| PE1
    P2 -->|"Clave para"| PE2
    P4 -->|"Clave para"| PE3

    S1 -->|"Alimenta"| P1
    S2 -->|"Alimenta"| P2
    S3 -->|"Alimenta"| P2
    S4 -->|"Valida"| P3
    class API1 info
    class API2 info
    class API3 info
    class P1 info
    class P2 info
    class P3 warning
    class S1 info
    class S2 info
    class S3 info
    class S4 info
    class S6 info
    class SIST critical
```

#### Tabla de Dependencias Críticas

| De Conciliación | Depende de | Tipo | Riesgo | Mitigación |
|-----------------|-----------|------|--------|-----------|
| **BF-C01** | CMNET sin API | Técnico | 🔴 CRÍTICO | ❓ Solicitar API a TI |
| **BF-C02** | Inventario físico papel | Proceso | 🔴 CRÍTICO | 📱 Digitalización con app móvil |
| **LT-C01** | Opera-Satcom sin sincronización | Técnico | 🔴 CRÍTICO | ⚠️ Mapeo de folios, luego API |
| **LT-C02** | SIAT validación lenta (24-48h) | Sistémico | 🔴 CRÍTICO | ⚠️ No es controlable |
| **BF-C04, C05** | Carla Flores disponible | Persona | 🟠 ALTO | 👥 Entrenar backup (Contabilidad) |
| **LT-C01-08** | Pamela Mejía disponible | Persona | 🟠 ALTO | 👥 Entrenar backup (Gestión Costos) |
| **BF-C01, LT-C01** | Sistemas/TI para correcciones | Persona | 🟠 ALTO | 📞 SLA de 4h máximo |
| **LT-C07** | Maitre con Operación | Integración | 🟠 ALTO | ❓ Integración Maitre |

---

### Riesgos de Automatización

#### Riesgo 1: Pérdida de Validación Manual 🔴

**Conciliaciones afectadas:** LT-C01, LT-C02, LT-C03, BF-C01

**Problema:**
Si se automatiza sin validación, facturas fraudulentas/duplicadas podrían pasar inadvertidas.

**Mitigación:**
- ✅ Automatizar detección de anomalías
- ✅ Generar reporte de "excepciones" para revisión manual
- ✅ Validación humana solo en casos flagged (20% vs 100%)

**Impacto:** Reduce tiempo 80% manteniendo control

---

#### Riesgo 2: Cambios de Formato en Fuentes 🟠

**Conciliaciones afectadas:** Todas (dependen de Excel/exports)

**Problema:**
Si Satcom o SIAT cambian formato de exportación, scripts fallan sin notificación.

**Mitigación:**
- ✅ Crear schema de validación XML
- ✅ Alertas automáticas si columnas no coinciden
- ✅ Versionamiento de scripts por formato

---

#### Riesgo 3: Dependencia de Sistemas/TI para Correcciones 🔴

**Conciliaciones afectadas:** BF-C01, LT-C01, LT-C02, LT-C03

**Problema:**
Incluso si automatizan, correcciones requieren acceso a sistemas origen (CMNET, Opera, Satcom).

**Mitigación:**
- ✅ Establecer SLA: Correcciones en máximo 4 horas
- ✅ Entrenar personas clave (Carla, Pamela) en interfaces de sistemas
- ✅ Crear procedimiento documentado para correcciones comunes

---

#### Riesgo 4: Falta de Datos Históricos para Validación 🟠

**Conciliaciones afectadas:** BF-C04, BF-C05, LT-C05

**Problema:**
No hay histórico de umbrales (¿merma normal es 2% o 5%?).

**Mitigación:**
- ✅ Analizar datos 2024 para establecer baseline
- ✅ Definir reglas de negocio documentadas con Operaciones + Gerencia
- ✅ Revisión trimestral de umbrales según realidad del negocio

---

#### Riesgo 5: Integridad de Datos en Excel 🟡

**Conciliaciones afectadas:** Todas que usan Excel como intermedio

**Problema:**
Excel tiene limitaciones: máx 1M filas, problemas de precisión decimal, corrupción de fórmulas.

**Mitigación:**
- ✅ Migrar a CSV/JSON para almacenamiento
- ✅ Usar database (SQL Server, PostgreSQL) como fuente
- ✅ Validación de integridad al importar

---

### Plan de Riesgos Resumido

| Riesgo | Severidad | Conciliaciones | Mitigación | Responsable |
|--------|-----------|----------------|-----------|------------|
| Pérdida validación | 🔴 CRÍTICO | LT-C01/02/03, BF-C01 | Reporte excepciones + validación manual | Pamela/Carla + Sistemas |
| Cambios formato | 🟠 ALTO | Todas | Schema + alertas | Sistemas/TI |
| Correcciones lentas | 🔴 CRÍTICO | BF-C01, LT-C01/02/03 | SLA 4h + documentación | Gerencia TI |
| Falta histórico | 🟠 ALTO | BF-C04/05, LT-C05 | Análisis 2024 + reglas | Operaciones + Costos |
| Integridad Excel | 🟡 MEDIO | Todas | Migrar a DB | Sistemas/TI (LP) |

---

## MATRIZ DE RESPONSABILIDADES

### Por Rol y Conciliación

| Persona | Rol | Empresa | Conciliaciones | Horas/mes | Disponibilidad |
|---------|-----|---------|----------------|-----------|----------------|
| **Carla Flores** | Analista Costos | Bolivia Foods | BF-C01, C02, C03, C04, C05, C07, C08 | 21.5h | Dedicada 60% a conciliaciones |
| **Pamela Mejía** | Analista Costos/Conciliaciones | Los Tajibos | LT-C01, C02, C03, C04, C05, C06, C08 | 105h+ | **Dedicada 100% diaria** ⚠️ |
| **Nadia Copa** | Supervisora Operaciones | Bolivia Foods | BF-C02 validación | 1-2h | Coordinación |
| **Equipo Contabilidad (8)** | Contadores | Bolivia Foods | BF-C02 inventario | 24h | Fin de mes (intensivo) |
| **Paula** | Facturación | Los Tajibos | LT-C06 anuladas | 1.5h | Mensual |
| **Patricia + Gerencias** | Operaciones | Los Tajibos | LT-C07 reservas | 10h | Diaria |
| **Gualberto Santillán** | Jefatura Cajas | Los Tajibos | Supervisión LT-C01/02 | Variable | Validación post-Pamela |
| **Gestión Costos** | Análisis | Los Tajibos | LT-C05 SAP | 2h | Mensual |

### Puntos Únicos de Falla

| Persona | Crítica Para | Riesgo Si No está | Alternativa |
|---------|-------------|-------------------|-----------|
| **Carla Flores** | BF-C01/02/03 (14h) | **No se hace conciliación mensual** | ⚠️ Entrenar 1-2 personas Contabilidad |
| **Pamela Mejía** | LT-C01-08 (105h) | **No se cierra día, indefinidas diferencias** | ⚠️ **Urgente:** Formar equipo de 2-3 personas |
| **Equipo TI (Sistemas)** | Correcciones en todos | Demoras de días en ajustes | ⚠️ Establecer SLA + documentar procedimientos |

---

## RESUMEN EJECUTIVO

### Situación Actual

**Bolivia Foods:**
- 21.5 horas/mes de conciliaciones manuales (+ 24h equipo contabilidad)
- Carla Flores es punto único de análisis
- Sin APIs, todas extracciones son manuales (Ctrl+C/V)
- Inventario físico en papel, riesgo de error

**Los Tajibos:**
- 113.5 horas/mes de conciliaciones (casi 2.5 FTE completos)
- **Pamela Mejía dedicada 100% a conciliaciones** (cuello de botella crítico)
- 3 sistemas paralelos (Opera, Satcom, SIAT) sin sincronización
- 8 archivos de conciliación = síntoma de desajustes crónicos
- "Todo el tiempo era el mail de que Pamela falta esto"

### TOP 5 Prioridades

1. **🔴 LT-C01/C02:** Automatizar Opera ↔ Satcom ↔ SIAT (77h/mes en juego)
2. **🔴 BF-C01:** Crear API para extraer Kardex (8h/mes + riesgo reducido)
3. **🔴 LT: Formar equipo** de al menos 2-3 personas backup de Pamela
4. **🟠 BF-C02:** Digitalizar inventario físico con app móvil
5. **🟠 LT-C07:** Integrar Maitre con operación

### Quick Wins Implementables

| Conciliación | ROI | Tiempo | Complejidad |
|---------|-----|--------|------------|
| BF-C04/C05: Alertas Merma | 3h/mes | 5 días | 🟢 Simple |
| BF-C07: Saldo Sig Pos | 1h/mes | 3 días | 🟢 Simple |
| LT-C06: Audit Anuladas | 1.5h/mes | 5 días | 🟢 Simple |
| LT-C04: Dashboard | 5h/mes | 8 días | 🟡 Media |
| BF-C03: Costo < 40% | 2h/mes | 3 días | 🟢 Simple |
| **SUBTOTAL** | **12.5h/mes** | **24 días** | |

**Impacto:** 150 horas/año en 1 mes de implementación

### Dependencias Críticas

⚠️ **Bloqueantes para Automatización:**

1. ❓ ¿Existe API CMNET? (requerido para BF-C01)
2. ❓ ¿Existe integración Opera-Satcom? (requerido para LT-C01)
3. ❓ ¿Maitre tiene API? (requerido para LT-C07)
4. ⚠️ SIAT valida con retraso 24-48h (no es controlable)
5. ⚠️ Sistemas/TI como cuello de botella para correcciones

### Siguiente Pasos

**Corto plazo (1 semana):**
- ☐ Validar disponibilidad de APIs con Sistemas/TI
- ☐ Documentar reglas de negocio (umbrales, workflows)
- ☐ Priorizar entre Quick Wins

**Mediano plazo (2-4 semanas):**
- ☐ Implementar Quick Wins (ganancia 12.5h/mes)
- ☐ Iniciar digitalización inventario BF
- ☐ Comenzar automatización Opera ↔ Satcom (piloto)

**Largo plazo (2-3 meses):**
- ☐ Migración a base de datos centralizada
- ☐ Dashboard unificado para ambas empresas
- ☐ APIs de sincronización automática

---

## NOTACIÓN Y LEYENDA

| Símbolo | Significado |
|---------|-----------|
| 🟢 | Simple - Automatable con scripts simples |
| 🟡 | Media - Requiere reglas de negocio |
| 🔴 | Compleja - Requiere validación humana |
| ⚠️ | Inferencia - Requiere confirmación |
| ❓ | Pendiente - Información incompleta |
| ✅ | Confirmado - Verifi cado |
| ❌ | Rechazado / Bloqueante |
| 🔴 CRÍTICO | Severidad máxima - Acción inmediata |
| 🟠 ALTO | Severidad alta - Resolver 1-2 semanas |
| 🟡 MEDIO | Severidad media - Resolver 1-2 meses |
| ⭐ | ROI muy alto (>20h/mes) |

---

## REFERENCIAS Y ARCHIVOS

**Archivos de conciliación analizados:**
- `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/LOS TAJIBOS/Conciliaciones entre Sistemas (Pamela Mejia)/`
  - xls1. Reporte D110 - Opera .mht (260 MB)
  - xls2. Reporte RB003 - Satcom.xlsx (10,344 filas)
  - xls3. Conciliacion Opera.xlsx (41,078 filas)
  - xls4. Reportes Ventas Octubre 2025.xlsx (13 hojas)
  - xls5. Conciliacion Micros-Simphony.xlsx (10 hojas)
  - xls6. Reporte de Ventas SIAT.xlsx (11,022 filas)
  - xls7. Revision Satcom Vs. SIAT.xlsx (11,029 filas)
  - xls8. Reporte facturas Anuladas.xlsx (91 filas)
  - xls10. Conciliacion de Anuladas.xlsx (94 filas)

**Documentos fuente:**
- `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/transcript_analysis.md`
- `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/excel_inventory.md`
- `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/system_landscape.md`

---

**Documento Status:** ✓ Completado
**Fecha de generación:** 2026-02-02
**Última revisión:** 2026-02-02
**Versión:** 1.0

---

*Documento preparado para: Hub Automatización Financiera GDM*
*Para inquiries: Consultar con Pamela Mejía (Los Tajibos) o Carla Flores (Bolivia Foods)*
