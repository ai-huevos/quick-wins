# MATRIZ DE VARIABLES DE CONTRATOS
## Plataforma Legal - Grupo Doria Medina

**Fecha análisis:** 4 de febrero de 2026
**Templates analizados:** 29 archivos .docx
**Empresas:** Comversa, Bolivian Foods, Los Tajibos

---

## RESUMEN EJECUTIVO

| Métrica | Valor |
|---------|-------|
| Total variables identificadas | 127 |
| Variables comunes (3+ contratos) | 42 |
| Variables específicas por tipo | 85 |
| Fuentes de datos identificadas | 6 |

---

## 1. CATEGORÍAS DE VARIABLES

### A. DATOS DE LAS PARTES (PARTY DATA)

Estas variables provienen de la información de las partes contratantes.

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{PARTE_1_RAZON_SOCIAL}}` | Nombre de la empresa contratante | TODOS | Sistema/Fijo |
| `{{PARTE_1_NIT}}` | NIT de la empresa | TODOS | Sistema/Fijo |
| `{{PARTE_1_MATRICULA}}` | Matrícula de comercio | TODOS | Sistema/Fijo |
| `{{PARTE_1_DOMICILIO}}` | Dirección legal | TODOS | Sistema/Fijo |
| `{{PARTE_1_REPRESENTANTE_1}}` | Nombre del representante legal | TODOS | Sistema/Fijo |
| `{{PARTE_1_REPRESENTANTE_1_CI}}` | CI del representante | TODOS | Sistema/Fijo |
| `{{PARTE_1_REPRESENTANTE_2}}` | Segundo representante (si aplica) | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{PARTE_1_REPRESENTANTE_2_CI}}` | CI segundo representante | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{PARTE_1_PODER_NUMERO}}` | Número de escritura del poder | TODOS | Sistema/Fijo |
| `{{PARTE_1_PODER_FECHA}}` | Fecha del poder | TODOS | Sistema/Fijo |
| `{{PARTE_1_NOTARIA_NUMERO}}` | Número de notaría | TODOS | Sistema/Fijo |
| `{{PARTE_1_NOTARIA_CIUDAD}}` | Ciudad de la notaría | TODOS | Sistema/Fijo |
| `{{PARTE_1_NOTARIA_CARGO}}` | Nombre del notario | TODOS | Sistema/Fijo |
| `{{PARTE_2_NOMBRE}}` | Nombre completo del contratante/comprador | TODOS | Input Usuario |
| `{{PARTE_2_CI}}` | Cédula de identidad | TODOS | Input Usuario |
| `{{PARTE_2_CI_EXTENSION}}` | Extensión de CI (LP, SC, etc.) | TODOS | Input Usuario |
| `{{PARTE_2_DOMICILIO}}` | Dirección del contratante | TODOS | Input Usuario |
| `{{PARTE_2_CIUDAD}}` | Ciudad de domicilio | TODOS | Input Usuario |
| `{{PARTE_2_ZONA}}` | Zona de domicilio | Compraventa, Arrendamiento | Input Usuario |
| `{{PARTE_2_NACIONALIDAD}}` | Nacionalidad | Compraventa GT | Input Usuario |
| `{{PARTE_2_NIT}}` | NIT (si es empresa) | Servicios, Arrendamiento | Input Usuario |
| `{{PARTE_2_MATRICULA}}` | Matrícula comercio (si es empresa) | Proveedores, Servicios | Input Usuario |
| `{{PARTE_2_REPRESENTANTE}}` | Representante legal (si es empresa) | Proveedores, Servicios | Input Usuario |
| `{{PARTE_2_REPRESENTANTE_CI}}` | CI representante (si es empresa) | Proveedores, Servicios | Input Usuario |
| `{{PARTE_2_PODER_NUMERO}}` | Número poder (si es empresa) | Proveedores | Input Usuario |
| `{{PARTE_2_PODER_FECHA}}` | Fecha poder (si es empresa) | Proveedores | Input Usuario |

---

### B. DATOS DEL INMUEBLE/PROPIEDAD (PROPERTY DATA)

Variables relacionadas con bienes inmuebles - principalmente para Comversa (Green Tower).

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{INMUEBLE_TIPO}}` | Tipo (Oficina, Departamento, Parqueo, Local) | Compraventa, Arrendamiento | CRM/Sistema |
| `{{INMUEBLE_CODIGO}}` | Código interno (ej: D1802, OF1501) | Compraventa, Arrendamiento | CRM/Sistema |
| `{{INMUEBLE_PISO}}` | Número de piso | Compraventa, Arrendamiento | CRM/Sistema |
| `{{INMUEBLE_TORRE}}` | Torre (si aplica) | Compraventa, Arrendamiento | CRM/Sistema |
| `{{INMUEBLE_SUPERFICIE_M2}}` | Superficie en metros cuadrados | Compraventa, Arrendamiento | CRM/Sistema |
| `{{INMUEBLE_MATRICULA_DDRR}}` | Matrícula en Derechos Reales | Compraventa, Arrendamiento | Sistema Docs |
| `{{INMUEBLE_FOLIO_REAL}}` | Número de folio real | Compraventa | Sistema Docs |
| `{{INMUEBLE_UBICACION_DISTRITO}}` | Distrito urbanístico | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{INMUEBLE_UBICACION_UV}}` | Unidad Vecinal | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{INMUEBLE_UBICACION_MZA}}` | Manzana | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{INMUEBLE_UBICACION_LOTE}}` | Lote | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{INMUEBLE_DIRECCION}}` | Dirección completa | Compraventa, Arrendamiento | Sistema/Fijo |
| `{{EDIFICIO_NOMBRE}}` | Nombre del edificio | TODOS Comversa | Sistema/Fijo |
| `{{EDIFICIO_ESCRITURA_FRACCIONAMIENTO}}` | Escritura de fraccionamiento | Compraventa | Sistema/Fijo |
| `{{EDIFICIO_CODIGO_CATASTRAL}}` | Código catastral del edificio | Compraventa | Sistema/Fijo |

---

### C. DATOS FINANCIEROS (FINANCIAL DATA)

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{PRECIO_TOTAL_USD}}` | Precio total en dólares | Compraventa | Input Usuario |
| `{{PRECIO_TOTAL_BS}}` | Precio total en bolivianos | Servicios, Obras | Input Usuario |
| `{{PRECIO_TOTAL_LITERAL}}` | Precio en palabras | TODOS | Calculado |
| `{{PRECIO_UNITARIO}}` | Precio por unidad/m2 | Servicios, Obras | Input Usuario |
| `{{CANON_MENSUAL_USD}}` | Canon de arrendamiento USD | Arrendamiento | Input Usuario |
| `{{CANON_MENSUAL_BS}}` | Canon de arrendamiento Bs | Arrendamiento LTH | Input Usuario |
| `{{CANON_MENSUAL_LITERAL}}` | Canon en palabras | Arrendamiento | Calculado |
| `{{GARANTIA_MONTO}}` | Monto de garantía | Arrendamiento, Eventos | Input Usuario |
| `{{GARANTIA_MESES}}` | Equivalente en meses | Arrendamiento | Calculado |
| `{{TARIFA_NOCHE_USD}}` | Tarifa por noche (hotelería) | Hotelería LTH | Input Usuario |
| `{{TOTAL_NOCHES}}` | Cantidad de noches | Hotelería LTH | Input Usuario |
| `{{EXPENSAS_M2_USD}}` | Expensas por m2 | Arrendamiento GT | Sistema/Fijo |
| `{{INTERES_MORATORIO}}` | Porcentaje interés mora | Arrendamiento, Compraventa | Sistema/Fijo |
| `{{CUENTA_BANCO_USD}}` | Cuenta para pagos USD | TODOS | Sistema/Fijo |
| `{{CUENTA_BANCO_BS}}` | Cuenta para pagos Bs | TODOS | Sistema/Fijo |
| `{{ANTICIPO_PORCENTAJE}}` | % de anticipo | Servicios, Obras | Input Usuario |
| `{{ANTICIPO_MONTO}}` | Monto del anticipo | Servicios, Obras | Calculado |

---

### D. DATOS TEMPORALES (DATE/TIME DATA)

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{CONTRATO_FECHA_DIA}}` | Día de firma | TODOS | Input Usuario |
| `{{CONTRATO_FECHA_MES}}` | Mes de firma | TODOS | Input Usuario |
| `{{CONTRATO_FECHA_ANIO}}` | Año de firma | TODOS | Input Usuario |
| `{{CONTRATO_CIUDAD}}` | Ciudad de firma | TODOS | Sistema/Fijo |
| `{{PLAZO_DURACION}}` | Duración del contrato | Arrendamiento, Servicios | Input Usuario |
| `{{PLAZO_UNIDAD}}` | Unidad (meses, años, días) | Arrendamiento, Servicios | Input Usuario |
| `{{PLAZO_INICIO}}` | Fecha de inicio | Arrendamiento, Servicios | Input Usuario |
| `{{PLAZO_FIN}}` | Fecha de finalización | Arrendamiento, Servicios | Calculado |
| `{{GRACIA_DIAS}}` | Período de gracia | Arrendamiento LTH | Input Usuario |
| `{{EVENTO_FECHA_INICIO}}` | Fecha inicio evento | Eventos LTH | Input Usuario |
| `{{EVENTO_FECHA_FIN}}` | Fecha fin evento | Eventos LTH | Input Usuario |
| `{{HOSPEDAJE_CHECK_IN}}` | Fecha check-in | Hotelería LTH | Input Usuario |
| `{{HOSPEDAJE_CHECK_OUT}}` | Fecha check-out | Hotelería LTH | Input Usuario |
| `{{IMPBI_GESTION_PAGADA}}` | Última gestión IMPBI pagada | Compraventa | Input Usuario |
| `{{OBRA_PLAZO_DIAS}}` | Plazo de obra en días | Obras BF | Input Usuario |
| `{{VALIDEZ_OFERTA_DIAS}}` | Validez de la oferta | Eventos LTH | Sistema/Fijo |

---

### E. DATOS TÉCNICOS/OPERATIVOS (TECHNICAL DATA)

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{CONTRATO_CITE}}` | Número de cite/referencia | TODOS LTH | Sistema/Auto |
| `{{CONTRATO_NUMERO}}` | Número de contrato | TODOS | Sistema/Auto |
| `{{PROYECTO_NOMBRE}}` | Nombre del proyecto | Obras BF | Input Usuario |
| `{{PROYECTO_UBICACION}}` | Ubicación del proyecto | Obras BF | Input Usuario |
| `{{OBRA_DESCRIPCION}}` | Descripción de la obra | Obras BF, Comversa | Input Usuario |
| `{{SUPERVISOR_NOMBRE}}` | Nombre del supervisor | Obras BF | Input Usuario |
| `{{SALON_NOMBRE}}` | Nombre del salón (eventos) | Eventos LTH | Input Usuario |
| `{{HABITACION_TIPO}}` | Tipo de habitación | Hotelería LTH | Input Usuario |
| `{{HABITACION_CANTIDAD}}` | Cantidad de habitaciones | Hotelería LTH | Input Usuario |
| `{{SERVICIO_TIPO}}` | Tipo de servicio contratado | Servicios | Input Usuario |
| `{{LOCAL_SUPERFICIE}}` | Superficie del local | Arrendamiento LTH | Input Usuario |

---

### F. DATOS LEGALES/DOCUMENTALES (LEGAL DATA)

| Variable | Descripción | Contratos que la usan | Fuente de Datos |
|----------|-------------|----------------------|-----------------|
| `{{HIPOTECA_ASIENTO}}` | Asiento de hipoteca | Compraventa | Sistema Docs |
| `{{HIPOTECA_PLAZO_CANCELACION}}` | Plazo para cancelar hipoteca | Compraventa | Sistema/Fijo |
| `{{ESCRITURA_FRACCIONAMIENTO_NUMERO}}` | Número escritura fraccionamiento | Compraventa | Sistema/Fijo |
| `{{ESCRITURA_FRACCIONAMIENTO_FECHA}}` | Fecha escritura fraccionamiento | Compraventa | Sistema/Fijo |
| `{{NOTARIA_FRACCIONAMIENTO}}` | Notaría del fraccionamiento | Compraventa | Sistema/Fijo |
| `{{RESOLUCION_CATASTRO}}` | Resolución administrativa catastro | Compraventa | Sistema/Fijo |
| `{{ARBITRAJE_CAMARA}}` | Cámara de arbitraje | TODOS LTH | Sistema/Fijo |

---

## 2. MATRIZ POR TIPO DE CONTRATO

### COMVERSA

| Contrato | Variables Requeridas | Complejidad |
|----------|---------------------|-------------|
| **Minuta Compraventa GT** | 45 variables | ALTA |
| **Contrato Compraventa GT** | 52 variables | ALTA |
| **Contrato Arrendamiento GT** | 38 variables | MEDIA |
| **Contrato Servicios Mano Obra** | 28 variables | MEDIA |
| **Contrato Provisión e Instalación** | 32 variables | MEDIA |
| **Contrato Provisión Equipos** | 30 variables | MEDIA |

### LOS TAJIBOS

| Contrato | Variables Requeridas | Complejidad |
|----------|---------------------|-------------|
| **Contrato Hotelería Ventas** | 22 variables | BAJA |
| **Contrato Eventos** | 28 variables | MEDIA |
| **Contrato Arrendamiento Local** | 25 variables | BAJA |
| **Contrato Cuenta Corriente** | 18 variables | BAJA |
| **Contrato MKT Servicios** | 24 variables | BAJA |

### BOLIVIAN FOODS

| Contrato | Variables Requeridas | Complejidad |
|----------|---------------------|-------------|
| **Contrato Instalaciones Eléctricas** | 35 variables | MEDIA |
| **Contrato Obras Civiles** | 38 variables | MEDIA |
| **Contrato Servicios IT** | 30 variables | MEDIA |
| **Contrato Comercial Proveedor** | 26 variables | BAJA |

---

## 3. VARIABLES POR FUENTE DE DATOS

### Sistema/Fijo (Predefinidas - No requieren input)
Variables que son constantes por empresa o están en el sistema.

```
PARTE_1_* (datos de Comversa/BF/LTH)
EDIFICIO_* (datos Green Tower)
CUENTA_BANCO_*
INTERES_MORATORIO
EXPENSAS_M2_USD
ARBITRAJE_CAMARA
```

**Total: 35 variables** - Se autocompletan

### CRM/Sistema de Ventas
Variables que vienen del sistema comercial.

```
INMUEBLE_CODIGO
INMUEBLE_TIPO
INMUEBLE_PISO
INMUEBLE_TORRE
INMUEBLE_SUPERFICIE_M2
INMUEBLE_MATRICULA_DDRR
```

**Total: 12 variables** - Integración con CRM

### Sistema de Documentos
Variables que vienen del repositorio documental.

```
INMUEBLE_FOLIO_REAL
HIPOTECA_ASIENTO
ESCRITURA_*
RESOLUCION_CATASTRO
```

**Total: 8 variables** - Integración con SharePoint/Docs

### Input Usuario (Manual)
Variables que debe ingresar el solicitante.

```
PARTE_2_* (datos del contratante)
PRECIO_*
PLAZO_*
FECHA_*
PROYECTO_*
SERVICIO_*
```

**Total: 52 variables** - Formulario estructurado

### Calculado (Automático)
Variables que se derivan de otras.

```
PRECIO_TOTAL_LITERAL (de PRECIO_TOTAL)
CANON_MENSUAL_LITERAL (de CANON_MENSUAL)
PLAZO_FIN (de PLAZO_INICIO + PLAZO_DURACION)
ANTICIPO_MONTO (de PRECIO_TOTAL * ANTICIPO_PORCENTAJE)
GARANTIA_MESES (de GARANTIA_MONTO / CANON_MENSUAL)
```

**Total: 12 variables** - Generación automática

### Auto-Generado
Variables que el sistema asigna automáticamente.

```
CONTRATO_CITE
CONTRATO_NUMERO
CONTRATO_FECHA_* (fecha actual)
```

**Total: 8 variables** - Secuenciales/timestamp

---

## 4. PATRONES DE PLACEHOLDER IDENTIFICADOS

Los templates usan diferentes formatos para marcar variables:

| Patrón | Ejemplo | Contratos |
|--------|---------|-----------|
| Línea en blanco | `_____________` | Minuta GT, Compraventa |
| XXXX | `XXXXXXXX` | LTH Hotelería, Eventos |
| Puntos suspensivos | `…………………` | LTH Ventas |
| Corchetes descriptivos | `[nombre]` | Algunos BF |
| Texto placeholder | `(incluir lo que corresponda)` | Servicios Comversa |
| Variable marcada | `No. ____` | Arrendamiento |

**Recomendación:** Estandarizar a formato `{{VARIABLE_NOMBRE}}` para facilitar mail-merge.

---

## 5. DEPENDENCIAS ENTRE VARIABLES

```mermaid
graph TD
    A[INMUEBLE_CODIGO] --> B[INMUEBLE_SUPERFICIE_M2]
    A --> C[INMUEBLE_MATRICULA_DDRR]
    A --> D[INMUEBLE_PISO]
    A --> E[INMUEBLE_TORRE]

    F[PRECIO_TOTAL_USD] --> G[PRECIO_TOTAL_LITERAL]
    F --> H[ANTICIPO_MONTO]

    I[CANON_MENSUAL_USD] --> J[CANON_MENSUAL_LITERAL]
    I --> K[GARANTIA_MESES]

    L[PLAZO_INICIO] --> M[PLAZO_FIN]
    N[PLAZO_DURACION] --> M

    O[PARTE_2_TIPO] -->|Persona| P[PARTE_2_CI]
    O -->|Empresa| Q[PARTE_2_NIT]
    O -->|Empresa| R[PARTE_2_REPRESENTANTE]
```

---

## 6. FORMULARIO ESTRUCTURADO PROPUESTO

### Paso 1: Identificación del Contrato
- Empresa (Comversa / BF / LTH)
- Tipo de contrato (dropdown según empresa)
- Fecha requerida

### Paso 2: Datos de la Contraparte
- Tipo (Persona Natural / Persona Jurídica)
- [Campos dinámicos según tipo]

### Paso 3: Datos del Objeto (según tipo de contrato)
- [Compraventa/Arrendamiento] → Selector de inmueble
- [Servicios/Obras] → Descripción + Presupuesto
- [Hotelería] → Fechas + Habitaciones
- [Eventos] → Fecha + Salón + Servicios

### Paso 4: Condiciones Comerciales
- Precio/Canon
- Forma de pago
- Plazos
- Garantías

### Paso 5: Validación
- Checklist de documentos requeridos
- Preview del contrato generado

---

## 7. RECOMENDACIONES PARA AUTOMATIZACIÓN

### Alta Prioridad (Fase 1)
1. **Minuta Compraventa GT** - Más volumen, 45 variables pero altamente estructuradas
2. **Contrato Arrendamiento GT** - 38 variables, muy repetitivo
3. **Contrato Hotelería LTH** - 22 variables, simple

### Media Prioridad (Fase 2)
4. **Contrato Servicios Mano Obra** - Templates con campos genéricos
5. **Contrato Eventos LTH** - Requiere anexos dinámicos
6. **Contratos BF Obras** - Similares entre sí, consolidables

### Baja Prioridad (Fase 3)
7. **Contratos comerciales BF** - Muy variables, baja frecuencia
8. **Contratos especializados** - IT, Marketing (caso por caso)

---

## 8. ANEXO: MAPEO COMPLETO POR CONTRATO

### A. MINUTA COMPRAVENTA GT (Comversa)

```
SECCIÓN: ENCABEZADO
├── CONTRATO_CODIGO: "GTLPZ-M 00/202_"
└── CONTRATO_ANIO: "202_"

SECCIÓN: CLÁUSULA PRIMERA - PARTES
├── VENDEDORA (FIJO)
│   ├── PARTE_1_RAZON_SOCIAL: "COMPAÑÍA DE INVERSIONES COMVERSA S.A."
│   ├── PARTE_1_MATRICULA: "292738028"
│   ├── PARTE_1_NIT: "292738028"
│   ├── PARTE_1_DOMICILIO: "Piso 19 del Edificio Green Tower..."
│   ├── PARTE_1_REPRESENTANTE_1: "Armando Ramiro Gumucio Karstulovic"
│   ├── PARTE_1_REPRESENTANTE_1_CI: "2354847"
│   ├── PARTE_1_REPRESENTANTE_2: "Martín Gonzalo Belaunde Sánchez"
│   ├── PARTE_1_REPRESENTANTE_2_CI: "2376863"
│   ├── PARTE_1_PODER_NUMERO: "2345/2023"
│   ├── PARTE_1_PODER_FECHA: "2 de agosto de 2023"
│   ├── PARTE_1_NOTARIA_NUMERO: "44"
│   └── PARTE_1_NOTARIA_CARGO: "Dra. Patricia Rivera Sempértegui"
│
└── COMPRADOR (INPUT)
    ├── PARTE_2_NOMBRE: "_____________"
    ├── PARTE_2_CI: "_____"
    ├── PARTE_2_DOMICILIO: "_______"
    ├── PARTE_2_ZONA: "_______"
    └── PARTE_2_CIUDAD: "_____"

SECCIÓN: CLÁUSULA SEGUNDA - DERECHO PROPIETARIO
└── INMUEBLE_DIRECCION: "AV. GRAL. JOSE B. N° 1087-1075..."

SECCIÓN: CLÁUSULA CUARTA - PRECIO
├── PRECIO_TOTAL: "_____________"
└── PRECIO_DESGLOSE: [Según inmuebles]

SECCIÓN: CLÁUSULA SEXTA - IMPUESTOS
├── IMPBI_GESTION_PAGADA: "____"
└── IMPBI_GESTION_COMPRADOR: "____"

SECCIÓN: CLÁUSULA DÉCIMA PRIMERA - ACEPTACIÓN
├── CONTRATO_FECHA_DIA: "____"
├── CONTRATO_FECHA_MES: "_____"
└── CONTRATO_FECHA_ANIO: "_____"
```

### B. CONTRATO ARRENDAMIENTO GT (Comversa)

```
SECCIÓN: CLÁUSULA PRIMERA - PARTES
├── ARRENDADOR (FIJO - Similar a Compraventa)
└── ARRENDATARIO (INPUT)
    ├── PARTE_2_NOMBRE: "___________________"
    ├── PARTE_2_CI: "_____________"
    ├── PARTE_2_DOMICILIO: "____________"
    └── PARTE_2_CIUDAD: "__________________"

SECCIÓN: CLÁUSULA SEGUNDA - DERECHO PROPIETARIO
├── INMUEBLE_TIPO: "__________"
├── INMUEBLE_SUPERFICIE: "__________m2"
├── INMUEBLE_PISO: "___"
├── INMUEBLE_TORRE: "___"
└── INMUEBLE_MATRICULA: "________________"

SECCIÓN: CLÁUSULA CUARTA - PLAZO
├── PLAZO_DURACION: "____________________"
├── PLAZO_INICIO: "_______________"
└── PLAZO_FIN: "_____________"

SECCIÓN: CLÁUSULA QUINTA - CANON
├── CANON_MENSUAL_USD: "_______"
├── CANON_MENSUAL_LITERAL: "__________________"
└── PARTE_2_NIT: "______________"

SECCIÓN: CLÁUSULA SEXTA - GARANTÍA
├── GARANTIA_MONTO: "___________"
└── GARANTIA_LITERAL: "___________________________"

SECCIÓN: CLÁUSULA OCTAVA - EXPENSAS
├── EXPENSAS_OFICINA_M2: "USD2.20"
└── EXPENSAS_PARQUEO_M2: "USD2.00"
```

### C. CONTRATO HOTELERÍA LTH

```
SECCIÓN: ENCABEZADO
└── CONTRATO_CITE: "LTH 0XX/2025"

SECCIÓN: CLÁUSULA PRIMERA - PARTES
├── HOTEL (FIJO)
│   ├── PARTE_1_RAZON_SOCIAL: "SOCIEDAD HOTELERA LOS TAJIBOS S.A."
│   ├── PARTE_1_MATRICULA: "1015531026"
│   ├── PARTE_1_NIT: "1015531026"
│   ├── PARTE_1_REPRESENTANTE: "FABIAN SAMUEL DORIA MEDINA MONJE"
│   ├── PARTE_1_CI: "4744947 LP"
│   ├── PARTE_1_PODER_NUMERO: "885/2023"
│   └── PARTE_1_NOTARIA: "Nro. 110 - Dra. Ericka Jenny Lopez Rojas"
│
└── CONTRATANTE (INPUT)
    ├── PARTE_2_NOMBRE: "XXXXXXXX"
    ├── PARTE_2_CI: "XXXXX LP"
    └── PARTE_2_DOMICILIO: "Av. Sanchez Lima Nro. XXXX Zona Sopocachi"

SECCIÓN: CLÁUSULA SEGUNDA - OBJETO
├── TOTAL_NOCHES: "64"
├── HOSPEDAJE_CHECK_IN: "12 de mayo de 2025"
├── HOSPEDAJE_CHECK_OUT: "19 de mayo de 2025"
└── PRECIO_TOTAL_USD: "XXXX.00"

SECCIÓN: CLÁUSULA TERCERA - TARIFAS
├── TARIFA_NOCHE_USD: "XXX"
└── TARIFA_VALIDEZ: "25 de mayo 202X"

SECCIÓN: CLÁUSULA QUINTA - PAGO
└── PAGO_FECHA_LIMITE: "08 de mayo de 202X"

SECCIÓN: CLÁUSULA SEXTA - PLAZO
└── CONTRATO_VIGENCIA: "25 de mayo de 202X"
```

---

## 9. PRÓXIMOS PASOS

1. **Validar con equipo legal** las variables identificadas
2. **Estandarizar formatos** de placeholder en todos los templates
3. **Crear base de datos** de inmuebles con todas sus variables
4. **Desarrollar formulario** de solicitud con campos dinámicos
5. **Implementar generador** de documentos (mail-merge)
6. **Integrar con CRM** para auto-completar datos de inmuebles

---

**Documento generado por Legal Automation Swarm**
*Análisis forense de templates contractuales para automatización*
