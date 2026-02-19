# Transformation Briefing
## Call Center - Los Tajibos & Comversa
### Fecha: 4 Febrero 2026

---

## 1. Executive Summary

### The Opportunity

El Call Center de Grupo Los Tajibos opera como hub de reservas para 5 restaurantes y hospedaje del hotel, atendiendo principalmente vía WhatsApp. Los procesos actuales dependen de sistemas fragmentados (Meitre, Opera, Excel) sin integración, generando trabajo manual repetitivo, shadow systems, y pérdida de visibilidad sobre conversión y atribución de marketing.

### Key Metrics

| Metric | Value |
|--------|-------|
| Sistemas involucrados | 7 (Meitre, Opera, SIP, Excel, WhatsApp, Email, RRSS) |
| Procesos mapeados | 6 principales |
| Clientes en Meitre | 68,440 registros (4 restaurantes) |
| Transacciones SIP/mes | ~224 pagos QR |
| Canales atendidos | 4 (WhatsApp principal, RRSS, Email, Teléfono limitado) |
| Shadow systems | 2 (Excel control sobreventa, Excel cotizaciones) |

### Recommended Approach

**Fase 1 (Quick Wins)**: Implementar auto-respuestas WhatsApp y FAQ bot para reducir carga repetitiva del CC. Migrar Excel a herramienta compartida.

**Fase 2 (Foundation)**: Configurar Meitre con mapas de mesa para JDA/Cielo SCZ eliminando Excel dual. Crear cotizador automático hospedaje.

**Fase 3 (Integration)**: WhatsApp Business API para automatización. Unificar visión de cliente entre servicios.

---

## 2. Current State

### System Landscape

```mermaid
flowchart TB
    subgraph Canales["Canales de Entrada"]
        WA[WhatsApp<br/>Principal]
        RRSS[Redes Sociales]
        Email[Email]
        Tel[Teléfono ⚠️]
    end

    subgraph CC["Call Center"]
        Agentes[Agentes CC]
    end

    subgraph Restaurantes["Reservas Restaurantes"]
        Meitre[Meitre<br/>4 instancias]
        ExcelJDA[Excel CC<br/>Control sobreventa]
    end

    subgraph Hospedaje["Reservas Hospedaje"]
        Opera[Opera PMS]
        ExcelCot[Excel<br/>Cotizaciones]
        Ventas[Dpto. Ventas]
    end

    subgraph Pagos["Pagos"]
        SIP[SIP QR<br/>~80%]
        Link[Link pagos<br/>~20%]
    end

    WA --> Agentes
    RRSS --> WA
    Email --> Agentes

    Agentes --> Meitre
    Agentes --> ExcelJDA
    Agentes --> Opera
    Opera --> ExcelCot
    ExcelCot --> WA
    Agentes --> SIP
    Agentes --> Ventas
    Ventas --> Link

    style ExcelJDA fill:#ffd93d
    style ExcelCot fill:#ffd93d
```

### System Inventory

| System | Type | Users | Data | Status |
|--------|------|-------|------|--------|
| Meitre | Reservation | CC, Anfitrionas | 68K clientes, reservas | ✅ Funcional, 4 instancias |
| Opera | PMS | CC, Ventas | Disponibilidad, tarifas | ✅ Funcional |
| SIP | Payments | CC | Pagos QR | ✅ Funcional, verificación manual |
| Excel CC (JDA) | Shadow | CC | Control sobreventa | ⚠️ Workaround |
| Excel Cotizador | Shadow | CC | Conversiones hospedaje | ⚠️ Workaround |
| WhatsApp | Communication | CC | Conversaciones | ⚠️ Sin integración |

### Identified Gaps

- ❌ **No integración WhatsApp → Sistemas**: Todo es copy-paste manual
- ❌ **Meitre sin mapa mesas** (JDA, Cielo SCZ): Requiere Excel paralelo
- ❌ **No CRM unificado**: Cliente es diferente en cada servicio
- ❌ **No atribución**: Sin tracking de fuente de leads
- ❌ **Verificación pagos manual**: Abrir SIP por cada transacción
- ❌ **Proceso hospedaje con cuello de botella**: Email a Ventas para confirmar

---

## 3. Process Analysis

### Key Processes Mapped

| Process | Owner | Frequency | Time | Pain Level |
|---------|-------|-----------|------|------------|
| Reserva restaurante | CC | Alta (diario) | 5-10 min | ⚠️ Medium |
| Reserva hospedaje | CC + Ventas | Media | 10 min - días | 🔴 High |
| Verificación pago SIP | CC | Por transacción | 2-5 min | ⚠️ Medium |
| Reconfirmación asistencia | Anfitriona/CC | Diario | Variable | ⚠️ Medium |
| FAQ/Consultas generales | CC | Alta | 2-5 min | 🔴 High (repetitivo) |
| Post-checkout | CC | Baja | Variable | 🟢 Low |

### Critical Flow: Reserva Hospedaje

```mermaid
flowchart TD
    A[Cliente contacta WA] --> B[CC solicita datos]
    B --> C[Verificar Opera]
    C --> D[Convertir en Excel]
    D --> E[Enviar cotización WA]
    E --> F{Cliente decide}
    F -->|Acepta| G{Pago}
    F -->|Demora| H[⚠️ Tarifa puede variar]
    H --> D
    G -->|QR| I[Cliente paga]
    G -->|Link| J[Ventas genera]
    I --> K[CC verifica SIP]
    J --> K
    K --> L[CC email a Ventas]
    L --> M[Ventas confirma]
    M --> N[CC reenvía a cliente]

    style H fill:#ffd93d
    style D fill:#ffd93d
    style L fill:#ffd93d
```

**Puntos de fricción**: Conversión manual (D), demora = recotización (H), email ida/vuelta (L-M)

### Critical Flow: Reserva Restaurante JDA

```mermaid
flowchart TD
    A[Cliente WA] --> B[Solicitar: fecha, pax, sector]
    B --> C{Verificar disponibilidad}
    C --> D[Check Meitre]
    C --> E[Check Excel CC]
    D --> F{Disponible?}
    E --> F
    F -->|Sí| G[Ingresar Meitre]
    G --> H[Tickear Excel]
    H --> I[Confirmar WA + políticas]
    I --> J[Anfitriona reconfirma D-1]
    J --> K{Confirma?}
    K -->|Sí| L[Reserva activa]
    K -->|+15min demora| M[CC llama]

    style E fill:#ffd93d
    style H fill:#ffd93d
```

**Punto de fricción**: Dual system Meitre + Excel (E, H) porque no hay mapa de mesas

---

## 4. Pain Points Summary

### By Theme

#### 🔴 Shadow Systems / Procesos Paralelos

> "Verificamos tanto en meitre como en el Excel interno de Call Center... El Excel se usa para evitar la sobre venta"

> "No asignamos mesa, dado que no tenemos mapa de mesas"

> "En un Excel interno de CC hacemos la conversión para enviarle la cotización"

#### 🔴 Trabajo Manual Repetitivo

> "Una vez cerramos la venta con el cliente enviamos un correo de solicitud a Ventas. El dpto. de ventas nos responde con la confirmación de la reserva y se la reenviamos al huésped."

> "Estos pagos se verifican en SIP" (por cada transacción)

#### ⚠️ Limitaciones de Canal

> "Esta línea está conectada a una computadora, por lo que la atención será únicamente por mensaje"

> "No recibimos llamadas dado que el celular físico está en La Paz"

#### ⚠️ Pérdida de Oportunidades

> "En casos en los que después de días quieren proceder con su reserva, la tarifa puede variar y la cotización se debe realizar nuevamente"

> "Tenemos mucho volumen de consultas cuando tenemos pautas activas de las cuales no todas son clientes potenciales"

### Impact Matrix

| Pain Point | Frequency | Impact | Fixable? |
|------------|-----------|--------|----------|
| Dual system Meitre+Excel | Por reserva JDA/Cielo | Alto | Sí - config Meitre |
| Cotización manual hospedaje | Por cotización | Alto | Sí - automatizar |
| Email Ventas ida/vuelta | Por reserva hospedaje | Medio | Sí - workflow |
| Verificación SIP manual | Por pago | Medio | Sí - notificaciones |
| FAQ repetitivas | Diario | Alto | Sí - chatbot |
| Sin atribución marketing | Continuo | Alto | Sí - tracking |

---

## 5. Revenue Architecture Analysis

### Customer Journey: Restaurantes

```mermaid
journey
    title Lead → Comensal (Restaurantes)
    section Contacto
      WhatsApp/RRSS: 3: Cliente
    section Reserva
      Datos solicitados: 4: CC
      Verificación: 2: CC
      Ingreso sistema: 4: CC
    section Confirmación
      Reconfirmación D-1: 3: Anfitriona
    section Visita
      Check-in: 5: Anfitriona
      Servicio: 5: Restaurante
```

### Customer Journey: Hospedaje

```mermaid
journey
    title Lead → Huésped (Hospedaje)
    section Contacto
      WhatsApp: 3: Cliente
    section Cotización
      Datos solicitados: 3: CC
      Verificar Opera: 3: CC
      Excel conversión: 2: CC
      Enviar cotización: 4: CC
    section Decisión
      Cliente evalúa: 2: Cliente
    section Pago
      QR o Link: 4: CC/Ventas
      Verificar SIP: 2: CC
    section Confirmación
      Email Ventas: 2: CC
      Confirmar: 3: Ventas
      Reenviar cliente: 3: CC
```

### CRM Gap Analysis

| Capability | Current | Needed | Gap |
|------------|---------|--------|-----|
| Lead capture | Manual WA | Automático | 🔴 Critical |
| Pipeline view | No existe | Dashboard real-time | 🔴 Critical |
| Customer 360° | Fragmentado x servicio | Perfil unificado | ⚠️ High |
| Attribution | Ninguna | Source tracking | 🔴 Critical |
| Follow-up automation | Manual/memoria | Secuencias | ⚠️ High |
| Reporting | Manual, esporádico | Automático | ⚠️ High |

### Funnel Metrics (Estimated)

| Stage | Restaurantes | Hospedaje |
|-------|--------------|-----------|
| Leads (contacto WA) | ~100% base | ~100% base |
| → Datos completos | ~70% | ~50% |
| → Disponibilidad OK | ~80% | ~70% |
| → Reserva/Cotización | ~60% | ~30% |
| → Confirmado/Pagado | ~85% | ~80% |
| → Asiste/Check-in | ~85% | ~95% |

**⚠️ Métricas estimadas - no hay tracking actual**

---

## 6. Opportunity Matrix

| ID | Opportunity | Impact | Effort | Priority |
|----|-------------|--------|--------|----------|
| O1 | Auto-reply WA + menú opciones | High | Low | **P0** |
| O2 | FAQ Bot (17+ respuestas JDA) | High | Low | **P0** |
| O3 | Mapa mesas Meitre JDA/Cielo | High | Medium | **P1** |
| O4 | Cotizador automático hospedaje | High | Medium | **P1** |
| O5 | Dashboard verificación SIP | Medium | Low | **P1** |
| O6 | Workflow confirmación Ventas | Medium | Medium | **P2** |
| O7 | Secuencias reconfirmación auto | Medium | Low | **P2** |
| O8 | WhatsApp Business API | High | High | **P2** |
| O9 | CRM unificado cliente | High | High | **P3** |

### Quick Wins (Do First)

| Win | Current Pain | Solution | Effort | Impact |
|-----|--------------|----------|--------|--------|
| Auto-reply WA | Cliente espera | Mensaje bienvenida + opciones | 2 días | Alto |
| FAQ Bot JDA | CC repite 17+ respuestas | Árbol decisión automatizado | 1 semana | Alto |
| Google Sheets compartido | Excel local, versiones | Migrar control sobreventa | 2 días | Medio |
| Templates cotización | Fórmulas manuales | Plantilla con cálculos | 1 día | Medio |
| Dashboard SIP | Verificar cada pago | Vista rápida del día | 3 días | Medio |

### Strategic Initiatives (Plan For)

| Initiative | Dependency | Timeline |
|------------|------------|----------|
| Meitre mapa mesas | Config vendor, layout | 4-6 semanas |
| Cotizador Opera | API access | 8-12 semanas |
| WhatsApp Business API | Meta approval | 6-8 semanas |
| CRM unificado | Definir plataforma | 3-6 meses |

---

## 7. User Stories

### Must Have (Blocks Daily Work)

- Como **agente CC**, necesito **ver disponibilidad JDA en un solo sistema** para **evitar el dual check Meitre+Excel**
- Como **agente CC**, necesito **respuestas automáticas para FAQ** para **reducir tiempo en consultas repetitivas**
- Como **agente CC**, necesito **cotización hospedaje automática** para **no depender de conversiones manuales en Excel**

### Should Have (Significant Time Savings)

- Como **agente CC**, necesito **verificar pagos SIP sin abrir el sistema** para **confirmar rápidamente cada transacción**
- Como **Ventas**, necesito **aprobar reservas hospedaje sin email** para **reducir tiempo de confirmación**
- Como **management**, necesito **saber de qué pauta vienen los leads** para **optimizar inversión marketing**

### Nice to Have (Future Improvements)

- Como **cliente**, quiero **un solo perfil hotel+restaurantes** para **no repetir mis datos**
- Como **management**, quiero **dashboard conversión en tiempo real** para **tomar decisiones informadas**
- Como **agente CC**, quiero **integración WhatsApp-Meitre** para **no copiar datos manualmente**

---

## 8. Suggested Roadmap

### Phase 1: Quick Wins (Weeks 1-2)
**Goal**: Alivio inmediato CC

| Deliverable | Impact | Effort |
|-------------|--------|--------|
| Auto-reply WA con menú | Alto | 2 días |
| FAQ Bot básico JDA | Alto | 5 días |
| Migrar Excel → Sheets | Medio | 2 días |
| Templates cotización | Medio | 1 día |

### Phase 2: Foundation (Weeks 3-6)
**Goal**: Eliminar shadow systems

| Deliverable | Impact | Effort |
|-------------|--------|--------|
| Meitre mapa mesas JDA | Alto | 3 sem vendor |
| Dashboard SIP | Medio | 1 sem |
| Proceso documentado | Medio | 1 sem |

### Phase 3: Integration (Weeks 7-12)
**Goal**: Automatización core

| Deliverable | Impact | Effort |
|-------------|--------|--------|
| Cotizador hospedaje | Alto | 4 sem |
| WhatsApp Business setup | Alto | 4 sem |
| Workflow Ventas | Medio | 2 sem |

### Phase 4: Optimization (Ongoing)
**Goal**: Mejora continua

| Deliverable | Impact | Effort |
|-------------|--------|--------|
| Tracking atribución | Alto | 4 sem |
| CRM evaluation | Alto | 2 sem |
| Dashboard gerencial | Medio | 2 sem |

---

## 9. Risks & Dependencies

### Technical Risks

| Risk | Probability | Impact | Mitigation |
|------|-------------|--------|------------|
| Meitre no soporta mapa mesas | Baja | Alta | Verificar con vendor antes |
| Opera sin API accesible | Media | Alta | Evaluar alternativas (exports) |
| WhatsApp Business approval delay | Media | Media | Iniciar proceso temprano |
| Resistencia a nuevo sistema | Media | Media | Change management, capacitación |

### Organizational Dependencies

- [ ] Aprobación presupuesto automatización
- [ ] Acceso a configuración Meitre (vendor)
- [ ] Credenciales API Opera
- [ ] Contacto Ventas para workflow
- [ ] Buy-in anfitrionas para nuevo proceso

---

## 10. Discovery Questions

### Technical
1. ¿Meitre permite configurar mapa de mesas para JDA y Cielo SCZ?
2. ¿Opera tiene API REST o solo exports?
3. ¿SIP tiene webhooks para notificaciones de pago?
4. ¿Qué plataforma WhatsApp Business consideran (Twilio, 360dialog, oficial)?

### Process
1. ¿Cuántas personas atienden CC actualmente?
2. ¿Hay horarios pico específicos?
3. ¿El proceso de confirmación vía Ventas es obligatorio o legacy?
4. ¿Las anfitrionas usan Meitre o solo CC?

### Organizational
1. ¿Quién es owner del proyecto de automatización?
2. ¿Hay presupuesto asignado para 2026?
3. ¿Comversa comparte CC con Los Tajibos o es separado?
4. ¿Existe roadmap de sistemas de Grupo Doria Medina?

---

## Annexes

### A. Glossary

| Term | Definition |
|------|------------|
| Meitre | Sistema de reservas restaurantes (SaaS) |
| Opera | Property Management System - Oracle Hospitality |
| SIP | Simple Payment - plataforma pagos QR Bolivia |
| JDA | Jardín de Asia - restaurante piso 28 Green Tower |
| Cielo | Bar Cielo - ubicaciones La Paz y Santa Cruz |
| CC | Call Center |
| Teppanyaki | Sector cocina en vivo con plancha compartida |
| Bonvoy | Programa lealtad Marriott |
| Shadow system | Sistema paralelo no oficial (ej: Excel) |

### B. Contacts Identified

| Area | Contact | Role |
|------|---------|------|
| Management | Dario | Autoriza textos FAQ |
| JDA Takeout | Willy | +70692238 |
| JDA Takeout | René | +70200509 |
| Finanzas | JP | Pagos |
| Cielo LPZ | Caja | Pagos internos |

### C. Source Files

**Documents analyzed:**
- COMVERSA - Call Center.docx
- Call center - Información Indispensable Call Center.docx
- EJEMPLO DE PREGUNTAS Y RESPUESTAS FRECUENTES JARDIN DE ASIA.docx
- FLUJO DE ATENCIÓN DE HOSPEDAJE.docx

**Data files analyzed:**
- LISTA DE CLIENTES MEITRE - JARDIN DE ASIA.csv (35,150 rows)
- LISTA DE CLIENTES MEITRE - BAR CIELO LPZ.csv (16,713 rows)
- LISTA DE CLIENTES MEITRE - LA TERRAZA.csv (8,782 rows)
- LISTA DE CLIENTES MEITRE - BAR CIELO SANTA CRUZ.csv (7,795 rows)
- SIP SEPTIEMBRE/OCTUBRE/NOVIEMBRE PAGOS CALL CENTER.xlsx

---

*Generated by PM Forensic Swarm*
*Domain: revenue-architecture + hospitality-operations*
*Confidence: High*
