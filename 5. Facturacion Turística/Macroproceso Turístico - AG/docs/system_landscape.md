# 🗺️ SYSTEM LANDSCAPE - Agent 3: SYSTEM_CARTOGRAPHER

---

## 1. TABLA DE SISTEMAS

| Sistema | Empresa | Tipo | Datos Manejados | Usuarios | Integraciones Conocidas |
|---------|---------|------|-----------------|----------|------------------------|
| **Opera PMS** | Los Tajibos | Property Management System | Reservas, check-in/out, perfiles huéspedes, habitaciones | Paula, Front Desk, Javier | Adriscan (escáner), Exports XML/CSV |
| **SIAT** | Gobierno Bolivia | Sistema Tributario | Facturas fiscales, CUF, NIT contribuyentes | Paula | ❌ Sin API conocida, manual |
| **Adriscan** | Proveedor externo | Escáner documentos | Pasaportes, CI, nacionalidades | Front Desk | Opera (escáner → perfil) |
| **Base de Datos SQL** | Comversa/HTJ | Almacenamiento | Reportes procesados, históricos | Javier | Opera (via XML parsing) |
| **SharePoint** | ❓ | Colaboración | (Descartado) | - | Descartado |
| **Excel Local** | Los Tajibos | Procesamiento manual | Cruces, validaciones, reporte final | Paula | Manual |

---

## 2. DIAGRAMA DE FLUJO DE DATOS

```mermaid
flowchart TB
    subgraph OPERA["🏨 OPERA PMS"]
        O1[Reservas]
        O2[Check-in/out]
        O3[Perfiles Huésped]
        O4[Reportes]
    end

    subgraph REPORTES["📄 REPORTES OPERA"]
        R1[P112<br/>In-House Guests]
        R2[D110<br/>Guest Registration]
        R3[AD154<br/>Billing/Transactions]
        R4[Policial<br/>Diario]
    end

    subgraph ADRISCAN["🔍 ADRISCAN"]
        A1[Escáner Documentos]
        A2[OCR Pasaportes/CI]
    end

    subgraph PROCESO_MANUAL["👤 PROCESO MANUAL"]
        M1[Descarga Local Server]
        M2[Cruce P112 + D110]
        M3[Búsqueda perfil x perfil]
        M4[Validación Paula]
    end

    subgraph SIAT["🏛️ SIAT"]
        S1[Facturas Fiscales]
        S2[CUF]
        S3[NIT Beneficiarios]
    end

    subgraph OUTPUT["📊 OUTPUT FINAL"]
        F1[Excel Consolidado<br/>Reporte 13]
        F2[Presentación Bimestral]
    end

    subgraph BD_COMVERSA["💾 BD COMVERSA"]
        DB1[(SQL Server<br/>IP Pública)]
    end

    %% Flujos
    O2 --> A1
    A1 -->|❌ Falla documentos nuevos| O3
    A2 --> O3

    O4 --> R1
    O4 --> R2
    O4 --> R3
    O4 --> R4

    R1 -->|Mensual| M1
    R2 -->|Mensual| M1
    R3 --> M1

    R2 -->|XML| DB1

    M1 --> M2
    M2 -->|Faltan pasaportes| M3
    M3 -->|Loop 1x1| O3
    M3 --> M4

    M4 --> F1
    S1 --> F1
    S2 --> F1
    S3 --> F1

    F1 --> F2

    style ADRISCAN fill:#ffcccc
    style M3 fill:#ffcccc
```

---

## 3. GAPS IDENTIFICADOS

### Sistemas Mencionados SIN Archivos

| Sistema | Mencionado en Transcript | Archivos Disponibles | Gap |
|---------|-------------------------|---------------------|-----|
| Opera | ✅ Extensivamente | ❌ Solo CSVs procesados | Falta acceso directo a exports |
| SIAT | ✅ "Otro bochicho" | ❌ Ninguno | Sin data, sin API conocida |
| Adriscan | ✅ Como problema | ❌ Ninguno | Sin logs de errores |
| Policial (diario) | ✅ Mencionado | ❌ Ninguno | Podría tener pasaportes |

### Archivos SIN Sistema Claro de Origen

| Archivo | Sistema Probable | Confirmación |
|---------|-----------------|--------------|
| Excel Final | Manual (Paula) | ✅ Confirmado |
| P112.csv | Opera | ✅ Confirmado |
| D110.csv | Opera | ✅ Confirmado |
| AD154.csv | Opera | ✅ Confirmado |

---

## 4. MAPA DE STAKEHOLDERS

| Persona | Rol | Sistemas Usados | Procesos Ejecutados |
|---------|-----|-----------------|---------------------|
| **Paula** | Operaciones Turísticas | Opera, Excel, SIAT | Descarga reportes, cruza datos, valida pasaportes 1x1, genera reporte final |
| **Javier** | IT/Desarrollo | Opera (API/XML), SQL Server | Parsea XML→BD, desarrolla automatizaciones |
| **Front Desk** | Recepción | Opera, Adriscan | Check-in, escaneo documentos |
| **Daniel Cardona** | Consultor Comversa | - | Diseña flujos automatización |
| **Nicolás** | ❓ | Excel, SharePoint | Sube archivos (pendiente) |
| **Iván** | ❓ Anterior | Opera | Manejaba marcaciones (ya no) |

---

## 5. INTEGRACIONES EXISTENTES

| De | A | Método | Estado |
|----|---|--------|--------|
| Opera → SQL Server | Javier | XML parsing + insert | 🟢 En desarrollo |
| Adriscan → Opera | Front Desk | Escáner OCR → perfil | ⚠️ Incompleto (docs nuevos fallan) |
| Opera → Local Server | Trigger | Descarga automática | ⚠️ Posible, no implementado |
| Excel → SIAT | Paula | Manual | 🔴 100% manual |

---

## 6. INTEGRACIONES FALTANTES (Oportunidades)

| De | A | Beneficio | Complejidad |
|----|---|-----------|-------------|
| Opera → BD automático | Elimina descarga manual | Media |
| BD → Excel | Genera reporte 13 automático | Media |
| Adriscan → BD huéspedes | Captura pasaportes al escanear | Alta (requiere proveedor) |
| SIAT → BD | Cruza facturas automático | ❓ Depende de API SIAT |

---

## 7. ARQUITECTURA ACTUAL vs PROPUESTA

### ACTUAL (As-Is)

```
Opera → [Manual Download] → Local Files → [Excel Manual] → [Manual SIAT lookup] → Report
         ↑                                      ↑
         Adriscan (incompleto)                  Paula (1x1)
```

### PROPUESTA (To-Be)

```
Opera → [Trigger Automático] → SQL Server → [Script Cruce] → [API SIAT?] → Report
         ↑                         ↑
         Adriscan (actualizado)    Consulta pasaportes BD
```

---

*Generado por Agent 3: SYSTEM_CARTOGRAPHER*
