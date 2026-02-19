# Domain Analysis: Revenue Architecture + Hospitality Operations

**Domain detected**: revenue-architecture (70%) + operations (30%)
**Confidence**: High
**Context**: Call Center para Grupo Hotelero Los Tajibos y Comversa Real Estate

---

## CRM Assessment

### Current State vs Ideal

| Aspect | Current State | Gap | Impact |
|--------|---------------|-----|--------|
| Lead capture | WhatsApp manual → Meitre/Opera separados | No unified view | Clientes fragmentados por servicio |
| Contact database | Meitre por restaurante (68K records), Opera hospedaje | Sin consolidación cross-service | Cliente repite datos cada vez |
| Pipeline tracking | No existe para hospedaje, reservas en Meitre | Sin visibilidad de conversión | No se sabe qué campañas funcionan |
| Customer history | Meitre tiene historial, Opera no consolida | Sin perfil unificado | Oportunidades cross-sell perdidas |
| Attribution | No hay | Total | Marketing a ciegas |

### System Assessment for CRM

| System | Role | Data Captured | Data Missing | Integration |
|--------|------|---------------|--------------|-------------|
| Meitre | Reservas restaurantes | Cliente, visitas, notas, no-shows, VIP | Source de lead, canal | ❌ Solo reservas |
| Opera | Reservas hospedaje | Disponibilidad, tarifas | Historial cliente, preferencias | ❌ Manual |
| Excel CC | Workaround | Disponibilidad JDA, cotizaciones | Todo es temporal | ❌ Shadow system |
| WhatsApp | Canal principal | Conversaciones completas | No se extrae a sistema | ❌ Silo de información |
| SIP | Pagos QR | Transacciones, montos | No liga a cliente/reserva | ❌ Solo verificación |

### Data Fragmentation Map

```mermaid
graph TD
    subgraph "Canales de Entrada"
        WA[WhatsApp<br/>Canal principal]
        RRSS[Redes Sociales]
        Email[Email]
        Tel[Teléfono<br/>⚠️ Limitado]
    end

    subgraph "Procesamiento Actual"
        CC[Call Center]
        CC --> Meitre
        CC --> Opera
        CC --> Excel[Excel CC<br/>Shadow System]
    end

    subgraph "Datos Fragmentados"
        Meitre[Meitre<br/>68K clientes<br/>4 restaurantes]
        Opera[Opera<br/>Hospedaje]
        SIP[SIP<br/>Pagos]
    end

    subgraph "Ideal: No Existe"
        CRM[CRM Unificado<br/>❌]
        Dashboard[Dashboard<br/>❌]
    end

    WA --> CC
    RRSS --> WA
    Email --> CC

    Meitre -.->|"❌ No conecta"| CRM
    Opera -.->|"❌ No conecta"| CRM
    SIP -.->|"❌ No conecta"| CRM
```

---

## Funnel Analysis

### Restaurantes (JDA, Cielo LPZ, Cielo SCZ, La Terraza, Nazca)

| Stage | Name | Owner | Systems | Data Captured | Conversion |
|-------|------|-------|---------|---------------|------------|
| 1 | Contacto WhatsApp | CC | WhatsApp | Mensaje inicial | → Datos: ~70% ⚠️ |
| 2 | Solicitud datos | CC | WhatsApp | Fecha, pax, sector | → Disponible: ~80% ⚠️ |
| 3 | Verificación | CC | Meitre + Excel | Disponibilidad | → Reserva: ~60% ⚠️ |
| 4 | Ingreso reserva | CC | Meitre | Todos los datos | → Confirmación: ~90% |
| 5 | Reconfirmación | Anfitriona/CC | Meitre/WA | Asistencia | → Asiste: ~85% ⚠️ |
| 6 | Asistencia | Cliente | - | Walk-in | ✅ Visita registrada |

### Hospedaje

| Stage | Name | Owner | Systems | Data Captured | Conversion |
|-------|------|-------|---------|---------------|------------|
| 1 | Contacto | CC | WhatsApp | Mensaje inicial | → Cotización: ~50% ⚠️ |
| 2 | Cotización | CC | Opera → Excel | Fechas, pax, tarifas | → Interés: ~30% ⚠️ |
| 3 | Pago | CC | SIP / Link | Transacción | → Pagado: ~80% ⚠️ |
| 4 | Confirmación | Ventas | Email | Reserva formal | ✅ Reserva |
| 5 | Check-in | Hotel | Opera | Estancia | ✅ Huésped |

### Funnel Flow - Hospedaje

```mermaid
flowchart TD
    A[Lead WhatsApp] --> B{Datos completos?}
    B -->|Sí| C[Verificar Opera]
    B -->|No| D[Solicitar datos]
    D --> B
    C --> E[Cotizar en Excel]
    E --> F[Enviar cotización]
    F --> G{Cliente decide}
    G -->|Acepta| H{Pago?}
    G -->|Demora días| I[Tarifa puede variar]
    G -->|Rechaza| J[Perdido]
    I --> E
    H -->|QR 80%| K[Verifica SIP]
    H -->|Link 20%| L[Ventas genera link]
    K --> M[Email a Ventas]
    L --> M
    M --> N[Ventas confirma]
    N --> O[Reenviar a huésped]
    O --> P[✅ Reserva confirmada]

    style J fill:#ff6b6b
    style P fill:#6bcb77
    style I fill:#ffd93d
```

### Leakage Points

| Stage | Problem | Evidence | Impact |
|-------|---------|----------|--------|
| Contacto inicial | No se rastrea fuente | Sin atribución de campaña | No se sabe qué pauta funciona |
| Cotización | Demora = pérdida tarifa | "tarifa puede variar" | Recotización manual |
| Pago | Verificación manual SIP | Proceso extra por cada pago | Tiempo CC |
| Confirmación | Email manual a Ventas | "enviamos correo... responde con confirmación" | Cuello de botella |
| Volumen pautas | Leads no calificados | "no todas son clientes potenciales" | Saturación CC |

### Attribution Gaps

| Question | Answer Available? | Source |
|----------|-------------------|--------|
| ¿Cuántos leads/semana restaurantes? | ⚠️ Solo por pauta específica | Conteo manual mencionado |
| ¿Cuántos leads/semana hospedaje? | ❌ No | No se trackea |
| ¿Conversión por restaurante? | ⚠️ Parcial | Meitre tiene no-shows/cancelaciones |
| ¿Conversión hospedaje? | ❌ No | No hay funnel tracking |
| ¿ROI por pauta? | ❌ No | Sin atribución |
| ¿Tiempo lead → reserva? | ❌ No | No se mide |

---

## Channel Analysis

### Channel Inventory

| Channel | Type | Volume Estimado | Current Management | Integration |
|---------|------|-----------------|-------------------|-------------|
| WhatsApp Restaurantes | Inbound | Alto (aumenta con pautas) | CC atiende | → Meitre manual |
| WhatsApp Hospedaje | Inbound | Medio | CC atiende | → Opera + Excel manual |
| RRSS | Inbound | Variable | Redirigido a WA | → WA |
| Email | Inbound corporativo | Bajo | CC procesa | → Ventas |
| Teléfono | ⚠️ Limitado | Bajo | "línea conectada a computadora" | ❌ Sin soporte real |

### Channel Flow

```mermaid
flowchart LR
    subgraph "Canales Entrada"
        WA[WhatsApp<br/>Principal]
        RRSS[Instagram/FB<br/>→ Redirige a WA]
        Email[Email<br/>Corporativo]
        Tel[Teléfono<br/>⚠️ Sin soporte]
    end

    subgraph "Call Center"
        CC1[Agente 1]
        CC2[Agente 2]
    end

    subgraph "Sistemas Destino"
        Meitre[Meitre<br/>Restaurantes]
        Opera[Opera<br/>Hospedaje]
        Excel[Excel<br/>Workarounds]
        Ventas[Email Ventas]
    end

    WA --> CC1
    WA --> CC2
    RRSS --> WA
    Email --> CC1

    CC1 --> Meitre
    CC1 --> Opera
    CC1 --> Excel
    CC2 --> Meitre
    CC2 --> Opera
    CC1 --> Ventas
```

### Integration Opportunities

| Integration | Benefit | Complexity | Priority |
|-------------|---------|------------|----------|
| WhatsApp API → Meitre | Captura automática datos | Medium | P0 |
| Meitre → Notificación WA | Confirmaciones automáticas | Low | P0 |
| Opera → Excel cotizador | Cotización instantánea | Medium | P1 |
| SIP → Dashboard | Verificación visual rápida | Low | P1 |
| Meitre 4 restaurantes → Vista unificada | Cliente único | High | P2 |

---

## Automation Opportunities Matrix

| ID | Process | Current State | Automated State | Effort | Impact | Priority |
|----|---------|---------------|-----------------|--------|--------|----------|
| A1 | Respuesta inicial WA | Manual, cuando disponible | Auto-reply + menú opciones | Low | High | P0 |
| A2 | FAQ Restaurantes | Copy-paste respuestas | Chatbot con 17+ respuestas | Medium | High | P0 |
| A3 | Verificación disponibilidad JDA | Meitre + Excel dual | Un solo sistema con mapa mesas | High | High | P1 |
| A4 | Cotización hospedaje | Excel manual | Cotizador automático Opera→WA | Medium | High | P1 |
| A5 | Verificación pago SIP | Abrir sistema, buscar | Notificación automática | Low | Medium | P1 |
| A6 | Reconfirmación reservas | Manual por anfitriona/CC | Secuencia automática | Low | Medium | P2 |
| A7 | Confirmación Ventas | Email ida y vuelta | Workflow aprobación | Medium | Medium | P2 |
| A8 | Cliente único cross-service | No existe | Perfil unificado Meitre+Opera | High | High | P3 |

---

## Quick Wins (Do First)

| Quick Win | Current Pain | Solution | Effort | Impact |
|-----------|--------------|----------|--------|--------|
| Auto-reply WhatsApp | Cliente espera respuesta | Bot saludo + opciones | 2-3 días | Alto |
| FAQ Bot JDA | CC repite mismas respuestas | Árbol decisión 17 preguntas | 1 semana | Alto |
| Excel → Google Sheets compartido | Versiones, acceso | Migrar control sobreventa | 2 días | Medio |
| Dashboard SIP | Abrir sistema cada pago | Vista rápida pagos día | 3 días | Medio |
| Templates cotización | Cada cotización manual | Plantilla con fórmulas | 1 día | Medio |

---

## Strategic Initiatives (Plan For)

| Initiative | Description | Dependencies | Timeline |
|------------|-------------|--------------|----------|
| Meitre mapa mesas JDA/Cielo SCZ | Eliminar Excel shadow | Configuración Meitre, layout restaurantes | 4-6 sem |
| WhatsApp Business API | Canal programable | Aprobación Meta, desarrollo | 6-8 sem |
| Cotizador automático hospedaje | Opera API → cotización instant | Acceso API Opera, desarrollo | 8-12 sem |
| CRM unificado | Cliente único hotel+restaurantes | Definir plataforma, migración | 3-6 meses |
