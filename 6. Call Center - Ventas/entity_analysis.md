# Entity Analysis

## Summary
- **People identified**: 8 roles + specific names
- **Systems mapped**: 7
- **Processes documented**: 6
- **Pain points captured**: 9
- **Data flows identified**: 5

---

## People

| Name/Role | Department | Responsibilities | Mentioned In |
|-----------|------------|------------------|--------------|
| Call Center Team | Operaciones | Atención WhatsApp, reservas restaurantes, cotizaciones hospedaje, verificación pagos | All docs |
| Departamento de Ventas | Comercial | Genera links de pago, confirma reservas hospedaje | FLUJO HOSPEDAJE |
| Anfitriona de restaurante | Restaurantes | Asigna mesas 10 min antes apertura, envía reconfirmación | Info Indispensable |
| Garzón | Restaurantes | Valida tickets de parqueo | FAQ JDA |
| Dario | Management | Autoriza textos FAQ | FAQ JDA |
| Willy / René | JDA | Contacto para pedidos takeout | FAQ JDA |
| JP | Finanzas | Coordinación de pagos | Info Indispensable |
| Caja Cielo Bar LP | Finanzas | Recibe pagos internos | Info Indispensable |

### Org Structure (inferred)
```mermaid
graph TD
    A[Gerencia] --> B[Dpto. Comercial/Ventas]
    A --> C[Operaciones]
    C --> D[Call Center]
    C --> E[Restaurantes]
    E --> F[Anfitrionas]
    E --> G[Garzones]
    B --> H[Confirmación Reservas]
```

---

## Systems

| System | Type | Purpose | Users | Data Managed | Integrations |
|--------|------|---------|-------|--------------|--------------|
| **Meitre** | Reservation | Reservas restaurantes, historial clientes | Call Center, Anfitrionas | 68K+ clientes, reservas, visitas, notas | ❌ No integrado con Opera/SIP |
| **Opera** | PMS | Disponibilidad y tarifas hospedaje | Call Center, Ventas | Habitaciones, tarifas, disponibilidad | ❌ Manual a Excel |
| **SIP** | Payments | Verificación pagos QR | Call Center | Pagos, comisiones, estado | ❌ Manual verification |
| **Excel interno CC** | Workaround | Control sobreventa JDA, cotizaciones hospedaje | Call Center | Disponibilidad mesas, conversiones moneda | ⚠️ Shadow system |
| **WhatsApp** | Communication | Canal principal clientes | Call Center | Mensajes, leads, seguimiento | ❌ No CRM |
| **Link de pagos** | Payments | Pagos con tarjeta | Ventas | ~20% transacciones | Genera Dpto. Ventas |
| **Bonvoy** | Loyalty | Miembros Marriott | Call Center | Membership verification | ❓ Proceso manual |

### System Landscape
```mermaid
graph LR
    subgraph "Customer Facing"
        WA[WhatsApp]
        RRSS[Redes Sociales]
        Email[Email]
        Tel[Teléfono]
    end
    subgraph "Reservations"
        Meitre[Meitre]
        Opera[Opera PMS]
    end
    subgraph "Payments"
        SIP[SIP QR]
        Link[Link de pagos]
    end
    subgraph "Workarounds"
        Excel[Excel CC]
    end

    WA --> |manual| Meitre
    WA --> |manual| Opera
    WA --> |manual| Excel
    RRSS --> WA
    Opera --> |manual| Excel
    Excel --> |cotización| WA
    SIP --> |verificación manual| WA
```

---

## Processes

### 1. Reserva Restaurante (JDA, Cielo, La Terraza, Nazca)

| Aspect | Detail |
|--------|--------|
| **Owner** | Call Center |
| **Trigger** | Cliente escribe WhatsApp |
| **Frequency** | Diario (variable por pauta/temporada) |
| **Time** | ~5-10 min por reserva |
| **Systems** | WhatsApp → Meitre + Excel → WhatsApp confirmación |

```mermaid
flowchart TD
    A[Cliente contacta WhatsApp] --> B[Solicitar datos: fecha, pax, sector]
    B --> C{Verificar disponibilidad}
    C --> |Meitre| D[Check sistema]
    C --> |Excel| E[Check sobreventa JDA/Cielo SCZ]
    D --> F{Disponible?}
    E --> F
    F --> |Sí| G[Solicitar datos cliente]
    F --> |No| H[Ofrecer alternativas]
    G --> I[Ingresar en Meitre]
    I --> J[Tickear Excel]
    J --> K[Enviar confirmación + políticas]
    K --> L[Anfitriona reconfirma día anterior]
    L --> M{Cliente confirma?}
    M --> |Sí| N[Reserva activa]
    M --> |No/Modifica| O[Ajustar]
    M --> |No responde| P[CC llama +15min demora]
```

### 2. Reserva Hospedaje

| Aspect | Detail |
|--------|--------|
| **Owner** | Call Center + Ventas |
| **Trigger** | Cliente solicita cotización |
| **Frequency** | Aumenta con pautas activas |
| **Time** | Minutos a días (cliente se decide) |
| **Systems** | WhatsApp → Opera → Excel → SIP/Link → Ventas → WhatsApp |

```mermaid
flowchart TD
    A[Cliente contacta] --> B[Solicitar fechas, pax, edades]
    B --> C[Verificar Opera: disponibilidad + tarifa]
    C --> D[Excel: conversión cotización]
    D --> E[Enviar cotización WhatsApp]
    E --> F{Cliente acepta?}
    F --> |Sí| G{Método pago?}
    F --> |No/Demora| H[Tarifa puede variar]
    G --> |QR ~80%| I[Cliente paga]
    G --> |Link ~20%| J[Ventas genera link]
    I --> K[Verificar en SIP]
    J --> K
    K --> L[Enviar correo a Ventas]
    L --> M[Ventas confirma reserva]
    M --> N[Reenviar confirmación a huésped]
```

### 3. Verificación Pagos SIP

| Aspect | Detail |
|--------|--------|
| **Owner** | Call Center |
| **Trigger** | Cliente envía comprobante |
| **Frequency** | Por cada pago QR |
| **Time** | ~2-5 min |
| **Systems** | SIP platform |

### 4. Reconfirmación Asistencia Restaurante

| Aspect | Detail |
|--------|--------|
| **Owner** | Anfitriona / Call Center |
| **Trigger** | Día anterior a reserva |
| **Frequency** | Diario para todas las reservas |

### 5. Atención Post-Checkout

| Aspect | Detail |
|--------|--------|
| **Trigger** | Huésped contacta después de salir |
| **Topics** | Facturas no emitidas, objetos olvidados, nueva reserva |

### 6. Gestión Consultas COMVERSA (GT-SC)

| Aspect | Detail |
|--------|--------|
| **Phases** | Pre-venta (hasta 400 msg/día), Post-ingreso, Estabilización |
| **Topics** | Precios, disponibilidad, reservas, Derechos Reales |

---

## Pain Points

### Theme: Sistemas Fragmentados / Shadow Systems

> "No asignamos mesa, dado que no tenemos mapa de mesas (la asignación se realiza por anfitriona de restaurante 10 minutos antes apertura)"
> — Info Indispensable (Jardín de Asia, Cielo SCZ)

> "Verificamos tanto en meitre como en el Excel interno de Call Center... El Excel se usa para evitar la sobre venta"
> — Info Indispensable

> "En un Excel interno de CC hacemos la conversión para enviarle la cotización"
> — FLUJO HOSPEDAJE

### Theme: Procesos Manuales Repetitivos

> "Una vez cerramos la venta con el cliente enviamos un correo de solicitud a Ventas. El dpto. de ventas nos responde con la confirmación de la reserva y se la reenviamos al huésped."
> — FLUJO HOSPEDAJE

> "Estos pagos se verifican en SIP"
> — FLUJO HOSPEDAJE

### Theme: Limitaciones de Comunicación

> "Queremos informarte que esta línea está conectada a una computadora, por lo que la atención será únicamente por mensaje."
> — FAQ JDA (texto autorizado por Dario)

> "No recibimos llamadas dado que el celular físico está en La Paz y el teléfono fijo del hotel no aparece en la página del restaurante"
> — Info Indispensable (Cielo Bar)

### Theme: Variabilidad de Procesos por Ubicación

> "Función de Meitre en Cielo La Paz: Verificar disponibilidad en el mapa de mesas, en función al layout pre establecido en sistema... El sistema asigna de forma aleatoria la mesa"
> — vs JDA/Cielo SCZ que no tienen mapa

> "Para diferenciar reservas de Nazca y LTA adicionamos un símbolo ⭐"
> — Info Indispensable (workaround)

### Theme: Pérdida de Oportunidades

> "En casos en los que después de días quieren proceder con su reserva, la tarifa puede variar y la cotización se debe realizar nuevamente."
> — FLUJO HOSPEDAJE

> "Tenemos mucho volumen de consultas cuando tenemos pautas activas de las cuales no todas son clientes potenciales."
> — FLUJO HOSPEDAJE

---

## Data Flows

| From | To | Data | Method | Frequency | Owner |
|------|----|----- |--------|-----------|-------|
| WhatsApp | Meitre | Datos reserva | Manual entry | Por reserva | CC |
| WhatsApp | Excel CC | Disponibilidad JDA | Manual tickeo | Por reserva | CC |
| Opera | Excel CC | Tarifas | Manual copy | Por cotización | CC |
| SIP | WhatsApp | Estado pago | Manual verification | Por pago | CC |
| CC | Ventas (email) | Solicitud reserva | Email | Por reserva hospedaje | CC |

```mermaid
flowchart LR
    subgraph Input
        WA[WhatsApp]
    end
    subgraph Processing
        Meitre
        Opera
        Excel[Excel CC]
        SIP
    end
    subgraph Output
        Ventas[Email Ventas]
        Cliente[WhatsApp Cliente]
    end

    WA --> |datos cliente| Meitre
    WA --> |control sobreventa| Excel
    Opera --> |tarifas| Excel
    Excel --> |cotización| Cliente
    SIP --> |verificación| Excel
    Excel --> |solicitud| Ventas
    Ventas --> |confirmación| Cliente
```

---

## Metrics Mentioned

| Metric | Value | Source | Confidence |
|--------|-------|--------|------------|
| Mensajes pre-venta pico | ~400/día | COMVERSA doc | ✅ |
| Clientes Meitre JDA | 35,150 | CSV export | ✅ |
| Clientes Meitre total | 68,440 | CSV exports | ✅ |
| Pagos QR vs Link | ~80% / ~20% | FLUJO HOSPEDAJE | ⚠️ Aproximado |
| Transacciones SIP Nov | 224 | XLSX | ✅ |

---

## Confidence Notes

- ✅ **Confirmed**: Procesos documentados en detalle, datos de sistemas
- ⚠️ **Inferred**: Org structure, ownership de algunos procesos
- ❓ **Needs validation**: Integración Bonvoy, proceso La Suisse LPZ, volúmenes actuales
