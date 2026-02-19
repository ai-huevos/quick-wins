# 📊 EXCEL INVENTORY - Agent 2: EXCEL_MAPPER

---

## RESUMEN EJECUTIVO

| Métrica | Valor |
|---------|-------|
| **Total Archivos** | 4 (1 Excel + 3 CSVs) |
| **Total Registros** | 29,104 |
| **Período de Datos** | Septiembre - Noviembre 2025 |
| **Empresa** | Los Tajibos (Hotel) |

---

## 1. ARCHIVO PRINCIPAL: EXCEL

### Borrador de información hotelera Septiembre - Octubre.xlsx

| Metadata | Valor |
|----------|-------|
| **Ubicación** | `Documentos/` |
| **Hojas** | 2 (Sept, Octubre) |
| **Total Rows** | 3,418 |
| **Tipo** | Output final / Reporte 13 consolidado |
| **Frecuencia** | Mensual, mes vencido |
| **Origen** | Manual - cruce de Opera + SIAT |

#### Estructura de Columnas

| Columna | Tipo | Completitud Sept | Completitud Oct | Origen |
|---------|------|------------------|-----------------|--------|
| CARNET DE EXTRANJERÍA, PASAPORTE O DOCUMENTO EQUIVALENTE DEL HUÉSPED | text | 99.3% (1680/1691) | 99.7% (1722/1727) | Manual desde Opera perfil |
| NACIONALIDAD | text | 100% | 99.9% | Manual desde Opera perfil |
| FECHA DE INGRESO | datetime | 100% | 100% | Opera D110/P112 |
| FECHA DE SALIDA | datetime | 100% | 100% | Opera D110/P112 |
| NUMERO DE FACTURA | float | 85.2% (1440/1691) | 39.3% (679/1727) | ⚠️ Opera + SIAT |
| CUF O NRO DE AUTORIZACION | text | 99.9% | 48.5% | SIAT |
| OBSERVACION | text | 0% | 1.0% | Manual |
| JUSTIFICACION | text | 0% | 0% | Manual |
| NIT O CI DEL BENEFICIARIO | text | 85.2% | 39.4% | SIAT |
| Nro. DE ROOM | int | 100% | 100% | Opera |
| NOMBRE DEL HUESPED | text | 100% | 100% | Opera |

#### ⚠️ Problemas de Calidad Detectados

1. **Octubre incompleto:** Solo 39% de facturas vs 85% en Sept
2. **CUF baja en Octubre:** 48.5% completitud (posible mes en proceso)
3. **Observaciones vacías:** Columnas OBSERVACION y JUSTIFICACION sin uso

---

## 2. ARCHIVOS CSV - Reportes de Opera

### 2.1 Reporte p112.csv (P112 - In-House Guests)

| Metadata | Valor |
|----------|-------|
| **Rows** | 5,596 |
| **Columns** | 55 |
| **Período** | Noviembre 2025 (23-Nov a 29-Nov visible) |
| **Tipo** | Export directo de Opera |
| **Frecuencia** | Puede ser diario/semanal |

#### Columnas Clave para Cruce

| Columna | Completitud | Valores Únicos | Uso |
|---------|-------------|----------------|-----|
| Room | 100% | 197 | 🔑 Key para cruce |
| Arrival | 100% | 71 | 🔑 Key para cruce |
| Departure | 100% | 61 | Filtro temporal |
| GuestName | 100% | 5,042 | Validación |
| ResvNameId | 100% | - | ID interno Opera |
| CompanyName | 52.2% | 263 | Facturación empresarial |
| Balance | 100% | - | Saldo pendiente |

#### Campos NO disponibles en P112
- ❌ Nacionalidad
- ❌ Número de pasaporte/documento
- ❌ Fecha de nacimiento

---

### 2.2 D110.csv (D110 - Guest Registration)

| Metadata | Valor |
|----------|-------|
| **Rows** | 90 |
| **Columns** | 19 |
| **Período** | Octubre 2025 (1-Oct, muestra parcial) |
| **Tipo** | Export Opera - Registro de huéspedes |

#### Columnas Clave para Cruce

| Columna | Completitud | Valores Únicos | Uso |
|---------|-------------|----------------|-----|
| RoomNo | 100% | 59 | 🔑 Key para cruce |
| ArrivalDate | 100% | 1 | 🔑 Key para cruce |
| DepartureDate | 100% | 7 | Filtro temporal |
| **Nationality** | 95.6% (86/90) | 12 | ✅ Dato objetivo |
| **IdentificationNumber** | 95.6% (86/90) | 86 | ✅ Dato objetivo |
| IdentificationType | 95.6% | 3 | Tipo documento |
| FirstName | 100% | 86 | Validación |
| LastName | 100% | 80 | Validación |
| DateOfBirth | 97.8% | 88 | Adicional |

#### Nacionalidades en D110

| Nacionalidad | Count |
|--------------|-------|
| Peru | ~30% |
| Bolivia | ~25% |
| Argentina | ~15% |
| Brasil | ~10% |
| Otros | ~20% |

---

### 2.3 AD154.csv (Billing/Transactions)

| Metadata | Valor |
|----------|-------|
| **Rows** | 20,000 |
| **Columns** | 13 |
| **Período** | Sep-Oct 2025 |
| **Tipo** | Export Opera - Transacciones facturación |

#### Columnas Clave para Cruce

| Columna | Completitud | Valores Únicos | Uso |
|---------|-------------|----------------|-----|
| BillNo | 100% | 938 | 🔑 Número de bill interno |
| Room | 99.98% | 231 | 🔑 Key para cruce |
| FiscalBillNo | 26.9% | 511 | Factura fiscal (SIAT) |
| BillGenerationDate | 100% | 12 | Fecha generación |
| DisplayName | 100% | 680 | Nombre huésped |
| TrxCode | 100% | - | Código transacción |
| TrxDate | 100% | 92 | Fecha transacción |
| FtDebit | ~70% | - | Monto débito |
| FtCredit | ~70% | - | Monto crédito |

#### ⚠️ Anomalía Detectada
- `FiscalBillNo` solo 27% completitud = muchas transacciones sin factura fiscal

---

## 3. MAPA DE RELACIONES

```mermaid
erDiagram
    P112 ||--o{ D110 : "Room + Arrival"
    D110 ||--o{ AD154 : "Room"
    D110 ||--o{ EXCEL_FINAL : "genera"
    AD154 ||--o{ EXCEL_FINAL : "FiscalBillNo"
    SIAT ||--o{ EXCEL_FINAL : "CUF"

    P112 {
        string Room PK
        date Arrival PK
        string GuestName
        string ResvNameId
    }

    D110 {
        string RoomNo PK
        date ArrivalDate PK
        string Nationality
        string IdentificationNumber
        string FirstName
        string LastName
    }

    AD154 {
        int BillNo PK
        string Room FK
        string FiscalBillNo
        float FtDebit
        float FtCredit
    }

    EXCEL_FINAL {
        string Pasaporte
        string Nacionalidad
        date FechaIngreso
        date FechaSalida
        int NumeroFactura
        string CUF
        int Room
        string NombreHuesped
    }
```

---

## 4. CAMPOS DE CRUCE IDENTIFICADOS

| Cruce | Campo A | Campo B | Match Type |
|-------|---------|---------|------------|
| P112 ↔ D110 | Room | RoomNo | Exacto |
| P112 ↔ D110 | Arrival | ArrivalDate | Requiere transformación formato |
| D110 ↔ AD154 | RoomNo | Room | Exacto (numérico) |
| D110 ↔ Excel Final | RoomNo | Nro. DE ROOM | Exacto |
| AD154 ↔ Excel Final | FiscalBillNo | NUMERO DE FACTURA | Parcial |

---

## 5. PROBLEMAS DE CALIDAD DETECTADOS

| ID | Archivo | Problema | Impacto | Severidad |
|----|---------|----------|---------|-----------|
| Q1 | D110 | Solo 90 registros (muestra parcial) | No cubre mes completo | ⚠️ Media |
| Q2 | D110 | 4 registros sin Nationality | Requiere búsqueda manual | 🟡 Baja |
| Q3 | AD154 | 73% sin FiscalBillNo | Dificulta cruce con SIAT | 🔴 Alta |
| Q4 | Excel Oct | 61% facturas faltantes | Mes posiblemente incompleto | ⚠️ Media |
| Q5 | P112 | Formato fecha diferente (DD/MM/YY vs ISO) | Requiere normalización | 🟡 Baja |
| Q6 | AD154 | Room tiene valores como "9962.0" (float) | Requiere cast a int | 🟡 Baja |

---

## 6. ORIGEN DE DATOS

| Archivo | Origen | Manual vs Automático |
|---------|--------|---------------------|
| Excel Final | Cruce manual Paula | 🔧 Manual |
| P112.csv | Export Opera | ⚡ Automático (trigger posible) |
| D110.csv | Export Opera | ⚡ Automático (Javier ya implementó) |
| AD154.csv | Export Opera | ⚡ Automático |

---

*Generado por Agent 2: EXCEL_MAPPER*
