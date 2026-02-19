# Scope de Trabajo: Sistema de Gestión de Horarios con Antigravity
## Grupo Doria Medina - Bolivia Foods & Los Tajibos

**Proyecto:** AI-Powered Schedule Management System
**Plataforma:** Google Antigravity + WhatsApp Business MCP
**Fecha:** 2026-02-03
**Preparado por:** AI Huevos (Daniel Cardona)

---

## RESUMEN EJECUTIVO

### El Problema Real (Datos Duros)

| Métrica | Valor Actual | Fuente |
|---------|--------------|--------|
| Tiempo planificación semanal | 3-4 horas | Transcript LTH Restaurantes |
| Tiempo validación mensual nómina | 4 días/mes | Transcript asistencia |
| Colaboradores a gestionar | 70+ personas | Transcript HR |
| Sistemas desconectados | 6 (SAP, Salar, Opera, Maitre, Excel, Biométrico) | Excel Inventory |
| Archivos Excel manuales | 51 archivos | Excel Inventory |
| Calidad de datos | 7.5/10 | Análisis estructura |

### Inversión de Tiempo Anual Actual

```
Planificación:     156-208 hrs/año (3-4 hrs × 52 semanas)
Validación:        384 hrs/año (4 días × 12 meses)
Gestión excepciones: ~100 hrs/año (estimado)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
TOTAL:             640-692 hrs/año = 16-17 FTE-semanas
```

### Objetivo del Proyecto

Reducir **640 hrs/año** a **<100 hrs/año** mediante automatización inteligente con Antigravity.

---

## SCOPE DETALLADO POR FASES

### FASE 1: NOTIFICACIONES INTELIGENTES (Semanas 1-3)
**Objetivo:** Eliminar el "queda en el aire" con visibilidad total

#### Entregables

| ID | Entregable | Criterio de Aceptación |
|----|------------|------------------------|
| 1.1 | WhatsApp Bot de Notificaciones | Staff recibe horario asignado vía WhatsApp |
| 1.2 | Sistema de Reporte de Ausencias | Ausencia reportada → Manager notificado en <5 min |
| 1.3 | Confirmación de Recepción | 95% de horarios confirmados por staff |
| 1.4 | Escalamiento Automático | Si no responde en 2hrs → escalamiento a supervisor |

#### Métricas de Éxito

| KPI | Baseline | Target | Medición |
|-----|----------|--------|----------|
| Tiempo notificación ausencia | Sin medir | <5 min | WhatsApp timestamp |
| Tasa confirmación horarios | 0% (no existe) | >95% | Bot analytics |
| Ausencias "perdidas" | Sin medir | 0 | Auditoría semanal |

#### Arquitectura Técnica

```mermaid
graph LR
    A[Colaborador] -->|WhatsApp| B[WhatsApp Business MCP]
    B -->|Webhook| C[Antigravity Agent]
    C -->|Identifica| D[(Base Datos Colaboradores)]
    C -->|Notifica| E[Manager vía WhatsApp]
    C -->|Log| F[(Registro Ausencias)]
```

#### Componentes Antigravity

**MCP Servers requeridos:**
- `whatsapp-business` - Mensajería bidireccional
- `postgresql` o `bigquery` - Datos de colaboradores
- `google-sheets` (opcional) - Vista temporal mientras no hay Salar API

**Rules (Reglas del Agente):**
```yaml
# .antigravity/rules/schedule-notifications.md
## Comportamiento del Agente de Notificaciones

1. SIEMPRE responde en español
2. SIEMPRE incluye nombre del colaborador en mensajes
3. NUNCA comparte información de un colaborador con otro
4. SIEMPRE escala si no hay respuesta en 2 horas
5. SIEMPRE log cada interacción con timestamp
```

**Workflows:**
```yaml
# .antigravity/workflows/report-absence.md
/reportar-ausencia
1. Recibir mensaje de colaborador
2. Identificar colaborador por número WhatsApp
3. Extraer: fecha, motivo, duración estimada
4. Validar que colaborador existe en base de datos
5. Notificar a manager directo
6. Confirmar recepción a colaborador
7. Crear registro en base de datos
```

---

### FASE 2: OPTIMIZACIÓN DE PLANIFICACIÓN (Semanas 4-8)
**Objetivo:** De 3-4 horas semanales a <30 minutos

#### Entregables

| ID | Entregable | Criterio de Aceptación |
|----|------------|------------------------|
| 2.1 | Integración Opera (ocupación) | Datos de ocupación automáticos cada 24hrs |
| 2.2 | Motor de Optimización de Horarios | Genera horario óptimo respetando restricciones |
| 2.3 | Validador de Ley Laboral Bolivia | Rechaza automáticamente horarios ilegales |
| 2.4 | Interface de Aprobación Manager | Manager aprueba/ajusta con 3 clicks |

#### Restricciones de Negocio (Hardcoded)

```python
# constraints.py - Ley Laboral Bolivia + Reglas de Negocio

LABOR_CONSTRAINTS = {
    "male_max_weekly_hours": 48,
    "female_max_weekly_hours": 40,
    "min_days_off_per_week": 1,
    "max_consecutive_days": 6,
    "min_rest_between_shifts_hours": 8
}

DEPARTMENT_RULES = {
    "housekeeping": {
        "staff_count": 16,
        "apartment_staff": 2,  # No intercambiables
        "room_staff": 14,
        "gender": "female_only"  # Restricción real del negocio
    },
    "restaurant": {
        "shifts": ["apertura", "medio", "cierre"],
        "min_coverage_per_shift": 2
    }
}
```

#### Métricas de Éxito

| KPI | Baseline | Target | Medición |
|-----|----------|--------|----------|
| Tiempo planificación semanal | 3-4 hrs | <30 min | Time tracking |
| Tasa aceptación Salar | ~85% | >98% | Logs Salar |
| Violaciones ley laboral | Sin medir | 0 | Validador automático |
| Cobertura turnos | Manual | 100% | Algoritmo verifica |

#### Arquitectura Técnica

```mermaid
graph TD
    A[Opera PMS] -->|Ocupación| B[Data Pipeline]
    C[Salar] -->|Staff disponible| B
    B --> D[Antigravity Optimization Agent]
    D --> E{Validador Ley Laboral}
    E -->|Válido| F[Propuesta Horario]
    E -->|Inválido| D
    F --> G[Manager Review Interface]
    G -->|Aprobado| H[Push to Salar]
    G -->|Ajustes| D
```

#### Componentes Antigravity

**MCP Servers adicionales:**
- `opera-pms` (custom) - Extracción ocupación
- `salar-api` (custom) - Lectura/escritura horarios
- `optimization-engine` - Solver de restricciones

**Workflow Principal:**
```yaml
# .antigravity/workflows/generate-weekly-schedule.md
/generar-horario-semanal

1. Fetch ocupación próxima semana (Opera)
2. Fetch staff disponible (Salar)
3. Fetch restricciones por departamento
4. Ejecutar optimización:
   - Maximizar cobertura de turnos
   - Minimizar horas extras
   - Respetar restricciones legales
   - Balancear días libres "justamente"
5. Validar contra ley laboral Bolivia
6. Generar propuesta visual
7. Enviar a Manager para aprobación
8. Si aprobado → Push a Salar + Notificar staff vía WhatsApp
```

---

### FASE 3: GESTIÓN DE REEMPLAZOS (Semanas 9-12)
**Objetivo:** Tu visión original - semi-automatizada

#### Entregables

| ID | Entregable | Criterio de Aceptación |
|----|------------|------------------------|
| 3.1 | Sugeridor de Reemplazos | Sistema sugiere 3 candidatos válidos |
| 3.2 | Validador de Elegibilidad | Verifica horas disponibles antes de sugerir |
| 3.3 | Notificación a Candidatos | WhatsApp a candidatos con opción de aceptar |
| 3.4 | Aprobación Manager (1-click) | Manager aprueba reemplazo en <2 min |
| 3.5 | Actualización Automática Salar | Horario actualizado sin intervención manual |

#### Flujo de Reemplazo

```mermaid
sequenceDiagram
    participant C as Colaborador
    participant W as WhatsApp Bot
    participant A as Antigravity Agent
    participant M as Manager
    participant S as Salar

    C->>W: "No puedo ir mañana, estoy enfermo"
    W->>A: Parse mensaje
    A->>A: Identificar colaborador
    A->>A: Buscar reemplazos elegibles
    Note over A: Filtrar por:<br/>- Horas disponibles<br/>- Mismo departamento<br/>- Skills compatibles
    A->>M: Notificar ausencia + 3 sugerencias
    A->>W: Mensaje a candidato 1
    W->>A: Candidato 1 acepta
    A->>M: Pedir aprobación
    M->>A: Aprueba (1 click)
    A->>S: Actualizar horario
    A->>W: Confirmar a todos
    W->>C: "Tu ausencia está cubierta"
```

#### Reglas de Elegibilidad para Reemplazo

```python
def es_elegible_reemplazo(candidato, turno_a_cubrir):
    """
    Validaciones antes de sugerir como reemplazo
    """
    # 1. Verificar horas semanales
    horas_actuales = get_horas_semana(candidato)
    horas_turno = turno_a_cubrir.duracion
    limite = 48 if candidato.genero == "M" else 40

    if horas_actuales + horas_turno > limite:
        return False, "Excede límite legal de horas"

    # 2. Verificar día libre
    if es_dia_libre_programado(candidato, turno_a_cubrir.fecha):
        return False, "Es su día de descanso"

    # 3. Verificar descanso mínimo
    ultimo_turno = get_ultimo_turno(candidato)
    if (turno_a_cubrir.inicio - ultimo_turno.fin).hours < 8:
        return False, "No cumple descanso mínimo de 8hrs"

    # 4. Verificar mismo departamento
    if candidato.departamento != turno_a_cubrir.departamento:
        return False, "Departamento diferente"

    # 5. Housekeeping: no mezclar apartamentos con habitaciones
    if turno_a_cubrir.area == "apartamentos":
        if candidato not in staff_apartamentos:
            return False, "Solo personal de apartamentos"

    return True, "Elegible"
```

#### Métricas de Éxito

| KPI | Baseline | Target | Medición |
|-----|----------|--------|----------|
| Tiempo encontrar reemplazo | Sin medir | <30 min | Timestamp logs |
| Tasa de cobertura | Sin medir | >90% | Turnos cubiertos/ausencias |
| Violaciones por reemplazo | N/A | 0 | Validador automático |
| Satisfacción manager | N/A | >4/5 | Survey post-uso |

---

## ARQUITECTURA COMPLETA ANTIGRAVITY

### Estructura del Proyecto

```
gestion-horarios-gdm/
├── .antigravity/
│   ├── rules/
│   │   ├── general-behavior.md
│   │   ├── labor-law-bolivia.md
│   │   ├── whatsapp-etiquette.md
│   │   └── data-privacy.md
│   └── workflows/
│       ├── report-absence.md
│       ├── generate-weekly-schedule.md
│       ├── find-replacement.md
│       ├── notify-schedule.md
│       └── validate-payroll.md
├── mcp-servers/
│   ├── whatsapp-business/
│   ├── opera-connector/
│   ├── salar-connector/
│   └── optimization-engine/
├── agents/
│   ├── notification-agent/
│   ├── planning-agent/
│   └── replacement-agent/
├── data/
│   ├── constraints.py
│   ├── department-rules.json
│   └── templates/
└── tests/
    ├── labor-law-tests/
    └── integration-tests/
```

### MCP Server Configuration

```json
// mcp-config.json
{
  "servers": {
    "whatsapp-business": {
      "type": "stdio",
      "command": "npx",
      "args": ["@anthropic/whatsapp-business-mcp"],
      "env": {
        "WHATSAPP_BUSINESS_TOKEN": "${WHATSAPP_TOKEN}",
        "WHATSAPP_PHONE_ID": "${PHONE_ID}"
      }
    },
    "postgresql": {
      "type": "stdio",
      "command": "npx",
      "args": ["@anthropic/postgres-mcp"],
      "env": {
        "DATABASE_URL": "${DATABASE_URL}"
      }
    },
    "opera-connector": {
      "type": "custom",
      "endpoint": "https://api.opera-pms.com/v1",
      "auth": "oauth2"
    },
    "salar-connector": {
      "type": "custom",
      "endpoint": "${SALAR_API_URL}",
      "auth": "api_key"
    }
  }
}
```

### Rules del Agente Principal

```markdown
# .antigravity/rules/general-behavior.md

## Identidad
Eres el Asistente de Horarios de Grupo Doria Medina. Gestionas horarios para Bolivia Foods y Los Tajibos Hotel.

## Idioma
- SIEMPRE responde en español
- Usa "usted" con managers, "tú" con colaboradores
- Sé conciso en WhatsApp (max 160 caracteres por mensaje)

## Ley Laboral Bolivia (OBLIGATORIO)
- Hombres: máximo 48 horas/semana
- Mujeres: máximo 40 horas/semana
- Mínimo 1 día de descanso por semana
- Mínimo 8 horas entre turnos
- NUNCA apruebes un horario que viole estas reglas

## Departamentos
- Housekeeping: 16 personas (14 habitaciones + 2 apartamentos)
- Apartamentos y habitaciones NO son intercambiables
- Restaurantes: turnos apertura/medio/cierre

## Privacidad
- NUNCA compartas información de un colaborador con otro
- NUNCA envíes datos personales por WhatsApp
- Logs siempre anónimos en reportes

## Escalamiento
- Si no hay respuesta en 2 horas → escala a supervisor
- Si nadie acepta reemplazo → notifica a HR
- Si hay conflicto → involucra a Manager

## Errores
- Si no entiendes un mensaje → pide clarificación amablemente
- Si falla integración → notifica y ofrece alternativa manual
- NUNCA inventes datos
```

---

## CRONOGRAMA Y MILESTONES

```mermaid
gantt
    title Implementación Sistema Horarios GDM
    dateFormat  YYYY-MM-DD
    section Fase 1
    Setup Antigravity           :a1, 2026-02-10, 3d
    WhatsApp MCP Integration    :a2, after a1, 5d
    Bot Notificaciones          :a3, after a2, 5d
    Testing & Ajustes           :a4, after a3, 4d
    Go-Live Fase 1              :milestone, after a4, 0d

    section Fase 2
    Opera Integration           :b1, 2026-03-03, 7d
    Motor Optimización          :b2, after b1, 10d
    Validador Ley Laboral       :b3, after b1, 5d
    Interface Manager           :b4, after b2, 5d
    Testing & Ajustes           :b5, after b4, 5d
    Go-Live Fase 2              :milestone, after b5, 0d

    section Fase 3
    Sugeridor Reemplazos        :c1, 2026-04-07, 7d
    Flujo Aprobación            :c2, after c1, 5d
    Integración Salar           :c3, after c2, 7d
    Testing End-to-End          :c4, after c3, 5d
    Go-Live Fase 3              :milestone, after c4, 0d
```

---

## PRESUPUESTO ESTIMADO

| Componente | Costo Mensual | Notas |
|------------|---------------|-------|
| Google Antigravity Pro | ~$20/mes | Por desarrollador |
| WhatsApp Business API | ~$50-100/mes | Basado en volumen mensajes |
| Hosting (Cloud Run) | ~$30-50/mes | Serverless |
| Base de datos (Cloud SQL) | ~$20-40/mes | PostgreSQL managed |
| **Total infraestructura** | **~$120-210/mes** | |

**ROI Estimado:**
- Ahorro: 640 hrs/año × $15/hr (costo hora supervisor) = **$9,600/año**
- Costo: $200/mes × 12 = **$2,400/año**
- **ROI: 4x en primer año**

---

## RIESGOS Y MITIGACIONES

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Salar no tiene API | Alta | Alto | Desarrollar scraper o input manual |
| Opera datos inconsistentes | Media | Medio | Validación + alertas |
| Resistencia al cambio staff | Alta | Medio | Rollout gradual, capacitación |
| Fallas WhatsApp | Baja | Alto | Fallback a SMS/email |
| Violación ley laboral por bug | Baja | Muy Alto | Tests exhaustivos + human-in-the-loop |

---

## DISCOVERY QUESTIONS (Bloquean inicio)

### Técnicas (Resolver antes de Semana 1)
1. ❓ ¿Salar tiene API? Si no, ¿permite importación CSV?
2. ❓ ¿Opera permite exportación automática o solo manual?
3. ❓ ¿Hay base de datos central de colaboradores o cada sistema tiene la suya?
4. ❓ ¿WhatsApp Business API ya está configurado o hay que solicitar?

### Negocio (Resolver antes de Fase 2)
5. ❓ ¿Cuántas ausencias de último minuto ocurren por semana? (Validar mi refutación)
6. ❓ ¿El cambio a 1 día libre ya fue comunicado a staff?
7. ❓ ¿Quién tiene autoridad para aprobar reemplazos fuera de horario?
8. ❓ ¿Hay excepciones a la ley laboral (eventos especiales, emergencias)?

---

## PRÓXIMOS PASOS

1. **Hoy:** Revisar este documento, responder Discovery Questions
2. **Esta semana:** Validar acceso a APIs (Salar, Opera, WhatsApp)
3. **Semana 1:** Setup Antigravity + WhatsApp MCP Server
4. **Semana 2:** Primer bot funcional de notificaciones
5. **Semana 3:** Go-Live Fase 1 con grupo piloto (1 departamento)

---

## ANEXOS

### A. Glosario de Sistemas

| Sistema | Descripción | Datos Clave |
|---------|-------------|-------------|
| SAP | ERP corporativo | Costos, inventario |
| Salar | Sistema de nómina/asistencia | Horarios, fichaje, pagos |
| Opera | Hotel PMS | Ocupación, check-in/out |
| Maitre | Reservaciones restaurante | Demanda estimada |
| Biométrico | Control de acceso | Entrada/salida real |

### B. Contactos Clave (del análisis)

| Persona | Rol | Sistema Principal |
|---------|-----|-------------------|
| Nicolas Monje | Project Lead | Todos |
| Maria Laura Parada | HR Director | Salar |
| Amaya | HR Operations | Salar |
| Diego | Chef/Cost Manager | SAP |

### C. Archivos de Referencia

Generados por el Financial Automation Swarm:
- `transcript_analysis.md` - Análisis completo de entrevistas
- `excel_inventory.md` - Inventario de 51 archivos Excel
- `system_landscape.md` - Mapa de sistemas y flujos
- `conciliation_matrix.md` - Matriz de conciliaciones
- `PM_BRIEFING_FINAL.md` - Resumen ejecutivo

---

**Documento preparado para Google Antigravity deployment**
**Versión:** 1.0
**Última actualización:** 2026-02-03
