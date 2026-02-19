# SYSTEM LANDSCAPE - Hub Automatización Financiera GDM

**Documento generado:** 2026-02-02
**Basado en:** transcript_analysis.md + excel_inventory.md
**Alcance:** Bolivia Foods + Los Tajibos

---

## 1. TABLA DE SISTEMAS

| Sistema | Empresa | Tipo | Función | Datos | Integraciones | Owner ⚠️ |
|---------|---------|------|---------|-------|---------------|---------|
| **CMNET** | Bolivia Foods | ERP | Inventarios, contabilidad, Kardex | Movimientos almacén, saldos, costo de venta | Ninguna automática ↔ Sistemas/TI | ⚠️ Equipo TI |
| **OPERA** | Los Tajibos | PMS | Property Management System hotelero | Check-in/out, habitaciones, cargos huéspedes, ventas D110 | Excel manual ↔ Satcom ↔ SIAT | ⚠️ Gualberto Santillán (Cajas) |
| **SATCOM** | Los Tajibos | Facturación | Facturación electrónica (MySatcom) | Facturas, detalles ventas, RB003 | Excel manual ↔ Opera ↔ SIAT ↔ Micros | ⚠️ Paula (Facturación) |
| **SIAT** | Institución Fiscal | Validación | Libro de ventas oficial, validación fiscal | archivoVentas, facturas validadas | Excel manual ↔ Opera ↔ Satcom | ⚠️ Estado Boliviano |
| **MICROS-SIMPHONY** | Los Tajibos | POS | Punto de venta restaurantes | Transacciones F&B por restaurante | Excel manual ↔ Satcom | ⚠️ Gerencias Restaurantes |
| **MAITRE** | Los Tajibos | Reservas | Gestión de reservas restaurantes | Reservas web/Instagram/Call Center | Excel manual (sin integración) | ⚠️ Patricia (Hostess) |
| **SAP** | Los Tajibos | Costeo/Nómina | Planificación empresarial | Costos por negocio, presupuestos, nómina 2018-2025 | Excel manual consolidaciones | ⚠️ Gestión Costos |
| **KARDEX** | Bolivia Foods | Inventarios | Gestión de movimientos de almacén | Movimientos, mermas, refacciones, inventario final | CMNET (mismo sistema) | ⚠️ Carla Flores (Costos) |
| **EXCEL** | Ambas | Herramienta | Transformación, reportería, conciliaciones | Todo (CPP, análisis, consolidaciones) | Centro de integración manual | ⚠️ Todos |

---

## 2. DIAGRAMA MERMAID - FLUJO DE DATOS

### 2.1 BOLIVIA FOODS - Proceso Mensual de Costo de Ventas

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











    A["📊 CMNET<br/>(ERP)"] -->|Extracción manual<br/>Ctrl+C/V| B["📑 Excel<br/>Kardex Bruto"]

    B -->|Ordenar columnas<br/>Limpiar datos| C["📋 Excel<br/>Kardex Procesado"]

    C -->|Análisis ítem por ítem| D{"Identificar<br/>Movimientos"}

    D -->|Merma análisis| E["⚠️ MERMA<br/>vs mes anterior"]
    D -->|Refrigerios| F["🥪 REFRIGERIOS<br/>vs mes anterior"]

    E --> G["🔔 Excel Alertas"]
    F --> G

    G -->|Notificar| H["👥 Operaciones<br/>Valida observaciones"]

    H -->|❌ Correcciones| I["🛠️ Sistemas/TI<br/>Modifica CMNET"]
    I -->|Retroalimentación| A

    H -->|✅ OK| J["📦 Inventario<br/>Físico Fin Mes"]

    J -->|Manual paper| K["✓ Contabilidad<br/>Cuenta por restaurante"]

    K -->|Cruzar datos<br/>24 restaurantes| L{"¿Diferencias<br/>Físico ≠ Sistema?"}

    L -->|Sí| I
    L -->|No| M["✓ 3 Reportes<br/>Verificación"]

    M -->|Validación| N{"¿Costo<br/>Venta < 40%?"}

    N -->|Sí ✓| O["📊 Generar<br/>Análisis CPP + USO"]
    N -->|No ❌| P["🔍 Investigar<br/>Volver a conteo"]

    P -->|Ciclo repetido| K

    O -->|Solicitar| Q["🔧 Sistemas/TI<br/>Integración a CMNET"]

    Q -->|Cerrado| R["📈 Reporte Final<br/>a Gerencia"]
    class A info
    class B info
    class C info
    class D warning
    class G warning
    class H warning
    class I critical
    class L critical
    class M info
    class P warning
    class Q critical
    class R success
```

**Flujo Crítico:** CMNET → Excel → Análisis Manual → TI → Reporte (3 días intensivos)

**Pain Points Identificados:**
- ⚠️ Extracción manual Kardex (Ctrl+C/V)
- ⚠️ Análisis ítem por ítem sin automatización
- ⚠️ Dependencia crítica en Sistemas/TI para cambios
- ⚠️ Inventario físico en papel que se transcribe
- ⚠️ Sin alertas automáticas de diferencias

---

### 2.2 LOS TAJIBOS - Proceso Diario de Conciliación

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











    A["🏨 OPERA<br/>D110<br/>(Ventas hoteleras)"] -->|Descarga diaria| B["📊 Excel<br/>Conciliación"]

    C["🍽️ SATCOM<br/>RB003<br/>(POS Restaurantes)"] -->|Descarga diaria| B

    D["💰 SIAT<br/>archivoVentas<br/>(Validación fiscal)"] -->|Descarga diaria| B

    E["🏪 MICROS-SIMPHONY<br/>(Detalles POS)"] -->|Descarga manual| B

    B -->|Cruce automático| F{"¿Opera + Satcom<br/>= SIAT?"}

    F -->|❌ Diferencias| G["🔍 Identificar<br/>Discrepancias"]

    G -->|Análisis manual| H["📋 Buscar<br/>Facturas faltantes<br/>Duplicadas<br/>Anuladas"]

    H -->|Correcciones| I{"¿Corregir<br/>en origen?"}

    I -->|SÍ| J["🔧 Sistemas/TI<br/>o área operativa<br/>corrige en sistema"]

    J -->|Retroalimentación| A
    J -->|Retroalimentación| C
    J -->|Retroalimentación| E

    F -->|✅ Coincide| K["✓ Cerrar Día<br/>Reporte OK"]
    I -->|Resuelto| K

    K -->|Archivo de auditoría| L["📁 Registro<br/>Conciliación"]
    class A info
    class B info
    class C info
    class D warning
    class F info
    class G critical
    class H critical
    class J critical
    class K success
```

**Flujo Crítico:** Opera/Satcom/SIAT → Excel Conciliación → Análisis Manual → Correcciones → Cierre (Diario, Pamela Mejía)

**Pain Points Identificados:**
- ⚠️ Conciliación 100% manual en Excel
- ⚠️ Descargas diarias repetitivas de 4 sistemas
- ⚠️ 8 archivos de conciliación = síntoma de desajustes crónicos
- ⚠️ Sin alertas automáticas de discrepancias
- ⚠️ "Todo el tiempo era el mail de que Pamela falta esto"
- ❓ ¿% de errores humanos vs sistémicos?

---

### 2.3 LOS TAJIBOS - Proceso de Reservas (Branch/Buffet)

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



flowchart LR

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    A["🌐 MAITRE<br/>Web/Instagram<br/>Call Center"] -->|Descarga manual| B["📊 Excel<br/>Planilla Reservas"]

    B -->|Imprime| C["📄 Papel<br/>Planilla Física"]

    C -->|Consulta manual| D["👤 Patricia<br/>Hostess La Terraza"]

    D -->|Ubicar comensales| E["🎫 Confirmación<br/>Admisión clientes"]

    A -->|Última hora| F["⚠️ Reservas NO<br/>en planilla impresa"]

    F -->|Desordenado| E

    E -->|Sin feedback| G["❓ ¿Capacidad?<br/>~180 personas<br/>sin alertas"]

    G -->|Riesgo| H["😰 Overbooking<br/>o subcapacidad"]
    class B info
    class C info
    class F info
    class G warning
    class H critical
```

**Flujo Actual:** Maitre → Excel → Papel Físico → Manual → (Suerte del azar)

**Pain Points Identificados:**
- ⚠️ Sistema Maitre no integrado con operación
- ⚠️ Cero feedback digital a Patricia
- ⚠️ Dependemos "de la suerte del azar"
- ⚠️ Sin alertas de capacidad
- ⚠️ Reservas de última hora no se comunican

---

## 3. STAKEHOLDER MAP

| Persona | Rol | Empresa | Sistemas que usa | Procesos que ejecuta | Pain Points |
|---------|-----|---------|------------------|----------------------|------------|
| **Carla Flores** | Analista Costos - Contabilidad | Bolivia Foods | CMNET, Excel | Costo de ventas mensual, análisis Kardex, conciliaciones | "Mi trabajo es manual", Ctrl+C/V, dependencia TI, ítem por ítem, sin validación automática |
| **Maria Laura Parada** | Consultora Proyecto IA | Bolivia Foods | Documentos, procesos | Levantamiento de procesos, automatización | Visibilidad de oportunidades, documentación de flujos |
| **Estefanía Duque** | Apoyo Proyecto IA | Bolivia Foods | Documentos | Documentación, levantamiento | Apoyo en captura de requisitos |
| **Nadia Copa** | Supervisora Nacional Operaciones | Bolivia Foods | CMNET, Observaciones | Validación de observaciones Kardex | Coordinación con Contabilidad en tiempos de cierre |
| **Equipo Contabilidad (8 personas)** | Contadores | Bolivia Foods | CMNET, Excel, Papel | Conteo físico de inventarios fin de mes | Trabajo intensivo 3 días, validación manual, coordinación |
| **Equipo Sistemas/TI** | Soporte técnico | Bolivia Foods | CMNET | Carga de datos, modificaciones en CMNET | Cuello de botella crítico, dependencia alta |
| **Pamela Mejía** | Analista Costos/Conciliaciones | Los Tajibos | Opera, Satcom, SIAT, Excel, Micros | Conciliación diaria entre 4 sistemas | "Todo el tiempo era el mail", manual 100%, sin automatización |
| **Gualberto Santillán** | Jefatura Cajas Restaurantes | Los Tajibos | Opera, Satcom, Micros | Supervisión cajas, validación ventas | Coordinación con múltiples sistemas |
| **Patricia** | Hostess La Terraza | Los Tajibos | Maitre, Excel, Papel | Gestión reservas, atención clientes | "Dependemos de la suerte", sin feedback digital, planilla obsoleta |
| **Nicolás Monje** | Consultor Proyecto IA | Los Tajibos | Documentos, procesos | Levantamiento de procesos | Mapeo de flujos, identificación de bots |
| **Diego Alcántara** | Alimentos (Terraza, JDA, Nazca) | Los Tajibos | Micros-Simphony, OPERA | Operación restaurantes, entrada de ventas | Múltiples sistemas sin sincronización |
| **Marcelo Chávez** | Gerencia Bebidas (JDA, Cielo) | Los Tajibos | Micros-Simphony, OPERA, SAP | Operación bar/bebidas, costeo | Análisis de costos fragmentado |
| **Juan Pablo Céceres** | Bebidas | Los Tajibos | Micros-Simphony | Operación | Captura de ventas manual |
| **Nicolás Hurtado** | Alimentos/Bebidas (Terraza, Nazca) | Los Tajibos | Micros-Simphony | Operación | Captura de ventas manual |
| **Paula** | Facturación | Los Tajibos | Satcom, Excel | Proceso de facturas | ❓ Detalles de pain points |
| **Luis** | Legal/Contratos | Los Tajibos | Satcom, Documentos | Revisión de contratos, facturas anuladas | ❓ Involucramiento en reconciliaciones |
| **⚠️ Gerencia General** | Decisión | Ambas | SAP, reportes consolidados | Revisión reportes financieros | Reportes fragmentados, Excel ad-hoc |

---

## 4. MAPA DE DEPENDENCIAS

### 4.1 BOLIVIA FOODS - Dependencias Críticas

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





graph LR

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    A["📦 CMNET<br/>(ERP Principal)"]

    B["📑 Excel<br/>Kardex"]

    C["📊 Excel<br/>CPP + Análisis"]

    D["🔧 Sistemas/TI<br/>(Cuello botella)"]

    E["📈 Reporte<br/>Gerencia"]

    F["👥 Operaciones<br/>(Validación)"]

    A -->|"Extracción manual<br/>(CRÍTICO)"| B
    B -->|"Transformación<br/>item por item"| C
    C -->|"Validación"| F
    F -->|"Si hay errores"| D
    D -->|"Modifica CMNET<br/>(Lento)"| A
    C -->|"Consolidado"| E
    class A info
    class B info
    class C info
    class D critical
    class E info
    class F warning
```

**Dependencias Críticas:**
1. ⚠️ **CMNET → Excel:** Extracción manual es cuello de botella (0 APIs)
2. ⚠️ **Excel → Sistemas/TI:** Correcciones requieren intermediario
3. ⚠️ **Sistemas/TI:** Punto único de falla para cambios en CMNET
4. ⚠️ **Inventario Físico:** Proceso manual en papel que retrasa validaciones

**Dónde están los cuellos:**
- Extracción Kardex de CMNET (sin API) = 8 horas manuales
- Análisis ítem por ítem = 16 horas manuales
- Coordinación con Sistemas/TI = variable (horas a días)

---

### 4.2 LOS TAJIBOS - Dependencias Críticas

```mermaid
%%{init: {
  'theme': 'base',
  'themeVariables': {
    'background': '#030102',
    'primaryColor': '#1a1a1a',
    'primaryTextColor': '#FFFFFF',
    'primaryBorderColor': '#FFD826',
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
    'nodeBorder': '#FFD826',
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











    A["🏨 OPERA"]
    B["🍽️ SATCOM/Micros"]
    C["💰 SIAT"]
    D["🌐 MAITRE"]
    E["📊 Excel Conciliación"]
    F["👤 Pamela Mejía<br/>(Análisis manual)"]
    G["🔧 Sistemas/TI<br/>(Correcciones)"]

    A -->|"D110 diario<br/>sin sincronización"| E
    B -->|"RB003 diario<br/>sin sincronización"| E
    C -->|"archivoVentas<br/>sin sincronización"| E
    D -->|"Reservas, Excel manual<br/>(sin integración)"| E

    E -->|"Análisis manual"| F
    F -->|"Si hay errores"| G
    G -->|"Corrige en origen"| A
    G -->|"Corrige en origen"| B
    G -->|"Corrige en origen"| C
    class A info
    class B info
    class C info
    class E info
    class F critical
    class G critical
```

**Dependencias Críticas:**
1. ⚠️ **Opera/Satcom/SIAT paralelos:** 3 sistemas independientes sin sincronización
2. ⚠️ **Excel central:** Todo flujo converge en conciliación manual
3. ⚠️ **Pamela Mejía:** Punto único de análisis (cuello de botella persona)
4. ⚠️ **Sistemas/TI:** Intermediario para correcciones en cualquier sistema
5. ⚠️ **Maitre desconectado:** Reservas en Excel, no integrado con operación

**Dónde están los cuellos:**
- Descarga de 4 sistemas diarios = 1 hora manual
- Análisis de diferencias = 2-3 horas manual
- Correcciones en sistemas origen = 0.5-2 horas coordinación
- Ciclo total = 3.5-6 horas por día de trabajo

**⚠️ Síntoma crítico:** 8 archivos de conciliación = desajustes crónicos sin automatización

---

### 4.3 FLUJO DE DATOS CONSOLIDADO - Ambas Empresas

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






graph TD

    classDef critical fill:#4d1a1a,stroke:#FF6B35,stroke-width:2px,color:#FFFFFF
    classDef warning fill:#4d4d00,stroke:#FFD826,stroke-width:2px,color:#FFFFFF
    classDef success fill:#0a4d2a,stroke:#10B981,stroke-width:2px,color:#FFFFFF
    classDef info fill:#1a1a2a,stroke:#3988FF,stroke-width:2px,color:#FFFFFF











    subgraph BF["BOLIVIA FOODS"]
        BF1["CMNET ERP"]
        BF2["Excel Transformación"]
        BF3["Reportes Gerencia"]
    end

    subgraph LT["LOS TAJIBOS"]
        LT1["Opera + Satcom + SIAT"]
        LT2["Excel Conciliación"]
        LT3["SAP (Costos)"]
        LT4["Reportes Gerencia"]
    end

    subgraph COMMON["🔴 DEPENDENCIA COMÚN"]
        COM1["EXCEL (Centro de integración manual)"]
        COM2["Sistemas/TI (Correcciones)"]
        COM3["Manual reviews (Personas críticas)"]
    end

    BF1 -->|Sin API| BF2
    BF2 -->|Análisis| BF3
    BF1 -.->|Correcciones| COM2

    LT1 -->|Sin sincronización| LT2
    LT3 -->|Consolidado manual| LT2
    LT2 -->|Validado| LT4
    LT1 -.->|Correcciones| COM2

    BF2 --> COM1
    LT2 --> COM1
    COM1 --> COM3
    COM3 --> COM2
    class BF1 info
    class BF2 info
    class BF3 info
    class COM1 critical
    class COM2 critical
    class COM3 critical
    class LT1 info
    class LT2 info
    class LT3 info
    class LT4 info
```

---

## 5. INTEGRACIÓN Y DEPENDENCIAS ENTRE SISTEMAS

### 5.1 Matriz de Integraciones

| Sistema A | Sistema B | Tipo Integración | Frecuencia | ⚠️ Status |
|-----------|-----------|------------------|-----------|---------|
| CMNET | Sistemas/TI | Manual (tickets) | Post-análisis | ❌ No automática |
| OPERA | Satcom | Excel manual | Diaria | ❌ No automática |
| Satcom | SIAT | Excel manual | Diaria | ❌ No automática |
| OPERA | SIAT | Excel manual | Diaria | ❌ No automática |
| Satcom | Micros | ❓ Integración limitada | Diaria | ❓ Parcial |
| Maitre | Operación | Excel + Papel | Diaria | ❌ No automática |
| SAP | Reportes | Excel consolidado | Mensual | ❌ Manual |
| KARDEX | CMNET | Sistema integrado | Real-time | ✓ Integrada |

---

## 6. PROBLEMAS DE CALIDAD DE DATOS

### 6.1 Bolivia Foods

| Problema | Archivo | Severidad | Impacto |
|----------|---------|-----------|---------|
| Extracción manual Kardex | 2. Kardex Octubre 2025.xlsx | 🔴 CRÍTICO | 8h/mes riesgo de error |
| Hojas sin documentación | REV, MERMA, REFRIGERIO | 🟠 ALTO | Confusión interpretación |
| Inventario aislado | Inventario Final Ballivian | 🟠 ALTO | Divergencia datos |
| CV Ejecutado sin auditoría | CV Ejecutado Oct 2025.xlsx | 🟠 ALTO | Imposible auditar cálculos |
| Período limitado | Solo Oct 2025 | 🟡 MEDIO | Análisis de tendencias incompleto |
| Proveedores no integrado | Histórico 2024-2025 | 🟡 MEDIO | Análisis fragmentado costos |

### 6.2 Los Tajibos

| Problema | Archivo/Sistema | Severidad | Impacto |
|----------|-----------------|-----------|---------|
| Triplicación sistemas | Opera + Satcom + SIAT | 🔴 CRÍTICO | 8 conciliaciones manuales |
| Períodos inconsistentes | 2025-XXXXX contiene 2018-2024 | 🔴 CRÍTICO | Análisis de tendencias distorsionado |
| Datos redundantes dinámicos | Hojas con _xlnm._FilterDatabase | 🟠 ALTO | Inconsistencia análisis |
| Conciliaciones crónicas | 8 archivos validación | 🟠 ALTO | Síntoma desajustes continuos |
| Facturas anuladas desintegradas | Aisladas del flujo | 🟠 ALTO | Registros fiscales incompletos |
| Estructura heterogénea reportes | Reportes por negocio | 🟠 ALTO | Imposible consolidación automática |
| Sin versionamiento | Archivos sin fecha actualización | 🟡 MEDIO | Decisiones con datos obsoletos |

---

## 7. QUICK WINS IDENTIFICADOS (Oportunidades de Automatización)

### 7.1 Bolivia Foods

**Bot Extracción Kardex** (CRÍTICO)
- Automatizar Ctrl+C/V desde CMNET a Excel estructurado
- Estimado: 8 horas/mes → 30 minutos
- API CMNET: ❓ Pendiente confirmar

**Alertas Automáticas** (ALTO)
- Notificar cuando merma > umbral histórico
- Notificar cuando costo > 40%
- Integración: CMNET → Email/Dashboard

**Cruce Automático Inventario Físico** (ALTO)
- Digitalizar conteo (App móvil + OCR)
- Comparar vs sistema automáticamente
- Reducir: Manual paper → Digital sync

---

### 7.2 Los Tajibos

**Dashboard Conciliaciones** (CRÍTICO)
- Unificar Opera/Satcom/SIAT en vista única
- Alertas automáticas de diferencias
- Estimado: 6 horas/día → 30 minutos

**Conciliación Automática Diaria** (ALTO)
- Script que compare sistemas automáticamente
- Identificar diferencias sin intervención manual
- Reducir: 8 archivos → 1 reporte automático

**Integración Maitre → Operación** (ALTO)
- Conectar reservas con alerta de capacidad
- Feedback digital a Patricia en tiempo real
- Eliminar: Excel + Papel impreso

---

## 8. ESTADÍSTICAS DE VOLUMEN

### Bolivia Foods
- **Restaurantes:** 24
- **Almacenes:** ~39
- **Items manejados:** Cientos
- **Frecuencia análisis:** Mensual (3 días intensivos)
- **Personas involucradas:** 16+ (Contabilidad, Operaciones, TI, Gerencia)

### Los Tajibos
- **Restaurantes:** 6 (La Terraza, JDA, Nazca, Cielo, Nina, La Suisse)
- **Sistemas paralelos:** 3 (Opera, Satcom, SIAT)
- **Archivos de conciliación:** 8 (síntoma de desajustes)
- **Frecuencia análisis:** Diaria
- **Personas involucradas:** 15+ (Operaciones, Costos, Cajas, Restaurantes, TI)

---

## 9. CLASIFICACIÓN DE RIESGOS

### 🔴 CRÍTICO (Acción inmediata)
1. Extracción manual Kardex sin API
2. Conciliación 100% manual en Los Tajibos (3.5-6h/día)
3. Sistemas/TI como cuello de botella para correcciones
4. Triplicación de sistemas sin sincronización (Opera/Satcom/SIAT)

### 🟠 ALTO (Resolver en 1-2 semanas)
1. Análisis ítem por ítem sin automatización
2. Inventario físico en papel que se transcribe
3. 8 archivos de conciliación = falta integración
4. Maitre desconectado de operación
5. Sin alertas automáticas de diferencias

### 🟡 MEDIO (Resolver en 1-2 meses)
1. Hojas de datos sin documentación
2. Períodos históricos sin segregación
3. Reportes por negocio heterogéneos
4. Sin versionamiento de archivos

---

## 10. PROPIETARIOS DE DATOS (⚠️ Inferidos)

| Empresa | Dato | Owner ⚠️ | Rol |
|---------|------|---------|-----|
| Bolivia Foods | CMNET Kardex | ⚠️ Equipo TI + Carla Flores | Entrada/Análisis |
| Bolivia Foods | Costo de Ventas | ⚠️ Carla Flores | Propietario principal |
| Bolivia Foods | Inventario Físico | ⚠️ Nadia Copa + Equipo Contabilidad | Ejecución/Validación |
| Los Tajibos | Opera (Ventas hoteleras) | ⚠️ Gualberto Santillán | Operación Cajas |
| Los Tajibos | Satcom (Facturas) | ⚠️ Paula | Facturación |
| Los Tajibos | SIAT (Validación fiscal) | ⚠️ Área Legal/Luis | Cumplimiento |
| Los Tajibos | Micros (POS) | ⚠️ Gerencias Restaurantes | Operación |
| Los Tajibos | Maitre (Reservas) | ⚠️ Patricia | Hostess/Recepción |
| Los Tajibos | Conciliación Diaria | ⚠️ Pamela Mejía | Analista Costos |
| Los Tajibos | Costeo SAP | ⚠️ Gestión Costos | Análisis |

---

## 11. PENDIENTES DE CONFIRMAR (❓)

1. ¿Existe API de CMNET para extraer datos automáticamente?
2. ¿Qué % de diferencias en conciliaciones son errores humanos vs sistémicos?
3. ¿Cuántas horas/mes dedica cada persona a conciliaciones/análisis manual?
4. ¿Hay SLAs internos para respuesta de Sistemas/TI?
5. ¿Maitre tiene API o solo exporta Excel?
6. ¿Satcom puede recibir datos automáticamente de Opera?
7. ¿Existe versionamiento o control de cambios en archivos críticos?
8. ¿Cuál es la fuente de verdad oficial para ventas (Opera, Satcom o SIAT)?
9. ¿Hay documentación de reglas de negocio (ej: qué es merma válida)?
10. ¿Existen SLAs de actualización de reportes o son ad-hoc?

---

## 12. SÍNTESIS EJECUTIVA

### Situación Actual

**Bolivia Foods:** Proceso mensual de costo de ventas 100% manual (3 días intensivos), con Carla Flores como punto crítico. CMNET sin API, análisis ítem por ítem en Excel, dependencia alta en Sistemas/TI para correcciones.

**Los Tajibos:** Conciliación diaria de 3-6 horas entre 3 sistemas paralelos (Opera/Satcom/SIAT), con Pamela Mejía como punto único de análisis. 8 archivos de conciliación indican falta de integración automática. Maitre desconectado de operación.

### Impacto Actual
- **Bolivia Foods:** 3 días/mes de trabajo manual, 16+ personas involucradas, alto riesgo de error humano
- **Los Tajibos:** 18-30 horas/mes de conciliación, ciclo de 3-6 horas/día, dependencia de personas
- **Ambas:** Excel es pegamento central, cero integraciones automáticas entre sistemas

### Oportunidades
- **Corto plazo:** Bots de extracción, alertas automáticas, dashboards
- **Mediano plazo:** Integraciones API, conciliación automática
- **Largo plazo:** Data warehouse centralizado, reglas de negocio automatizadas

---

## 13. REFERENCIAS Y DOCUMENTACIÓN

- **Fuente 1:** transcript_analysis.md (2026-02-02)
  - Análisis de 8 transcripciones de entrevistas
  - Personas, sistemas, procesos descritos

- **Fuente 2:** excel_inventory.md (2026-02-02)
  - Análisis de 45 archivos Excel
  - Mapeo de sistemas, dependencias, problemas de calidad

---

**Documento Status:** ✓ Completado
**Notación:** ⚠️ = Inferido | ❓ = Pendiente confirmar | 🔴/🟠/🟡 = Severidad
**Última actualización:** 2026-02-02

