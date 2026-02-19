# TRANSCRIPT ANALYSIS - Hub Automatización Financiera GDM
## Análisis de Transcripciones: Bolivia Foods + Los Tajibos

---

## 1. PERSONAS Y ROLES IDENTIFICADOS

### Bolivia Foods (BF)
| Persona | Rol | Responsabilidades |
|---------|-----|-------------------|
| Carla Flores | Analista de Costos - Contabilidad | Costo de ventas, análisis de Kardex, conciliaciones |
| Maria Laura Parada | Proyecto IA (Consultora) | Levantamiento de procesos, automatización |
| Estefanía Duque | Proyecto IA | Apoyo en documentación |
| Nadia Copa | Supervisora Nacional Operaciones | Validación de observaciones Kardex |
| Equipo Contabilidad (8 personas) | Contadores | Apoyo en conteo físico inventarios |
| Equipo Sistemas/TI | Soporte técnico | Carga de datos, modificaciones en CMNET |

### Los Tajibos (LTH)
| Persona | Rol | Responsabilidades |
|---------|-----|-------------------|
| Pamela Mejía | Analista Costos/Conciliaciones | Conciliación entre sistemas (Opera, Satcom, SIAT) |
| Gualberto Santillán | Jefatura Cajas Restaurantes | Supervisión cajas, validación ventas |
| Patricia | Hostess La Terraza | Gestión reservas, atención clientes |
| Nicolás Monje | Proyecto IA (Consultor) | Levantamiento de procesos |
| Diego Alcántara | Alimentos (Terraza, JDA, Nazca) | Operación restaurantes |
| Marcelo Chávez | Gerencia Bebidas (JDA, Cielo) | Operación bar/bebidas |
| Juan Pablo Céceres | Bebidas | Operación |
| Nicolás Hurtado | Alimentos/Bebidas (Terraza, Nazca) | Operación |
| Paula | Facturación | Proceso facturas (mencionada) |
| Luis | Legal/Contratos | Revisión contratos (mencionado) |

---

## 2. SISTEMAS MENCIONADOS

### Sistema Principal - CMNET
- **Empresa:** Bolivia Foods
- **Función:** ERP de inventarios, contabilidad, Kardex
- **Módulos:** Almacenes, Contabilidad, Reportes
- **Outputs:** Kardex (archivo plano), Saldo Significante Positivo, Costo de Venta por Sucursal
- **Limitaciones:** Sin acceso directo para contabilidad, requiere TI para modificaciones

### Sistema Hotelero - OPERA
- **Empresa:** Los Tajibos
- **Función:** PMS (Property Management System) hotelero
- **Datos:** Check-in/out, habitaciones, cargos huéspedes
- **Reportes:** D110 (reporte diario)

### Sistema de Facturación - SATCOM (MySatcom)
- **Empresa:** Los Tajibos
- **Función:** Facturación electrónica
- **Reportes:** RB003
- **Integración:** Requiere conciliación manual con Opera y SIAT

### Sistema Impuestos - SIAT
- **Institución:** Servicio de Impuestos Bolivia
- **Función:** Libro de ventas oficial, validación fiscal
- **Reportes:** archivoVentas (exportable)
- **⚠️ Pain point:** Diferencias frecuentes con sistemas internos

### POS Restaurantes - MICROS-SIMPHONY
- **Empresa:** Los Tajibos
- **Función:** Punto de venta restaurantes
- **Ubicación:** La Terraza, Jardín de Asia, Nazca, Cielo, Nina, La Suisse
- **Integración:** Requiere conciliación con Satcom

### Sistema Reservas - MAITRE (Meitre)
- **Empresa:** Los Tajibos
- **Función:** Gestión de reservas restaurantes
- **Canales:** Web, Instagram, Call Center
- **⚠️ Pain point:** Información no siempre accesible en tiempo real para operación

### Herramienta Universal - EXCEL
- **Uso:** Ambas empresas, intensivo
- **Función:** Transformación datos, tablas dinámicas, conciliaciones, reportes
- **⚠️ Pain point:** Todo pasa por Excel, alta dependencia

---

## 3. PROCESOS DESCRITOS

### 3.1 Proceso Costo de Ventas - Bolivia Foods (Mensual, ~3 días)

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











    A[Operaciones confirma cierre movimientos] --> B[Extraer Kardex de CMNET]
    B --> C[Ctrl+C/V a Excel + ordenar columnas]
    C --> D[Identificar movimientos: I, IS, P, etc]
    D --> E[Separar Mermas + analizar vs mes anterior]
    D --> F[Separar Refrigerios + analizar]
    E --> G[Notificar alertas a Operaciones]
    F --> G
    G --> H{Operaciones valida}
    H -->|Correcciones| I[Solicitar cambios a Sistemas]
    H -->|OK| J[Participar inventario físico fin de mes]
    J --> K[Cruzar físico vs sistema por restaurante x24]
    K --> L{Diferencias?}
    L -->|Sí| I
    L -->|No| M[Ejecutar 3 reportes verificación]
    M --> N{Costo venta < 40%?}
    N -->|Sí| O[Solicitar integración a Sistemas]
    N -->|No| P[Investigar y volver a K]
    O --> Q[Generar análisis CPP + Uso]
    Q --> R[Reporte a Gerencia]
    class A info
    class B info
    class C info
    class D warning
    class E warning
    class F warning
    class G warning
    class H warning
    class I critical
    class K warning
    class L critical
    class M info
    class O critical
    class P warning
    class R info
```

**Tiempo:** 3 días intensivos post-cierre
**Actores:** Contabilidad → Operaciones → Sistemas → Gerencia
**Volumen:** 24 restaurantes, ~39 almacenes, cientos de ítems

### 3.2 Proceso Conciliación Diaria - Los Tajibos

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











    A[Opera D110] --> D[Excel Conciliación]
    B[Satcom RB003] --> D
    C[SIAT archivoVentas] --> D
    E[Micros-Simphony] --> D
    D --> F{Cruzan?}
    F -->|No| G[Identificar diferencias]
    G --> H[Buscar facturas faltantes/duplicadas]
    H --> I[Corregir en sistema origen]
    F -->|Sí| J[Cerrar día]
    class A info
    class B info
    class C info
    class D info
    class F success
    class G critical
    class H critical
    class J success
```

**Frecuencia:** Diaria
**Actores:** Pamela Mejía + Área Costos
**⚠️ Pain point:** "Todo el tiempo era el mail de que Pamela falta esto"

### 3.3 Proceso Reservas Branch/Buffet - Los Tajibos

**Flujo actual:**
1. Reservas entran por Maitre (web/Instagram/Call Center)
2. Se descargan a Excel e imprimen
3. Patricia (Hostess) usa planilla física para ubicar comensales
4. Grupos de última hora no están en planilla impresa
5. Capacidad ~180 personas, sin alertas de overbooking

**⚠️ Pain point:** "dependemos de la suerte del azar"

---

## 4. PAIN POINTS (Citas Textuales)

### Bolivia Foods - Carla Flores

| Categoría | Cita | Impacto |
|-----------|------|---------|
| **Proceso Manual** | "mi trabajo acá, perdón, es manual" | Alto tiempo de procesamiento |
| **Copia de datos** | "es un control c, control b, ordenar por columnas" | Riesgo de error humano |
| **Dependencia de TI** | "no tengo accesos, ellos me colaboran cambiando el saldo" | Cuellos de botella |
| **Granularidad** | "es ítem por ítem, salida por salida" | Proceso tedioso |
| **Confianza** | "Es confiar en mí, por eso muchas veces prefiero hacerlo manualmente" | Sin validación automática |
| **Verificación triple** | "yo me auto aseguro, me reaseguro con dos, tres reportes" | Duplicación de esfuerzo |
| **Sistema presta stock** | "nuestro sistema es tan bonito que cuando necesita 100 panes pero solo tenía 50, el sistema le presta" | Datos inconsistentes |
| **Deseo de mejora** | "esto de la IA y el cloud me pueden ayudar a simplificar esos tiempos" | Apertura a automatización |

### Los Tajibos - Varios

| Categoría | Cita | Fuente |
|-----------|------|--------|
| **Errores conciliación** | "Y aquí hay errores... consolidaciones y de los errores más" | Gestión Costos LTH |
| **Proceso manual** | "Lo hago manual porque no tengo un sistema" | Gestión Costos LTH |
| **Demoras** | "que ahí es donde demora, si lo mandamos a legal demora bastante" | Gestión Costos LTH |
| **Pérdida tiempo** | "es una de pérdida de tiempo" | Gestión Costos LTH |
| **Errores operativos** | "sí a veces puede ser error operativo... cantidad de errores" | Gestión Costos LTH |
| **Reservas sin info** | "dependemos de la de la suerte del azar" | Restaurantes LTH |
| **Sin feedback digital** | "aquí no tenemos es el feedback en digital" | Restaurantes LTH |
| **Problemas costos** | "pues va a estar el problema del costo" | Bot Comprobantes LTH |
| **Demoraban 3-4 horas** | "lo que los chicos demoraban 3-4 horas" | Bot Comprobantes LTH |

---

## 5. DATOS Y REPORTES MENCIONADOS

### Bolivia Foods
| Reporte | Sistema | Frecuencia | Uso |
|---------|---------|------------|-----|
| Kardex movimientos | CMNET | Mensual | Base para todo análisis |
| Saldo Significante Positivo | CMNET | Mensual | Detectar anomalías inventario |
| Costo de Venta por Sucursal y G.Producto | CMNET | Mensual | Verificación pre-cierre |
| Análisis CPP (Costo Promedio Ponderado) | Excel | Mensual | Comparativo gestiones |
| Análisis Uso por ítem | Excel | Mensual | Variaciones consumo |

### Los Tajibos
| Reporte | Sistema | Frecuencia | Uso |
|---------|---------|------------|-----|
| D110 | Opera | Diario | Ventas hoteleras |
| RB003 | Satcom | Diario | Facturación |
| archivoVentas | SIAT | Diario | Libro ventas fiscal |
| Reporte Restaurantes | Micros | Diario | Ventas F&B |
| Facturas Anuladas | Satcom/SIAT | Mensual | Conciliación |
| Antigüedad saldos proveedores | ❓ | Mensual | Cuentas por pagar |

---

## 6. HALLAZGOS CLAVE

### ⚠️ Inferidos (requieren confirmación)
- La integración Opera ↔ Satcom ↔ SIAT NO es automática
- El inventario físico de BF se hace en papel y luego se transcribe
- No hay alertas automáticas de diferencias entre sistemas
- El rol de Sistemas/TI es crítico pero crea dependencias
- Excel es el "pegamento" entre todos los sistemas

### ❓ Pendiente de confirmar
- ¿Existe API de CMNET para extraer datos?
- ¿Qué % de diferencias en conciliaciones son errores humanos vs sistémicos?
- ¿Cuántas horas/mes dedica cada persona a conciliaciones?
- ¿Hay SLAs internos para respuesta de Sistemas?
- ¿Maitre tiene API o solo exporta Excel?
- ¿Satcom puede recibir datos automáticamente de Opera?

---

## 7. OPORTUNIDADES DE AUTOMATIZACIÓN DETECTADAS

### Quick Wins (Alto impacto, baja complejidad)
1. **Bot extracción Kardex** - Automatizar Ctrl+C/V a Excel estructurado
2. **Alertas automáticas** - Notificar cuando merma > umbral o costo > 40%
3. **Cruce automático inventario** - Físico digitalizado vs sistema
4. **Dashboard conciliaciones LTH** - Vista unificada Opera/Satcom/SIAT

### Integraciones (Mediano plazo)
1. **Pipeline CMNET → Excel/Dashboard** - Eliminar copias manuales
2. **Conciliación automática sistemas LTH** - Identificar diferencias sin intervención
3. **Digitalización inventario físico** - App móvil con OCR

### Hub Centralizado (Largo plazo)
1. **Data warehouse** - Consolidar todas las fuentes
2. **Reglas de negocio automatizadas** - CPP, límites, alertas
3. **Reportería self-service** - Dashboards por rol

---

*Documento generado: AGENT 1 - TRANSCRIPT_MINER*
*Fecha: 2026-02-02*
