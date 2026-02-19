# 📋 PM BRIEFING - Automatización Cierre Turístico

**Cliente:** Los Tajibos (Grupo Doria Medina)
**Proyecto:** Comversa - Costos HTJ
**Fecha análisis:** 3 Feb 2026
**Fuente:** Transcript reunión 21-Nov-2025 + archivos de proceso

---

## 1. EXECUTIVE SUMMARY

### El Problema
El proceso de **cierre turístico mensual** para cumplimiento fiscal (SIAT) requiere cruzar información de huéspedes entre múltiples sistemas, con un cuello de botella crítico: **buscar pasaportes manualmente perfil por perfil en Opera** (~1,700 registros/mes).

### Métricas Clave

| Métrica | Valor |
|---------|-------|
| Sistemas involucrados | 4 (Opera, SIAT, Adriscan, Excel) |
| Conciliaciones mensuales | 5 tipos |
| Usuarios impactados | 3 (Paula, Javier, Front Desk) |
| Tiempo invertido actual | ~8-10 hrs/mes |
| Registros procesados | ~3,400/bimestre |

### Recomendación
**Enfoque por fases** comenzando con quick wins (automatizar cruces simples) mientras se resuelven dependencias externas (Adriscan, SIAT).

---

## 2. SYSTEM LANDSCAPE

```mermaid
flowchart LR
    subgraph FUENTES["📥 FUENTES"]
        O[Opera PMS]
        A[Adriscan]
    end

    subgraph PROCESO["⚙️ PROCESO"]
        P[Paula<br/>Cruce Manual]
    end

    subgraph DESTINO["📤 DESTINO"]
        S[SIAT]
        E[Excel Final]
    end

    O -->|P112, D110, AD154| P
    A -->|❌ Incompleto| O
    P -->|Manual| S
    P --> E
```

### Tabla de Sistemas

| Sistema | Tipo | Estado Integración |
|---------|------|-------------------|
| Opera PMS | Core | ⚠️ Exports manuales, API en desarrollo |
| SIAT | Gobierno | 🔴 100% manual, sin API conocida |
| Adriscan | Proveedor externo | 🔴 Plantillas desactualizadas |
| BD Comversa | Almacenamiento | 🟢 Javier desarrollando conexión |

### Gaps Críticos
- Opera no exporta pasaportes en reportes estándar
- SIAT sin API de consulta
- Adriscan no lee documentos nuevos

---

## 3. DATA INVENTORY

### Archivos Disponibles

| Archivo | Tipo | Registros | Completitud | Uso |
|---------|------|-----------|-------------|-----|
| Excel Sept-Oct | Output final | 3,418 | 85-99% | Reporte 13 consolidado |
| P112.csv | Opera export | 5,596 | 100% | In-house guests |
| D110.csv | Opera export | 90 | 96% | Guest registration |
| AD154.csv | Opera export | 20,000 | 27% fiscal | Billing/transactions |

### Calidad de Datos

| Issue | Severidad | Impacto |
|-------|-----------|---------|
| D110 solo 90 registros (muestra) | ⚠️ Media | No cubre mes completo |
| AD154 73% sin FiscalBillNo | 🔴 Alta | Dificulta cruce SIAT |
| Formato fechas inconsistente | 🟡 Baja | Requiere normalización |

### Archivos Muestra por Tipo

```
📁 Macroproceso Turístico/
├── 📄 Transcript del proceso.md          (Fuente: Reunión)
├── 📁 Documentos/
│   └── 📊 Borrador información hotelera.xlsx (Output final)
├── 📊 Reporte p112.csv                    (Opera)
├── 📊 D110.csv                            (Opera)
└── 📊 AD154.csv                           (Opera)
```

---

## 4. CONCILIATION MATRIX

| ID | Conciliación | Sistemas | Tiempo | Automatizable | Prioridad |
|----|--------------|----------|--------|---------------|-----------|
| C01 | Cruce P112-D110 | Opera ↔ Opera | 30 min | ✅ Simple | 🟢 Alta |
| C02 | **Enriquecimiento Pasaportes** | Opera ↔ Perfiles | **4-6 hrs** | ⚠️ Alta complejidad | 🔴 Crítica |
| C03 | Cruce Facturas | Excel ↔ AD154 | 1 hr | ✅ Media | 🟡 Media |
| C04 | Validación SIAT | Excel ↔ SIAT | 2 hrs | ❓ Depende API | 🟡 Media |
| C05 | Validación Nacionalidad | Adriscan ↔ Opera | Por check-in | 🔴 Muy Alta | ⚠️ Dependencia |

### Top 5 Flujos Detallados

**C02 - Cuello de botella principal:**
```
Por cada huésped (~1,700/mes):
  1. Abrir Opera
  2. Buscar por Room + Fecha
  3. Entrar perfil individual
  4. Copiar nacionalidad + pasaporte
  5. Pegar en Excel
  ⏱️ ~2-3 segundos × 1,700 = 4-6 horas
```

### Clasificación Complejidad

| Nivel | Criterio | Count |
|-------|----------|-------|
| 🟢 Simple | Mismo formato, identificadores directos | 1 |
| 🟡 Media | Requiere transformación | 1 |
| 🟠 Alta | Lógica de negocio compleja | 1 |
| 🔴 Muy Alta | Excepciones, juicio humano | 2 |

---

## 5. USER STORIES PRIORIZADAS

### Must Have (Bloquea trabajo)

| ID | Story | Criterio Aceptación |
|----|-------|---------------------|
| US-01 | Como Paula, necesito que el cruce P112-D110 sea automático | Script ejecutable que genera archivo cruzado en <1 min |
| US-02 | Como Paula, necesito un reporte de Opera que incluya pasaportes | Identificar si existe reporte o configuración que lo permita |
| US-03 | Como Javier, necesito trigger mensual de descarga | Opera descarga automáticamente el día 2-3 de cada mes |

### Should Have (Ahorra tiempo significativo)

| ID | Story | Criterio Aceptación |
|----|-------|---------------------|
| US-04 | Como Paula, necesito normalización automática de fechas | Todos los archivos usan formato ISO |
| US-05 | Como PM, necesito visibilidad del estado Adriscan | Documento con plantillas faltantes y timeline proveedor |
| US-06 | Como Paula, necesito cruce automático con AD154 | Script que identifica facturas sin FiscalBillNo |

### Nice to Have (Mejoras incrementales)

| ID | Story | Criterio Aceptación |
|----|-------|---------------------|
| US-07 | Como Paula, necesito dashboard de completitud | Visual que muestra % campos llenos por mes |
| US-08 | Como Front Desk, necesito alerta de documentos no leídos | Notificación cuando Adriscan falla |

---

## 6. ROADMAP SUGERIDO

### Fase 1: Quick Wins (Semana 1-2)

| Entregable | Esfuerzo | Impacto |
|------------|----------|---------|
| Script cruce P112-D110 | 4 hrs | Ahorra 30 min/mes |
| Template Excel estandarizado | 2 hrs | Reduce errores |
| Documentar proceso actual (BPMN) | 4 hrs | Base para mejoras |

**Dependencias:** Ninguna
**Riesgo:** Bajo

### Fase 2: Core Integrations (Semana 3-6)

| Entregable | Esfuerzo | Impacto |
|------------|----------|---------|
| Trigger automático Opera → BD | 8 hrs | Elimina descarga manual |
| API interna para consulta pasaportes | 16 hrs | ⚠️ Depende de encontrar reporte Opera |
| Script cruce AD154 | 8 hrs | Automatiza validación facturas |

**Dependencias:**
- Acceso servidor Opera
- Confirmación de reporte con pasaportes

**Riesgo:** Medio (depende de Opera capabilities)

### Fase 3: Hub Centralizado (Semana 7-12)

| Entregable | Esfuerzo | Impacto |
|------------|----------|---------|
| Dashboard estado mensual | 24 hrs | Visibilidad ejecutiva |
| Alertas de data incompleta | 8 hrs | Proactividad |
| Investigación API SIAT | 16 hrs | Desbloquea C04 |
| Negociación Adriscan | N/A | Desbloquea C05 |

**Dependencias:**
- Fases 1-2 completadas
- Contacto con Adriscan
- Investigación gobierno Bolivia

**Riesgo:** Alto (dependencias externas)

---

## 7. RISKS & DEPENDENCIES

### Riesgos

| ID | Riesgo | Probabilidad | Impacto | Mitigación |
|----|--------|--------------|---------|------------|
| R1 | Opera no tiene reporte con pasaportes | Media | 🔴 Alto | Buscar alternativas (API, reportes custom) |
| R2 | Adriscan no actualiza plantillas | Alta | 🔴 Alto | Escalar a gerencia, evaluar alternativas |
| R3 | SIAT no tiene API pública | Alta | ⚠️ Medio | Mantener proceso manual para C04 |
| R4 | Paula no disponible para UAT | Baja | ⚠️ Medio | Documentar proceso, backup person |

### Dependencias Externas

| Dependencia | Owner | Estado | Acción |
|-------------|-------|--------|--------|
| Actualización Adriscan | Proveedor externo | 🔴 Pendiente | Solicitar formalmente con timeline |
| API SIAT | Gobierno Bolivia | ❓ Desconocido | Investigar disponibilidad |
| Acceso servidor Opera | IT Los Tajibos | ⚠️ En proceso | Javier coordinando |

---

## 8. DISCOVERY QUESTIONS

**Antes de cotizar, el PM debe resolver:**

### Técnicas
1. ¿Opera tiene un reporte que incluya pasaporte/documento de identidad?
2. ¿El reporte "Policial" (diario) se puede configurar para mensual?
3. ¿Qué permisos se necesitan para configurar triggers en Opera?
4. ¿La BD de Comversa tiene SLA de disponibilidad?

### Negocio
5. ¿Cuál es el costo actual del tiempo de Paula? (para calcular ROI)
6. ¿Hay penalidades por presentación tardía a SIAT?
7. ¿El proceso aplica a otros hoteles del grupo?

### Proveedor
8. ¿Cuánto cobra Adriscan por actualización de plantillas?
9. ¿Existe SLA con Adriscan? ¿Qué incluye?
10. ¿Hay alternativas a Adriscan en el mercado boliviano?

---

## 9. ANNEXES

### A. Archivos Muestra

| Archivo | Ubicación | Descripción |
|---------|-----------|-------------|
| Transcript | `/mnt/Macroproceso.../Transcript del proceso.md` | Reunión 21-Nov-2025 |
| Excel Final | `/mnt/Macroproceso.../Documentos/Borrador...xlsx` | Output actual |
| P112 | `/mnt/Macroproceso.../Reporte p112.csv` | In-house guests |
| D110 | `/mnt/Macroproceso.../D110.csv` | Guest registration |
| AD154 | `/mnt/Macroproceso.../AD154.csv` | Billing |

### B. Glosario

| Término | Definición |
|---------|------------|
| Opera | PMS (Property Management System) de Oracle para hoteles |
| SIAT | Sistema de Impuestos Bolivia |
| CUF | Código Único de Facturación (Bolivia) |
| PMS | Property Management System |
| Adriscan | Software de escaneo de documentos de identidad |
| Reporte 13 | Consolidado final que Paula genera manualmente |

### C. Contactos por Sistema

| Sistema | Contacto | Rol |
|---------|----------|-----|
| Opera | Javier | IT/Desarrollo |
| Proceso manual | Paula | Operaciones |
| Adriscan | ❓ Pendiente | Proveedor externo |
| SIAT | ❓ N/A | Gobierno |
| Comversa | Daniel Cardona | Consultor |

---

## 10. NEXT STEPS INMEDIATOS

- [ ] **Paula:** Confirmar si existe reporte Opera con pasaportes
- [ ] **Javier:** Completar conexión XML → BD
- [ ] **PM:** Solicitar contacto Adriscan a Los Tajibos
- [ ] **PM:** Investigar API SIAT Bolivia
- [ ] **Daniel:** Validar este documento con stakeholders

---

*Generado por Financial Automation Swarm*
*Fecha: 3 Feb 2026*
