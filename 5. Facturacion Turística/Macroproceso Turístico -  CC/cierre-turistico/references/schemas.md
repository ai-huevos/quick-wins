# Schemas de Datos - Cierre Turístico

## Archivos de Entrada

### P112.csv (In-House Guests)
Export de Opera con huéspedes en casa.

| Campo | Tipo | Descripción | Uso en Cruce |
|-------|------|-------------|--------------|
| Room | int | Número de habitación | 🔑 Key |
| Arrival | date (DD/MM/YY) | Fecha llegada | 🔑 Key |
| Departure | date (DD-MMM-YY) | Fecha salida | Filtro |
| GuestName | string | "Apellido,Nombre,Titulo" | Validación |
| ResvNameId | int | ID reserva Opera | Referencia |
| Adults | int | Número adultos | Info |
| Children | int | Número niños | Info |
| CompanyName | string | Empresa (si aplica) | Facturación |
| Balance | float | Saldo pendiente | Facturación |

### D110.csv (Guest Registration)
Registro detallado de huéspedes con nacionalidad y documentos.

| Campo | Tipo | Descripción | Uso en Cruce |
|-------|------|-------------|--------------|
| RoomNo | int | Número habitación | 🔑 Key |
| ArrivalDate | date (ISO) | Fecha llegada | 🔑 Key |
| DepartureDate | date (ISO) | Fecha salida | Filtro |
| Nationality | string | País de nacionalidad | ✅ Objetivo |
| IdentificationNumber | string | Pasaporte/CI | ✅ Objetivo |
| IdentificationType | int | 1=CI, 2=Pasaporte, 3=Otro | Clasificación |
| FirstName | string | Nombre | Validación |
| LastName | string | Apellido | Validación |
| DateOfBirth | date | Fecha nacimiento | Opcional |

### AD154.csv (Billing/Transactions)
Transacciones de facturación por habitación.

| Campo | Tipo | Descripción | Uso |
|-------|------|-------------|-----|
| BillNo | int | Número interno de bill | Referencia |
| Room | float | Habitación (puede ser decimal) | 🔑 Key |
| FiscalBillNo | string | Número factura fiscal SIAT | ✅ Para CUF |
| BillGenerationDate | date | Fecha generación | Filtro |
| DisplayName | string | Nombre huésped | Validación |
| FtDebit | float | Monto débito | Contabilidad |
| FtCredit | float | Monto crédito | Contabilidad |
| TrxCode | string | Código transacción | Clasificación |

---

## Archivo de Salida

### Reporte 13 (Excel Final para SIAT)

| Campo | Tipo | Fuente | Obligatorio |
|-------|------|--------|-------------|
| CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED | string | D110.IdentificationNumber | ✅ |
| NACIONALIDAD | string | D110.Nationality | ✅ |
| FECHA DE INGRESO | date | P112.Arrival / D110.ArrivalDate | ✅ |
| FECHA DE SALIDA | date | P112.Departure | ✅ |
| NUMERO DE FACTURA | int | AD154.BillNo | ⚠️ |
| CUF O NRO DE AUTORIZACION | string | AD154.FiscalBillNo → SIAT | ⚠️ |
| OBSERVACION | string | Manual | ❌ |
| JUSTIFICACION | string | Manual | ❌ |
| NIT O CI DEL BENEFICIARIO | string | SIAT | ⚠️ |
| Nro. DE ROOM | int | P112.Room | ✅ |
| NOMBRE DEL HUESPED | string | P112.GuestName | ✅ |

---

## Normalización de Fechas

Los archivos usan formatos inconsistentes:

| Archivo | Formato Original | Ejemplo | Normalizado |
|---------|------------------|---------|-------------|
| P112 Arrival | DD/MM/YY | 23/11/25 | 2025-11-23 |
| P112 Departure | DD-MMM-YY | 29-NOV-25 | 2025-11-29 |
| D110 | ISO 8601 | 2025-10-01T00:00:00.000Z | 2025-10-01 |
| AD154 | DD-MMM-YY | 01-OCT-25 | 2025-10-01 |

**Regla de normalización:** Convertir todo a ISO (YYYY-MM-DD) antes de cruzar.

---

## Keys de Cruce

### Cruce Principal (P112 ↔ D110)
```
JOIN ON:
  - P112.Room = D110.RoomNo
  - normalizar(P112.Arrival) = normalizar(D110.ArrivalDate)
```

### Cruce Secundario (Resultado ↔ AD154)
```
JOIN ON:
  - Resultado.Room = int(AD154.Room)
  - (Opcional) Validar fechas dentro del período de estadía
```

---

## Nacionalidades Comunes

Valores típicos en D110.Nationality:

| Código | País |
|--------|------|
| Peru | Perú |
| Bolivia | Bolivia |
| Argentina | Argentina |
| Brasil | Brasil |
| Chile | Chile |
| Colombia | Colombia |
| US | Estados Unidos |
| España | España |

⚠️ **Inconsistencia conocida:** Algunos registros tienen código de país (US) y otros nombre completo (Estados Unidos).
