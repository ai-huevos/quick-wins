# 📋 TRANSCRIPT ANALYSIS - Agent 1: TRANSCRIPT_MINER

**Source:** `Transcript del proceso.md`
**Meeting:** Comversa - Costos HTJ | 21 Nov 2025 - 9:55 AM
**Duration:** ~58 minutos

---

## 1. PERSONAS IDENTIFICADAS

| Nombre | Rol | Departamento | Responsabilidades |
|--------|-----|--------------|-------------------|
| Paula | Operaciones Turísticas | Finanzas/Operaciones | Genera reportes de cierre turístico, cruza información entre sistemas, valida datos de huéspedes |
| Javier (Javi) | Soporte Técnico / IT | Sistemas | Desarrollo de APIs, conexión a BD, parsing XML, automatización de reportes |
| Daniel Cardona | Consultor Externo | Comversa | Diseña flujos de automatización, identifica oportunidades de mejora |
| Nicolás | ❓ Rol no especificado | ❓ | Subir información a Excel/SharePoint |
| Iván | ❓ Anterior responsable | ❓ | Manejaba marcaciones antes, tuvo problemas con envío de pedidos |
| María Laura | ❓ | ❓ | Recibe comunicaciones de Comversa |

---

## 2. SISTEMAS IDENTIFICADOS

| Sistema | Propósito | Usuarios | Limitaciones Mencionadas |
|---------|-----------|----------|--------------------------|
| **Opera** | PMS - Gestión de propiedades hoteleras | Paula, Front Desk | No exporta pasaportes directamente; requiere entrar perfil por perfil |
| **SIAT** | Sistema de impuestos Bolivia | Paula | "Otro bochicho", se cruza con reporte 13 |
| **Adriscan** | Escáner de documentos de identidad | Front Desk | No actualiza plantillas de pasaportes nuevos; nacionalidades no bolivianas fallan |
| **Base de Datos (SQL Server)** | Almacena reportes procesados | Javier | IP pública disponible, necesita triggers |
| **SharePoint** | ❓ Mencionado como destino original | ❓ | Se descartó por conexión directa a BD |

---

## 3. PROCESOS IDENTIFICADOS

### Proceso Principal: CIERRE TURÍSTICO

```mermaid
flowchart TD
    A[Opera: Descarga Reporte D110] -->|Trigger mensual| B[Local Server]
    B -->|Manual| C[Paula descarga a máquina local]
    D[Opera: Descarga Reporte P112] -->|Trigger mensual| B

    C --> E[Cruce D110 + P112 = Reporte 13]
    E --> F{Datos completos?}
    F -->|No| G[Entrar a Opera perfil por perfil]
    G -->|Nacionalidad + Pasaporte| H[Validación manual]
    H --> I[Reporte 13 completo]
    F -->|Sí| I
    I --> J[Cruce con SIAT]
    J --> K[Presentación Bimestral]
```

**Frecuencia:** Mensual, mes vencido
**Tiempo estimado proceso manual:** No especificado, pero "moroso" por entrada uno por uno
**Presentación:** Bimestral

### Reportes Clave de Opera

| Código | Nombre | Campos Principales | Uso |
|--------|--------|-------------------|-----|
| **D110** | ❓ | Habitación, fecha ingreso/salida | Base para cruce |
| **P112** | ❓ | Nombre, fecha ingreso/salida, número factura | Complementa D110 |
| **AD154** | Policial / Misceláneos Record | Nacionalidad, documento identidad, salida, cuarto | Fuente de pasaportes (diario, no mensual) |
| **Reporte 13** | Consolidado | Nacionalidad, pasaporte, fechas, factura, NF SIAT | Output final para impuestos |

---

## 4. PAIN POINTS (Citas Exactas)

> ⚠️ **"No hay un reporte que pueda cruzarlo para que me dé un 14, digamos, el documento de identidad"** - Paula
> Contexto: El pasaporte debe buscarse manualmente en cada perfil de Opera

> ⚠️ **"Es lo moroso, porque hay que entrar uno por uno"** - Paula
> Contexto: Buscar nacionalidad y pasaporte perfil por perfil

> ⚠️ **"Cuando los registran al parecer a veces equivocan, le ponen bobo, bobo y no es boliviano"** - Paula
> Contexto: Front desk comete errores de nacionalidad en registro

> ⚠️ **"Hay un campo que se llama Counter. Pero no siempre está bien esto"** - Paula
> Contexto: El campo de país/región no es confiable

> ⚠️ **"Los que no tienen nacionalidad, ¿Que onda? Sale vacío. No todas le ponen"** - Participante
> Contexto: Campos incompletos en Opera

> ⚠️ **"Pasaportes nuevos o documentos de identidad nacionales que no están en la base de datos de ellos porque el sistema no los reconoce"** - Javier
> Contexto: Adriscan no tiene actualizadas las plantillas de documentos

> ⚠️ **"El proveedor está prestando un servicio que está incompleto, hoy"** - Daniel
> Contexto: Adriscan no lee todos los documentos correctamente

> ⚠️ **"No se hizo esa solicitud, o sea es algo que necesitamos hacer para poder avanzar en esto"** - Participante
> Contexto: Actualización pendiente con Adriscan

---

## 5. REFERENCIAS DE DATOS

### Reportes Generados
- **Reporte 13:** Consolidado final con nacionalidad, pasaporte, fechas, factura
- **Excel final:** Headers específicos para presentación bimestral

### Información Cruzada
- D110 × P112 → Reporte 13
- Reporte 13 × SIAT → Presentación fiscal

### Validaciones Realizadas
- Número de factura correcto (manual en perfil)
- Nacionalidad coincide con pasaporte
- Fechas de ingreso/salida coherentes

---

## 6. OPORTUNIDADES DE AUTOMATIZACIÓN IDENTIFICADAS EN REUNIÓN

| ID | Oportunidad | Propuesta en Reunión | Complejidad |
|----|-------------|---------------------|-------------|
| 1 | XML → Base de datos directa | Javier ya lo implementa, evita CSV/Excel intermedio | ✅ Implementada |
| 2 | Trigger mensual Opera | Automatizar descarga D110/P112 el día 2-3 de cada mes | Media |
| 3 | Escaneo → BD huéspedes | Cada escaneo de ID llena BD, luego se consulta | Alta - requiere Adriscan |
| 4 | Bypass manual pasaportes | Configurar escáner para guardar en ruta específica | Media - operacional |

---

## 7. PENDIENTES / NEXT STEPS IDENTIFICADOS

- [ ] Solicitar a Adriscan actualización de plantillas de documentos
- [ ] Obtener pantallas de conversaciones con errores de escaneo
- [ ] Configurar trigger mensual de descarga de reportes
- [ ] Validar que Nicolás suba el Excel con headers correctos
- [ ] Resolver caso de Iván (pedidos no llegaron)
- [ ] Resolver caso de María Laura (Comversa Iglesias sin pedidos)

---

## 8. SISTEMAS MENCIONADOS SIN ARCHIVOS

| Sistema | Mencionado | Archivos Disponibles |
|---------|-----------|---------------------|
| Opera | ✅ Extensivamente | ❌ No hay exports directos, solo CSVs procesados |
| SIAT | ✅ Como destino de cruce | ❌ Sin archivos |
| Adriscan | ✅ Como problema | ❌ Sin archivos |
| SharePoint | ✅ Descartado | ❌ N/A |

---

*Generado por Agent 1: TRANSCRIPT_MINER*
