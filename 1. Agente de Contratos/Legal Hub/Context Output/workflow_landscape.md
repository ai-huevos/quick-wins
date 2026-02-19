# WORKFLOW LANDSCAPE - LEGAL AUTOMATION PLATFORM
## Grupo Doria Medina - Área Legal

**Generated:** February 4, 2026
**Analysis Period:** November 2023 - February 2026
**Scope:** Comversa, Bolivian Foods, Hotel Los Tajibos
**Status:** Comprehensive workflow mapping for automation readiness

---

## 1. APPROVAL FLOW TABLES BY COMPANY

### 1.1 COMVERSA - Approval Chains

#### Contract Type: Minuta Transferencia GT (Property Transfer)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----|
| **COMVERSA** | **Minuta Transferencia** | Cualquier monto | Comercial SCZ (Camila Roca) | Abogada Externa (Dra. Silvia Vaca) | Legal Comversa (Gabriela Loza) | Juan José Castellón (Financiero) | **5-7 días** |

**Process Flow:**
1. Comercial SCZ identifica inmuebles a transferir
2. Envía solicitud a Dra. Silvia Vaca (con copia a Legal)
3. Legal Comversa obtiene documentación (Folio Real, Cert. Catastral, Plano USO)
4. Dra. Vaca elabora minuta de transferencia
5. Gabriela Loza revisa minuta (legal completeness)
6. Juan José Castellón revisa aspectos financieros (precio y forma de pago)
7. Minuta enviada a Dra. Vaca para firma de partes
8. Archivo en sistema de registros

**Bottlenecks:**
- Manual document search in shared folder (30-60 min per transfer)
- Multiple back-and-forth reviews between external lawyer and internal legal
- Coordinating availability of multiple reviewers

---

#### Contract Type: Contrato Arrendamiento GT (Real Estate Lease)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|-----------|-----|
| **COMVERSA** | **Contrato Arrendamiento** | Cualquier monto | Dirección Comercial | Gerencia General (if modifications) | Gabriela Loza (Legal) | Dirección Comercial | **3-5 días** |

**Process Flow:**
1. Dirección Comercial prepares lease using standard template
2. Modifies based on negotiation terms (duration, payment, grace period)
3. Sends to Gabriela Loza for legal review
4. If significant changes from standard terms → Gerencia General approval needed
5. Gabriela approves and returns
6. Dirección Comercial executes with tenant

**Bottlenecks:**
- Lack of clarity on when Gerencia General approval is "necessary"
- Terms not always finalized with tenant before contract sent to legal
- Multiple clarification cycles when lease terms incomplete

---

#### Contract Type: Contratos de Servicios (Service Contracts)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----|
| **COMVERSA** | **Servicios Generales** | < 50,000 Bs | Solicitante de Área | Gabriela Loza | - | Gerencia General | **5-7 días** |
| **COMVERSA** | **Servicios Generales** | 50,000-200,000 Bs | Solicitante + Director | Gabriela Loza | Gerencia General | Gerencia General | **7-10 días** |
| **COMVERSA** | **Servicios Generales** | > 200,000 Bs | Solicitante + Director | Gerencia General | Gabriela Loza | Samuel Doria Medina | **CRÍTICA (24h)** |

**Process Flow:**
1. Area solicita contrato de servicios
2. Información a menudo incompleta (falta claridad sobre alcance, pago, responsabilidades)
3. Multiple clarification cycles with requester to understand:
   - Exact scope of work
   - Payment structure
   - Timeline for completion
   - Quality/acceptance criteria
4. Gabriela elaborates or reviews contract
5. Escalation per amount thresholds
6. Final signing authorization

**Pain Points - "Approval Rules Confused":**
- No clear threshold definitions
- Requester often doesn't have complete information
- Lateral coordination needed between departments
- 2-3 clarification cycles typical (vs. 1-2 for other types)

---

### 1.2 HOTEL LOS TAJIBOS - Approval Chains

#### Contract Type: Contratos Comerciales (Area Ventas)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----|
| **LOS TAJIBOS** | **Ventas/Servicios** | < 50,000 Bs | Gerente Ventas | Gabriela Loza o Gonzalo Cadena | - | Dirección Finanzas | **3-5 días** |
| **LOS TAJIBOS** | **Ventas/Servicios** | 50,000-150,000 Bs | Gerente Ventas | Gabriela Loza o Gonzalo Cadena | Subgerencia General | Dirección Finanzas | **5-7 días** |
| **LOS TAJIBOS** | **Ventas/Servicios** | > 150,000 Bs | Gerente Ventas | Subgerencia General | Gabriela Loza | Dirección Finanzas + Director | **7-10 días** |

**Process Flow (Contracts Created by Tajibos):**
1. Gerente/Directora Ventas drafts contract from model (1h)
2. Envía a revisión legal (Gabriela Loza o Gonzalo Cadena) (1-2 días)
3. Obtiene modificaciones del área legal
4. Ejecutivo realiza modificaciones y reenvía (30 min)
5. Área legal aprueba (1 día)
6. Ventas envía a cliente para revisión (1-2 días)
7. Client returns with modifications or approval
8. Envío para firma a Dirección Finanzas (representante legal Tajibos) (1 día)
9. Envío para firma al cliente (1-2 días)
10. Recepción y almacenamiento contrato firmado (20 min)

**Total Timeline:** 5-8 días (excluding client external delays)

**Bottlenecks:**
- Back-and-forth between Ventas and Legal (can exceed 2-3 iterations)
- Client review phase adds unpredictable delays
- Lack of clear specifications on what "aprobado" looks like

---

#### Contract Type: Contratos Comerciales (Area Marketing - Service Exchanges/Vendor Contracts)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Aprobador 4 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----------|-----|
| **LOS TAJIBOS** | **Marketing/Proveedores** | < 75,000 Bs | Ejecutivo Marketing | Dirección Marketing | Gabriela Loza | - | Dirección Marketing | **7-10 días** |
| **LOS TAJIBOS** | **Marketing/Proveedores** | 75,000-200,000 Bs | Ejecutivo Marketing | Dirección Marketing | Gabriela Loza | Subgerencia General | Dirección Marketing + Finanzas | **10-15 días** |
| **LOS TAJIBOS** | **Marketing/Proveedores** | > 200,000 Bs | Ejecutivo Marketing | Dirección Marketing | Subgerencia General | Gabriela Loza | Director + Subgerencia General | **15 días+** |

**Process Flow (Marketing Internal Contracts):**
1. Ejecutivo Marketing drafts from model using info from Dirección Marketing (1h)
2. Envía a Dirección de Marketing para revisión y aprobación (45 min)
3. Dirección Marketing realiza cambios/aprobación (45 min)
4. Ejecutivo realiza modificaciones (20 min)
5. Envía nuevamente a Dirección Marketing para revisión final (20 min)
6. Obtiene aprobación final
7. Envío a cliente o proveedor para revisión (1-2 días)
8. Cliente/proveedor responde con modificaciones o aprobación
9. Envío a representantes legales (Dirección Marketing + Subgerencia/Dirección Finanzas según monto)
10. Firma de partes (1 día)
11. Procede a facturación y cierre (0.5 día)
12. Envío y almacenamiento de contrato firmado (0.5 día)

**Total Timeline:** 7-10 días + client review delays

**Bottlenecks:**
- Multiple review cycles between Ejecutivo and Dirección Marketing
- Client/vendor review phase unpredictable
- Distinction between "Subgerencia General" vs "Dirección Finanzas" authority unclear

---

#### Contract Type: Contratos Externos (Client/Vendor-Initiated)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Aprobador 4 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----------|-----|
| **LOS TAJIBOS** | **Externos - Comerciales** | < 100,000 Bs | Gerente/Ejecutivo | Dirección Ventas/Marketing | Gabriela Loza | - | Dirección Finanzas | **5-8 días** |
| **LOS TAJIBOS** | **Externos - Comerciales** | 100,000-250,000 Bs | Gerente/Ejecutivo | Dirección Ventas/Marketing | Gabriela Loza | Subgerencia General | Dirección Finanzas | **8-12 días** |
| **LOS TAJIBOS** | **Externos - Comerciales** | > 250,000 Bs | Gerente/Ejecutivo | Dirección Ventas/Marketing | Subgerencia General | Gabriela Loza | Director + Subgerencia General | **12-15 días** |

**Process Flow (External Contract Review):**
1. Recepción de contrato de cliente o proveedor (Ejecutivo)
2. Revisión y modificación por Ejecutivo (1h)
3. Envío a Dirección de Ventas/Marketing para revisión (30 min)
4. Modificaciones realizadas (30 min)
5. Envío a Legal para revisión (1-2 días)
6. Legal realiza modificaciones
7. Aprobación de Dirección Ventas/Marketing (30 min)
8. Firma de contrato por cliente/proveedor y representantes legales (1 día)
9. Una vez firmado por 2 partes → facturación y cierre (0.5 día)
10. Envío y almacenamiento de contrato firmado (20 min)

**Total Timeline:** 5-8 días (legal review is primary bottleneck)

**Critical Note:** Legal review (Gabriela Loza) is the single point of delay when processing external contracts. No documented SLA for legal review.

---

### 1.3 BOLIVIAN FOODS - Approval Chains (Limited Documentation)

| Empresa | Tipo Contrato | Monto Umbral | Aprobador 1 | Aprobador 2 | Aprobador 3 | Firma Final | SLA |
|---------|---------------|--------------|------------|-------------|------------|-----------|-----|
| **BOLIVIAN FOODS** | **Contratos Comerciales** | Cualquier monto | Solicitante (Patricia Urdininea) | Gabriela Loza | - | Patricia Urdininea | **VARIABLE** |
| **BOLIVIAN FOODS** | **Servicios Generales** | Cualquier monto | Department Manager | Gabriela Loza (if legal review needed) | Patricia Urdininea | Patricia Urdininea | **VARIABLE** |

**Process Notes:**
- No formal approval rules documented for Bolivian Foods
- Patricia Urdininea acts as primary contact/requester
- Requests often lack specificity (5/10 average), requiring 2.5-3 clarification cycles
- 60-80 requests per year (highest volume of any requester)
- Average response time: varies 3-7 días depending on urgency marking and specificity

**Pain Points:**
- Lack of formal documentation on approval thresholds
- High clarification cycles due to low initial specificity
- No SLA framework established
- Bottleneck: Gabriela's availability for review

---

## 2. WORKFLOW DIAGRAMS (MERMAID FLOWCHARTS)

### 2.1 Minuta Transferencia GT - Comversa (Property Transfer)

```mermaid
flowchart TD
    A["📧 SOLICITUD<br/>Comercial SCZ (Camila Roca)<br/>Inmuebles a transferir"] -->|Copia a Legal| B["📋 VALIDACIÓN<br/>Legal Comversa<br/>Verifica documentación"]

    B -->|Busca en carpeta| C["🔍 BÚSQUEDA DOCUMENTOS<br/>Folio Real<br/>Cert. Catastral<br/>Plano USO SUELO<br/>⏱️ 30-60 min"]

    C -->|Problemas?| D["⚠️ GESTIÓN EXTERNA<br/>Coordina con Fernando Saravia<br/>o Derechos Reales"]
    D -->|Documentos obtenidos| C

    C -->|Documentos completos| E["📤 ENVÍO A EXTERNA<br/>Dra. Silvia Vaca<br/>Santa Cruz"]

    E -->|Recibe docs| F["✍️ ELABORACIÓN<br/>Dra. Silvia Vaca<br/>Redacta minuta<br/>⏱️ 1-2 días"]

    F -->|Envía minuta| G["👀 REVISIÓN LEGAL<br/>Gabriela Loza<br/>Completeness check<br/>Cláusulas apropiadas<br/>⏱️ 30 min"]

    G -->|Issues encontradas?| H["🔄 CORRECCIONES<br/>Dra. Vaca<br/>Realiza cambios<br/>⏱️ 20 min"]
    H -->|Minuta revisada| G

    G -->|Aprobada| I["💰 REVISIÓN FINANCIERA<br/>Juan José Castellón<br/>Precio y forma de pago<br/>⏱️ 15 min"]

    I -->|Aprovisioning finalizado?| J["📑 REVISIÓN FINAL<br/>Gabriela Loza<br/>Aprobación final<br/>⏱️ 15 min"]

    J -->|Aprobado| K["🔐 FIRMA<br/>Dra. Silvia Vaca<br/>Obtiene firmas de partes<br/>⏱️ 2-3 días"]

    K -->|Contrato firmado| L["📁 ARCHIVO<br/>Sistema de registros<br/>Notary file"]

    L -->|✅ COMPLETADO| M["📊 RESULTADO FINAL<br/>Minuta protocolarizada<br/>Transferencia registrada"]

    style A fill:#fff4e6
    style M fill:#e6f3ff
    style C fill:#ffe6e6
    style G fill:#fff0e6
    style J fill:#fff0e6
    style K fill:#e6f3ff
```

**SLA:** 5-7 días
**Critical Path:** Documentation search → External lawyer review → Legal review → Financial review → Signature coordination

---

### 2.2 Contrato Arrendamiento GT - Comversa (Lease Agreement)

```mermaid
flowchart TD
    A["📧 SOLICITUD<br/>Dirección Comercial<br/>Nueva locación o renovación"] -->|Información de negociación| B["📋 VALIDACIÓN<br/>Dirección Comercial<br/>¿Términos finalizados?"]

    B -->|No| C["❓ FALTA INFORMACIÓN<br/>- Plazo<br/>- Forma de pago<br/>- Período de gracia<br/>- Depósito"]
    C -->|Requiere aclaración| B

    B -->|Sí| D["✍️ ELABORACIÓN<br/>Usa template estándar<br/>Modifica según términos<br/>⏱️ 1-2 horas"]

    D -->|Cambios significativos?| E["🔔 ESCALA A GERENCIA<br/>¿Requiere aprobación<br/>Gerencia General?"]

    E -->|Cambios mayores| F["✅ APROBACIÓN<br/>Gerencia General<br/>Revisión estratégica<br/>⏱️ 1 día"]

    E -->|Cambios menores| G["👀 REVISIÓN LEGAL<br/>Gabriela Loza<br/>Completeness<br/>Cláusulas standard<br/>⏱️ 30 min"]

    F -->|Aprobado| G

    G -->|Issues?| H["🔄 CORRECCIONES<br/>Dirección Comercial<br/>Realiza cambios<br/>⏱️ 20 min"]
    H -->|Versión revisada| G

    G -->|Aprobado| I["📤 EJECUCIÓN<br/>Dirección Comercial<br/>Envía a inquilino<br/>Coordina firma<br/>⏱️ 2-3 días"]

    I -->|Firmado| J["📁 ARCHIVO<br/>Sistema de registros<br/>Expediente arrendamiento"]

    J -->|✅ COMPLETADO| K["📊 CONTRATO VIGENTE<br/>Términos en lugar<br/>Cobro de renta"]

    style A fill:#fff4e6
    style K fill:#e6f3ff
    style B fill:#fff0e6
    style E fill:#ffe6e6
    style G fill:#fff0e6
```

**SLA:** 3-5 días (assuming terms pre-negotiated)
**Bottleneck:** Terms not finalized before legal review → causes 2-3 clarification cycles
**Key Issue:** Threshold for "when Gerencia General approval needed" is UNCLEAR

---

### 2.3 Contrato Comercial - Los Tajibos (Sales/Marketing)

```mermaid
flowchart TD
    A["📧 SOLICITUD VENTAS/MARKETING<br/>Gerente/Ejecutivo<br/>Nuevo cliente/contrato"] -->|Info recopilada| B["📋 VALIDACIÓN INTERNA<br/>Gerente/Ejecutivo<br/>¿Info completa?"]

    B -->|No| C["❓ FALTA INFORMACIÓN<br/>- NIT/RUC<br/>- Domicilio<br/>- Poder legal<br/>- Términos específicos<br/>- Formas de pago"]
    C -->|Requiere aclaración| B

    B -->|Sí| D["✍️ ELABORACIÓN<br/>Usa modelo estándar<br/>Rellena variables<br/>⏱️ 1-2 horas"]

    D -->|Para Marketing:| E1["👀 REVISIÓN MARKETING<br/>Dirección de Marketing<br/>Aprobación comercial<br/>⏱️ 45 min"]
    D -->|Para Ventas:| E2["👀 REVISIÓN VENTAS<br/>Gerente de Ventas<br/>Validación de términos<br/>⏱️ 30 min"]

    E1 -->|Cambios| F1["🔄 CORRECCIONES<br/>Ejecutivo<br/>⏱️ 20 min"]
    E2 -->|Sin cambios| F2["→ Siguiente paso"]
    F1 -->|Versión rev.| E1B["👀 REVISIÓN FINAL MKT<br/>⏱️ 20 min"]
    E1B -->|Aprobado| F3["→ Envío a Legal"]

    F3 -->|Contrato| G["👀 REVISIÓN LEGAL<br/>Gabriela Loza o<br/>Gonzalo Cadena<br/>Completeness<br/>Cláusulas legales<br/>⏱️ 1-2 días"]
    F2 -->|Contrato| G

    G -->|Issues?| H["🔄 CORRECCIONES<br/>Ejecutivo/Gerente<br/>⏱️ 30-60 min"]
    H -->|Versión rev.| G

    G -->|Aprobado| I["📤 ENVÍO A CLIENTE<br/>Para revisión y firma<br/>⏱️ 1-2 días"]

    I -->|Cliente responde| J["❓ ¿CLIENTE APRUEBA?"]
    J -->|Cambios solicitados| K["🔄 RENEGOCIACIÓN<br/>Iteración legal<br/>⏱️ 1-3 días"]
    K -->|Nueva versión| I
    J -->|Aprobado| L["✅ APROBACIÓN INTERNA<br/>Dirección Finanzas<br/>Rep. Legal Tajibos<br/>⏱️ 1 día"]

    L -->|Monto significativo?| M["🔔 ESCALA<br/>Subgerencia General<br/>o Director<br/>⏱️ 1-2 días"]
    M -->|Aprobado| N["🔐 FIRMA BILATERAL<br/>Tajibos + Cliente<br/>⏱️ 1-2 días"]

    L -->|Monto pequeño| N

    N -->|Ambas partes firman| O["💳 FACTURACIÓN<br/>Finanzas<br/>⏱️ 0.5 día"]

    O -->|Completado| P["📁 ARCHIVO<br/>Marketing/Finanzas<br/>Sistema de registros"]

    P -->|✅ COMPLETADO| Q["📊 CONTRATO VIGENTE<br/>Obligaciones en lugar<br/>Facturación iniciada"]

    style A fill:#fff4e6
    style Q fill:#e6f3ff
    style B fill:#fff0e6
    style G fill:#fff0e6
    style I fill:#ffe6e6
    style M fill:#fff0e6
```

**SLA:** 7-10 días (internal) + client review delays
**Bottleneck:** Legal review (Gabriela) + client review phase are unpredictable
**Key Issue:** Multiple internal review cycles before legal review possible

---

## 3. CROSS-COMPANY PROCESS MATRIX

| Proceso | Comversa | Bolivian Foods | Los Tajibos | Transversal? | Standardization |
|---------|----------|----------------|-------------|-------------|-----------------|
| **Minuta Transferencia** | ✅ Definido (SCZ) | ❌ N/A | ❌ N/A | ❌ No | 100% |
| **Contrato Arrendamiento** | ✅ Definido | ✅ Existe (BK locations) | ✅ Existe (hotel) | ✅ Sí | 75% |
| **Contrato Compraventa** | ✅ Definido (inmuebles) | ❌ Ad-hoc | ❌ Ad-hoc | ❌ Parcial | 60% |
| **Servicios Generales** | ✅ Definido | ✅ Frecuente (Patricia U) | ✅ Frecuente (Marketing) | ✅ Sí | 50% |
| **Poderes Notariales** | ❌ No formal | ✅ Existe (General) | ❌ No formal | ❌ Débil | 40% |
| **Actas Corporativas** | ❌ No existe | ❌ No existe | ❌ No existe | ❌ No | 0% |
| **Cartas Legales** | ❌ No existe | ✅ Ad-hoc | ❌ No existe | ❌ No | 20% |
| **Aprovación/Autorización** | ⚠️ Confusa | ⚠️ Confusa | ✅ Escala clara | ⚠️ Inconsistente | 45% |
| **Documentación Requerida** | ✅ Definida | ⚠️ Parcial | ✅ Definida | ⚠️ Inconsistente | 60% |
| **SLAs Establecidos** | ⚠️ Implícitos | ❌ No | ⚠️ Implícitos | ❌ No | 30% |
| **Gestión de Archivos** | ⚠️ Carpetas compartidas | ⚠️ Ad-hoc | ⚠️ Carpetas compartidas | ❌ No integrado | 50% |
| **Integración Legal** | ✅ Centralizazo (Gabriela) | ✅ Centralizado (Gabriela) | ✅ Centralizado (Gabriela) | ✅ Sí | 100% |

**Key Insights:**

1. **Gabriela Loza is the universal approval point** for all three companies - single point of failure
2. **Contrato Arrendamiento** is most standardized across companies
3. **Poderes Notariales y Actas** - critical gaps with no formal processes
4. **SLAs entirely implicit** - creates expectation misalignment
5. **Documentation requirements** not standardized across companies despite 60% overlap
6. **File management** is fragmented across shared folders with no unified system

---

## 4. REQUIRED INFORMATION CHECKLISTS

### 4.1 MINUTA TRANSFERENCIA (Property Transfer Deed)

**Document Type:** Notarial deed for property transfer between parties
**Primary User:** Dra. Silvia Vaca (external lawyer)
**SLA:** 5-7 días
**Automation Potential:** ⭐⭐⭐⭐⭐ (95/100)

#### Required Information Checklist:

**PARTIES - SELLER:**
- [ ] Nombre completo vendedor (o razón social empresa)
- [ ] Cédula de Identidad (CI) o NIT
- [ ] Domicilio completo (calle, número, zona, ciudad)
- [ ] Número de Poder notarial (si actúa por apoderado)
- [ ] Nombres y CI de apoderados (si aplica)
- [ ] Firma autorizada (si es empresa)

**PARTIES - BUYER:**
- [ ] Nombre completo comprador (o razón social empresa)
- [ ] Cédula de Identidad (CI) o NIT
- [ ] Domicilio completo (calle, número, zona, ciudad)
- [ ] Estado civil (if relevant to property rights)

**PROPERTY DESCRIPTION:**
- [ ] Descripción completa del inmueble
- [ ] Número de catastro/lote
- [ ] Ubicación exacta (calle, avenida, número)
- [ ] Tipo de propiedad (lote, departamento, oficina, etc.)
- [ ] Área total en m²
- [ ] Número de estacionamiento/oficina/local (if applicable)
- [ ] Gravámenes actuales (hipotecas, prendas, etc.) - MUST BE CLEAR

**FOLIO REAL & DOCUMENTACIÓN:**
- [ ] Folio Real del inmueble (documento oficial Derechos Reales)
- [ ] Certificado Catastral actualizado
- [ ] Plano de uso de suelo
- [ ] Constancia de alodialidad (si aplica)
- [ ] Certificado de no tener deudas (if required)

**PRICE & PAYMENT TERMS:**
- [ ] Precio total de venta (monto en Bolivianos)
- [ ] Forma de pago (contado, cheque, transferencia, financiado)
- [ ] Calendario de pagos (if installment)
- [ ] Modalidad de pago (who receives payment)
- [ ] Cuenta bancaria para depósito (if transfer)

**TIMELINE & CONDITIONS:**
- [ ] Fecha de entrega de posesión
- [ ] Fecha de transferencia de documentos
- [ ] Condiciones especiales (renovaciones, mejoras obligatorias)
- [ ] Período para inscripción en Derechos Reales
- [ ] Responsabilidad de gastos registrales y notariales

**OBLIGATIONS & RESPONSIBILITIES:**
- [ ] Quién paga impuestos y aranceles
- [ ] Quién responsable de inscripción en Derechos Reales
- [ ] Inspección de propiedad requerida (sí/no)
- [ ] Condiciones de rescisión (si las hay)
- [ ] Garantías o declaraciones del vendedor

**COMPLETION CHECKLIST BEFORE SENDING TO DRA. VACA:**
- [ ] All buyer/seller information complete and accurate
- [ ] Property description matches folio real exactly
- [ ] Price and payment terms 100% agreed between parties
- [ ] All property documents available (Folio Real, Catastral, USO)
- [ ] No pendencies or liens on property unaddressed
- [ ] Seller power of attorney valid (if applicable)
- [ ] Internal legal review completed (Gabriela)

---

### 4.2 CONTRATO ARRENDAMIENTO (Lease Agreement)

**Document Type:** Commercial or residential lease contract
**Primary User:** Dirección Comercial (Comversa) / Gerente Ventas (Tajibos)
**SLA:** 3-5 días
**Automation Potential:** ⭐⭐⭐⭐ (75/100)

#### Required Information Checklist:

**PARTIES - LANDLORD:**
- [ ] Razón social del propietario/empresa
- [ ] NIT o Cédula de Identidad
- [ ] Domicilio del propietario
- [ ] Poder del representante legal (if applicable)
- [ ] Nombre del representante legal autorizado para firmar

**PARTIES - TENANT:**
- [ ] Nombre completo o razón social inquilino
- [ ] Cédula de Identidad o NIT
- [ ] Domicilio legal del inquilino
- [ ] Contacto principal (email, teléfono)

**PROPERTY DETAILS:**
- [ ] Dirección completa del inmueble
- [ ] Descripción del espacio (tipo, m², piso, ubicación)
- [ ] Código o referencia del edificio
- [ ] Amenidades incluidas (parqueaderos, áreas comunes)
- [ ] Acceso y horarios de funcionamiento
- [ ] Restricciones de uso (comercial, oficina, residencial)

**RENTAL TERMS:**
- [ ] Monto de renta mensual (en Bolivianos)
- [ ] Día de pago del mes (ej: día 1, día 15)
- [ ] Forma de pago aceptada (transferencia, cheque, efectivo)
- [ ] Cuenta bancaria receptora (if applicable)
- [ ] Vigencia del incremento de renta (anual, según inflación)
- [ ] Porcentaje de incremento (if applicable)

**DEPOSIT & GUARANTEES:**
- [ ] Monto de depósito caución (meses de renta, porcentaje)
- [ ] Condiciones de devolución del depósito
- [ ] Período de retención (days after contract end)
- [ ] Deducibles para reparaciones (conditions)
- [ ] Garantía adicional requerida (if applicable)

**CONTRACT DURATION:**
- [ ] Fecha de inicio
- [ ] Fecha de finalización
- [ ] Duración total (meses/años)
- [ ] Renovación automática (sí/no)
- [ ] Condiciones para renegociación
- [ ] Proceso de rescisión anticipada
- [ ] Penalidad por rescisión anticipada (if applicable)

**OBLIGATIONS - TENANT:**
- [ ] Mantenimiento responsabilidad (tenant repairs allowed/prohibited)
- [ ] Pintura y redecoración (tenant cost/frequency)
- [ ] Servicios incluidos en renta (agua, luz, internet, etc.)
- [ ] Servicios a cargo del inquilino
- [ ] Período de gracia para pago (días)
- [ ] Período de aviso para no renovación (typically 30-60 days)
- [ ] Prohibiciones (subletting, change of use, etc.)
- [ ] Seguros requeridos (responsabilidad civil, incendio)
- [ ] Moneda de monto (Bolivianos/USD) - CRITICAL

**OBLIGATIONS - LANDLORD:**
- [ ] Garantía de disponibilidad de inmueble
- [ ] Responsabilidad por reparaciones estructurales
- [ ] Mantención de servicios comunes
- [ ] Seguridad y acceso
- [ ] Seguros requeridos (landlord responsibility)

**TERMINATION CONDITIONS:**
- [ ] Causales de rescisión por incumplimiento
- [ ] Aviso previo requerido (días)
- [ ] Proceso de entrega del inmueble
- [ ] Inspección final de daños
- [ ] Devolución de depósito timeline

**SPECIAL CONDITIONS (if applicable):**
- [ ] Período de gracia (free rent period)
- [ ] Renovaciones obligatorias por inquilino
- [ ] Costo de mantenimiento especial
- [ ] Restricciones temporales (blackout dates, if hotel)
- [ ] Bienes incluidos (furniture, fixtures)

**COMPLETION CHECKLIST BEFORE LEGAL REVIEW:**
- [ ] All landlord/tenant information complete
- [ ] Property description precise and matches reality
- [ ] Rental amount agreed and confirmed with tenant
- [ ] Deposit amount percentage standard or negotiated
- [ ] Duration and renewal terms clearly stated
- [ ] Special conditions documented (grace period, renovations)
- [ ] Maintenance responsibilities unambiguous
- [ ] Payment method and account details confirmed
- [ ] All modifications from template justified

---

### 4.3 CONTRATO COMERCIAL (Commercial/Service Contract)

**Document Type:** Generic commercial service or goods contract
**Primary User:** Multiple departments (Ventas, Marketing, Operaciones)
**SLA:** 5-10 días (highly variable)
**Automation Potential:** ⭐⭐ (40-60/100 - high variability)

#### Required Information Checklist:

**PARTIES - SERVICE PROVIDER/VENDOR:**
- [ ] Nombre/Razón social completa
- [ ] NIT o Cédula de Identidad
- [ ] Domicilio principal
- [ ] Teléfono y email de contacto principal
- [ ] Poder notarial del representante (if applicable)
- [ ] Nombre del representante legal autorizado para firmar
- [ ] Datos bancarios para pagos

**PARTIES - CLIENT (LOS TAJIBOS/COMVERSA/BF):**
- [ ] Nombre/Razón social
- [ ] NIT
- [ ] Domicilio
- [ ] Representante legal autorizado para firmar
- [ ] Contacto operacional para ejecución

**SCOPE OF WORK/PRODUCT:**
- [ ] Descripción detallada de servicios/productos
- [ ] Especificaciones técnicas (if applicable)
- [ ] Entregables específicos (deliverables list)
- [ ] Estándares de calidad esperados
- [ ] Exclusiones (what is NOT included)
- [ ] Documentación a entregar (reports, certificates, etc.)

**PRICING & PAYMENT:**
- [ ] Precio total del contrato (monto en Bolivianos/USD)
- [ ] Desglose de costos (if multi-component)
- [ ] Estructura de pago (por adelantado, al completar, mensual)
- [ ] Calendario de pagos (dates, milestones)
- [ ] Formas de pago aceptadas
- [ ] Cuenta bancaria receptora
- [ ] Impuestos incluidos o excluidos (IVA, otros)
- [ ] Costo de cambio/modificaciones (if applicable)
- [ ] Penalidades por incumplimiento

**TIMELINE & DURATION:**
- [ ] Fecha de inicio
- [ ] Fecha de finalización
- [ ] Duración total del contrato
- [ ] Período de ejecución por fase (if phased)
- [ ] Hitos críticos con fechas
- [ ] Proceso de aceptación/recepción de trabajo
- [ ] Período de garantía post-ejecución (warranty period)
- [ ] Renovación automática (sí/no) y términos

**INSURANCE & LIABILITY:**
- [ ] Seguros requeridos (responsabilidad civil, etc.)
- [ ] Límites mínimos de cobertura
- [ ] Certificados de seguro requeridos (before start, ongoing)
- [ ] Quién asume responsabilidad por daños
- [ ] Cláusulas de indemnización

**TERMINATION & RESCISIÓN:**
- [ ] Causales de rescisión
- [ ] Aviso previo requerido (días)
- [ ] Proceso de terminación anticipada
- [ ] Penalidades por rescisión
- [ ] Destinación de materiales/trabajo completado

**DISPUTE RESOLUTION:**
- [ ] Ley aplicable (Bolivia)
- [ ] Jurisdicción competente (city/court)
- [ ] Proceso de resolución de conflictos
- [ ] Mediación requerida antes de litigio
- [ ] Arbitraje (if applicable)

**CONFIDENTIALITY & IP (if applicable):**
- [ ] Confidencialidad de información
- [ ] Período de confidencialidad
- [ ] Propiedad de trabajo generado
- [ ] Uso de marca/logo (restrictions)
- [ ] Datos personales (GDPR-style protections, if applicable)

**COMPLETION CHECKLIST BEFORE LEGAL REVIEW:**
- [ ] Vendor/client information complete and verified
- [ ] Scope of work in clear, unambiguous language
- [ ] All deliverables listed and defined
- [ ] Price and payment schedule crystal clear
- [ ] Timeline achievable and with responsible parties identified
- [ ] Insurance requirements documented
- [ ] Approval threshold for this contract amount established
- [ ] All modifications from standard template documented
- [ ] Special conditions (if any) fully explained
- [ ] Negotiation status clear (is this final offer?)

**PAIN POINT:** **This is the document type where requesters provide LOWEST specificity (4-5/10)**
- Frequent issues: no clear objective, ambiguous scope, payment terms unclear
- Typical result: 2-4 clarification cycles before legal can review
- **Recommendation:** Use structured intake form with mandatory fields before accepting request

---

### 4.4 PODERES ESPECIALES (Special Powers of Attorney)

**Document Type:** Notarial document granting specific legal authority
**Primary User:** External parties, Government agencies
**SLA:** 12-24h (urgent) or 24-48h (routine)
**Automation Potential:** ⭐⭐⭐⭐ (85/100)

#### Required Information Checklist:

**GRANTOR (Quien otorga poder):**
- [ ] Nombre completo
- [ ] Cédula de Identidad
- [ ] Domicilio completo
- [ ] Estado civil (si aplica)

**GRANTEE/REPRESENTATIVE (Apoderado):**
- [ ] Nombre completo del apoderado
- [ ] Cédula de Identidad
- [ ] Domicilio
- [ ] Profesión/Ocupación

**FACULTIES (Poderes específicos):**
- [ ] Listar EXACTAMENTE qué poderes se otorgan
- [ ] **Examples for standard powers:**
  - EPSAS (Utility company): Can sign documents with water/electric authority
  - SIN (Tax authority): Can represent before tax authorities, sign tax documents
  - Derechos Reales: Can represent in property registrations
  - Bancario: Can transact with banks, authorize payments
  - Laboral: Can represent in labor disputes
  - Comercial: Can negotiate and sign commercial contracts
- [ ] Duración de cada facultad
- [ ] Limitaciones específicas

**SPECIAL CONDITIONS:**
- [ ] Sustitución de apoderados (Can agent designate substitute?)
- [ ] Revocación conditions (Can grantor cancel? When?)
- [ ] Responsabilidad del apoderado
- [ ] Uso de poder (specific transactions only, or general authority?)

**COMPLETION CHECKLIST:**
- [ ] All grantor information correct
- [ ] Apoderado information complete
- [ ] Faculties listed in standard form (EPSAS, SIN, etc.) OR precisely defined
- [ ] Duration of validity clear
- [ ] Substitution/revocation terms documented

**STANDARDIZATION:** This is 90% standardized - Template automation is HIGH potential

---

### 4.5 ACTA DIRECTORIO (Board of Directors Meeting Minutes)

**Document Type:** Corporate governance - official meeting record
**Primary User:** Internal corporate management / external authorities (SIN, SEPREC)
**SLA:** 3-5 días
**Automation Potential:** ⭐⭐⭐ (70/100 - high structure, variable content)

#### Required Information Checklist:

**MEETING INFORMATION:**
- [ ] Nombre de la empresa
- [ ] NIT y domicilio
- [ ] Fecha de la reunión
- [ ] Hora de inicio y conclusión
- [ ] Lugar donde se efectuó

**PARTICIPANTS:**
- [ ] Directores presentes (nombres completos, CI)
- [ ] Directores ausentes (justificación)
- [ ] Secretario de acta
- [ ] Asesor legal (if present)
- [ ] Gerentes invitados (if applicable)

**AGENDA ITEMS COVERED:**
- [ ] Punto 1: (lista de temas discutidos)
- [ ] Punto 2: (with resolutions/decisions)
- [ ] Punto 3: (clear action items)
- [ ] ...

**RESOLUTIONS ADOPTED:**
For EACH resolution:
- [ ] Número de resolución
- [ ] Tema específico
- [ ] Votación (unanimous/majority/specific votes)
- [ ] Texto de la resolución
- [ ] Acciones requeridas (who, when)
- [ ] Responsable de implementación

**KEY RESOLUTIONS TYPES:**
- [ ] Designación/remoción de cargos
- [ ] Aprobación de estados financieros
- [ ] Autorización de préstamos/garantías
- [ ] Transacciones de activos
- [ ] Cambios estatutarios
- [ ] Distribución de ganancias/dividendos
- [ ] Otra (especificar)

**DOCUMENTATION:**
- [ ] Documentos presentados (lista)
- [ ] Informes de gerencia (summary provided)
- [ ] Estados financieros (dates)
- [ ] Propuestas de accionistas (if applicable)

**SIGNATURE BLOCK:**
- [ ] Firma del Presidente
- [ ] Firma del Secretario
- [ ] Firma de directores (if required by bylaws)
- [ ] Sello de la empresa
- [ ] Fecha de firma

**COMPLETION CHECKLIST:**
- [ ] All participants clearly identified
- [ ] Agenda items documented completely
- [ ] Each resolution clearly stated with voting results
- [ ] Action items assigned with responsible parties and dates
- [ ] All supporting documentation attached or referenced
- [ ] Minutes internally reviewed for accuracy
- [ ] No contentious items missing (completeness check)

**PAIN POINT:** No formal template exists for actas - CRITICAL GAP
- Frequency: 15-20/año (medium volume)
- Automation potential exists but requires template creation first

---

## 5. STAKEHOLDER TOUCHPOINTS

### 5.1 Touchpoint Matrix: Who Interacts at Each Stage

#### MINUTA TRANSFERENCIA (Property Transfer)

| Stage | Stakeholder | Role | Channel | Frequency | SLA |
|-------|-----------|------|---------|-----------|-----|
| **REQUEST** | Camila Roca (Comversa) | Identifies properties to transfer | Email | 2-3x/week | Immediate |
| **REQUEST** | Comercial SCZ | Provides property details | Email + Phone | 2-3x/week | Same day |
| **VALIDATION** | Gabriela Loza (Legal) | Confirms documentation availability | Email | 1x per request | 30 min |
| **DOCUMENTATION** | Fernando Saravia (File mgmt) | Locates property docs from archive | Email/Phone | 1x per request | 30-60 min |
| **DOCUMENTATION** | Derechos Reales (External) | Official property registration office | Phone/In-person | 1x per request | 1-2 days |
| **ELABORATION** | Dra. Silvia Vaca (External lawyer) | Drafts minuta of transfer | Email + attachments | 1x per request | 1-2 days |
| **REVIEW LEGAL** | Gabriela Loza (Legal) | Reviews legal completeness | Email | 1x per request | 30 min |
| **REVIEW FINANCE** | Juan José Castellón (Finance) | Reviews price and payment terms | Email | 1x per request | 15 min |
| **REVISION** | Dra. Silvia Vaca (External) | Applies corrections to minuta | Email + Phone | 0-2x per request | 20 min each |
| **SIGNATURE** | Dra. Silvia Vaca (External) | Coordinates signature with parties | Email + In-person (notary) | 1x per request | 2-3 days |
| **ARCHIVE** | Luciana Calderón (Legal Admin) | Files document in system | Email + File upload | 1x per request | 30 min |

**Communication Patterns:**
- Primary channel: Email (95%)
- Secondary: WhatsApp for urgent clarifications
- Meetings: Only when special conditions arise

**Critical Dependency:** Dra. Silvia Vaca availability - external, cannot control

---

#### CONTRATO ARRENDAMIENTO (Lease Agreement)

| Stage | Stakeholder | Role | Channel | Frequency | SLA |
|-------|-----------|------|---------|-----------|-----|
| **REQUEST** | Dirección Comercial | Initiates lease request | Email | 1-2x/week | 24 hours |
| **VALIDATION** | Dirección Comercial | Confirms terms pre-negotiated with tenant | Email/Phone | 1x per request | 1-2 days |
| **ELABORATION** | Dirección Comercial | Uses template, modifies terms | Email + Shared Drive | 1x per request | 1-2 hours |
| **REVIEW LEGAL** | Gabriela Loza (Legal) | Validates completeness and terms | Email | 1x per request | 30 min |
| **ESCALATION** | Gerencia General | Reviews if significant changes | Email/Meeting | 0-1x per request | 1 day |
| **REVISION** | Dirección Comercial | Applies corrections from legal | Email | 0-2x per request | 20 min each |
| **EXECUTION** | Dirección Comercial | Sends to tenant for signature | Email | 1x per request | 2-3 days |
| **SIGNATURE** | Tenant/Customer | Reviews and signs contract | Email/In-person | 1x per request | 1-3 days |
| **ARCHIVE** | Luciana Calderón | Files in system | Email + File upload | 1x per request | 20 min |

**Communication Patterns:**
- Primary: Email (90%)
- Phone calls for clarifications on complex terms
- Occasional in-person meetings with tenant

**Pain Point:** Lack of clarity on when Gerencia General must approve → Creates delays

---

#### CONTRATO COMERCIAL (Los Tajibos)

| Stage | Stakeholder | Role | Channel | Frequency | SLA |
|-------|-----------|------|---------|-----------|-----|
| **REQUEST** | Gerente Ventas/Ejecutivo Marketing | Initiates contract request | Email | 3-5x/week | 24 hours |
| **VALIDATION** | Gerente/Ejecutivo | Gathers required information | Email/Phone/Meeting | 1x per request | 1-2 hours |
| **ELABORATION** | Gerente/Ejecutivo | Drafts from model template | Shared Drive | 1x per request | 1-2 hours |
| **INTERNAL REVIEW** | Dirección Ventas/Marketing | Reviews commercial terms | Email | 1x per request | 30-45 min |
| **REVISION** | Gerente/Ejecutivo | Applies corrections | Email | 0-2x per request | 20 min each |
| **LEGAL REVIEW** | Gabriela Loza o Gonzalo Cadena | Reviews legal completeness | Email | 1x per request | 1-2 days |
| **LEGAL REVISION** | Gerente/Ejecutivo | Applies legal corrections | Email | 0-2x per request | 30-60 min each |
| **CLIENT REVIEW** | External Client/Vendor | Reviews and provides feedback | Email | 1x per request | 1-3 days |
| **NEGOTIATION** | Gerente/Ejecutivo + Legal | Manages client negotiation | Email/Phone | 0-3x per request | Variable |
| **FINAL APPROVAL** | Dirección Finanzas | Approves before signature | Email | 1x per request | 1 day |
| **ESCALATION** | Subgerencia General or Director | Reviews if amount significant | Email/Meeting | 0-1x per request | 1-2 days |
| **SIGNATURE** | Representante Legal (Dirección Finanzas) | Signs on behalf of Tajibos | In-person/Email | 1x per request | 1 day |
| **SIGNATURE** | External Client/Vendor | Signs contract | In-person/Email | 1x per request | 1-2 days |
| **BILLING** | Dirección Finanzas | Invoices and closes | Email | 1x per request | 0.5 day |
| **ARCHIVE** | Marketing/Finanzas | Files contract | Email + File upload | 1x per request | 20 min |

**Communication Patterns:**
- Primary: Email (85%)
- Meetings for significant contract negotiations
- Phone for clarifications on commercial terms
- WhatsApp for urgent escalations

**Bottlenecks:**
- Multiple internal review cycles (2-3 iterations common)
- Client review phase unpredictable
- Legal review (Gabriela) is single point of delay

---

### 5.2 Communication Channels by Urgency

| Urgency Level | Email | WhatsApp | Phone Call | In-person Meeting | Expected Response |
|---------------|-------|----------|-----------|------------------|------------------|
| **CRÍTICA** | Primary + Copy to backup | Yes (immediate) | Yes | If needed | <1 hour |
| **ALTA** | Primary | Yes (if delayed) | Optional | Rare | 4-6 hours |
| **MEDIA** | Primary | No | Rare | Rarely | 24-48 hours |
| **BAJA** | Primary | No | No | No | 3-7 días |

**Key Issue:** 85% of communication is email, but email + multiple stakeholders = coordination failures

---

## 6. BOTTLENECKS IDENTIFIED (Based on Flow Analysis)

### 6.1 Critical Bottlenecks - By Impact & Frequency

#### BOTTLENECK #1: Gabriela Loza - Single Point of Approval (HIGHEST IMPACT)

**Severity:** CRÍTICA
**Frequency:** Affects 100% of legal requests
**Impact:** 25-35% of task time spent waiting for Gabriela's review

**Root Cause:**
- All three companies (Comversa, BF, Tajibos) funneled through Gabriela for final legal review
- No delegation pathway for routine/standardized documents
- Strategic requests from Samuel Doria Medina require 100% CRÍTICA prioritization
- Result: Gabriela's calendar becomes the bottleneck, not the document complexity

**Evidence from Flows:**
- Minuta Transferencia: Gabriela reviews despite 100% standardized content (30 min)
- Contrato Arrendamiento: Gabriela reviews every lease despite template consistency (30 min)
- Contrato Comercial (Tajibos): Gabriela reviews ALL commercial contracts, including small vendor agreements

**Impact on SLAs:**
- Minuta: 5-7 días (mostly waiting for Gabriela availability)
- Arrendamiento: 3-5 días (Gabriela review is 50% of timeline)
- Comercial Tajibos: 7-10 días (Gabriela creates 2-3 day delay alone)

**Financial Impact:**
- Gabriela at 100% capacity (400-450 hours/year in routine approvals)
- Loses 350-400 hours/year capacity for strategic work
- Cannot take on new responsibilities or projects

**Mitigation Strategy:**
1. **Automation of routine approvals** - Template-based documents auto-approved
2. **Delegation to Luciana** - Junior lawyer takes standard minuta/arrendamiento reviews
3. **Triage system** - Gabriela only reviews complex or unusual cases
4. **Batching** - Review multiple documents in one session vs. piecemeal
5. **SLA enforcement** - Dedicated review slots by day of week

**Post-Automation Vision:**
- Gabriela: 30-45% of capacity freed for strategic analysis
- Luciana: Promoted to reviewer of standardized documents
- Result: 350-400 hours/year capacity gain

---

#### BOTTLENECK #2: Manual Document Search (Immuebles Archive)

**Severity:** ALTA
**Frequency:** 50-60 searches/year (high volume)
**Impact:** 25-60 hours/year wasted; 1-3 day delays per property transfer

**Root Cause:**
- Property documents stored in physical/digital archive with manual index system
- Search process: Navigate shared folder, find matrícula number in matrix, locate corresponding documents (Folio Real, Catastral, USO)
- Frequently "documento no encontrado" - documents lost or misfiled
- Current: 30-60 minutes per search

**Evidence from Flows:**
- Minuta Transferencia: Step 2.3 "Búsqueda Documentos" = 30-60 min per request
- Affects every single minuta (30-40/year)
- **Total wasted time: 900-2,400 hours/year potential** (based on current 30-60 min/search)

**Why This Matters:**
- Blocks Dra. Silvia Vaca from elaborating minuta (external lawyer waiting for docs)
- Causes 1-2 day delays in minuta timeline
- Creates risk of document loss or non-compliance

**Mitigation Strategy:**
1. **Digitization** - Scan all property documents
2. **Indexing** - Create searchable database (matrícula number, property address, year)
3. **Automation** - Auto-retrieval of docs based on property selection
4. **Self-service** - Commercial team can pull docs directly (reduced legal involvement)
5. **Version control** - Track document updates (alodialidad changes, etc.)

**Potential Savings:**
- From 30-60 min search → 5-10 min database lookup
- Time savings: 20-50 hours/year
- Plus: Reliability improvement, risk reduction

**Implementation Priority:** HIGH (Quick ROI, low technical complexity)

---

#### BOTTLENECK #3: Low Specificity in Contract Requests (Highest Clarification Cycles)

**Severity:** ALTA
**Frequency:** 15-20 contract reviews/year with 3-5 clarification cycles each
**Impact:** 40-80 hours/year of rework; 50-60% task efficiency

**Root Causes:**
- Requesters submit contracts with NO clear objective
- No structured form for contract review requests
- Examples from corpus:
  - "Revisión contrato PriceLab" (no review objective)
  - "por favor revisar este contrato" (no guiding questions)
  - "Tema SUBWAY" (only subject line, no context)

**Information Typically Missing:**
- [ ] What is the review objective? (Risk ID, compliance check, comparison with template?)
- [ ] Which clauses are critical to focus on?
- [ ] What is the negotiation context?
- [ ] What are the risk priorities?
- [ ] What is the counterparty's position?

**Evidence from Flows:**
- Contrato Comercial review: Gabriela spends 15 min just trying to understand what's being asked
- Results in EMAIL #1 asking for clarification
- Requestor responds (2-4 hour delay) with partial information
- Gabriela re-analyzes (1-2 hour impact)
- Typical cycle: 2-4 iterations before Gabriela can give real analysis

**Process Impact:**
- Task time: 4-10 hours vs. potential 2-3 hours if objective clear
- Gabriela frustration: "Requester didn't prepare"
- Requestor frustration: "Lawyer doesn't understand context"
- Relationship friction despite good legal work

**Mitigation Strategy:**
1. **Structured intake form** - Mandatory selection of review objective
2. **Context form** - Required fields: negotiation status, known issues, counterparty position
3. **Critical areas checklist** - Dropdowns for relevant clauses (confidentiality, indemnification, etc.)
4. **Training** - Patricia Urdininea + occasional users on specificity expectations
5. **Template library** - Standard contract review objectives (risk ID, template comparison, etc.)

**Potential Impact:**
- Clarity cycles reduced from 2-4 to 0-1
- Task time reduced from 4-10h to 2-3h
- Efficiency improved from 50-60% to 85-90%

**Implementation Priority:** CRITICAL (Highest ratio of effort reduction to implementation cost)

---

#### BOTTLENECK #4: Multi-Channel Request Intake (WhatsApp, Email, Phone, In-person)

**Severity:** MEDIA
**Frequency:** ~15-20% of requests arrive via non-email channels
**Impact:** Requests lost, SLAs not tracked, no audit trail

**Root Cause:**
- No formal request portal or centralized intake
- Users send requests via whatever channel is convenient
- Gabriela receives requests on WhatsApp, email, calls, during hallway conversations
- Result: "Invisible" work - no tracking of what's in queue

**Evidence from Transcript (Nicolás Monje):**
> "Te llegan muchos requerimientos por muchos medios, por WhatsApp, por correo, por llamada, si te llega por llamada o salen contratos y tú nunca pasaron por ti. Entonces no hay una forma de mantener un control o una gestión de qué sale, cómo sale, qué entra, quién pide, cómo pide, a quién se aprueba, cómo se gestiona."

**Impact:**
- **SLA tracking impossible** - No timestamp, no queue management
- **Requests buried** - Important items lost among urgent noise
- **Context switching** - Interruptions throughout day
- **Burnout driver** - "Always urgent" culture due to lack of visibility
- **Resource justification** - Cannot demonstrate workload to management

**Mitigation Strategy:**
1. **Centralized intake portal** - Google Form or similar, required fields
2. **Email integration** - Portal auto-creates ticket from email submission
3. **Escalation rules** - WhatsApp/phone gets logged and tracked
4. **Queue visibility** - Dashboard showing all pending requests
5. **SLA tracking** - System enforces and measures response times

**Potential Impact:**
- Requests no longer lost
- SLAs become visible and measurable
- Team capacity becomes clear to management
- Context switching reduced with batch processing

**Implementation Priority:** HIGH (Foundation for all other improvements)

---

#### BOTTLENECK #5: Approval Threshold Ambiguity (Comversa & Tajibos)

**Severity:** MEDIA
**Frequency:** 5-10 cases/month where approval hierarchy is unclear
**Impact:** 1-3 day delays while determining who should approve

**Root Cause:**
- No clear definition of when specific approval levels required
- Example (Comversa Services): "Gerencia General aprobación if modifications" - unclear what counts as "significant"
- Example (Tajibos Marketing): "Subgerencia General or Dirección Finanzas?" - ambiguous escalation
- Results in email chains asking "Does this need XYZ approval?"

**Evidence from Rules Documents:**
- Comversa Arrendamiento: "...Si existe cambios emergentes de la negociación... deben ser aprobados por Gerencia General" - but no threshold
- Tajibos Marketing: "Dependiendo el monto del contrato" - but exact thresholds not stated in flow doc
- Bolivian Foods: No formal rules documented at all

**Impact:**
- Delays while stakeholders determine proper approval level
- Risk of bypassing required approval (non-compliance)
- Inconsistent decisions across companies
- Friction between departments ("Why did THIS need approval but that didn't?")

**Mitigation Strategy:**
1. **Define explicit thresholds** - Clear $ amounts or % of budget
2. **Decision tree** - Simple flowchart for each contract type
3. **Approval matrix** - Table showing contract type × amount → approval level
4. **SOP documentation** - Publish updated rules with examples
5. **Training** - All requesters/approvers understand thresholds

**Potential Impact:**
- Ambiguity eliminated
- Approval delays reduced from 1-3 days to <1 day
- Consistency across companies
- Risk of non-compliance eliminated

**Implementation Priority:** MEDIUM (Quick to implement, medium impact)

---

#### BOTTLENECK #6: Client Review Phase Unpredictability (Los Tajibos)

**Severity:** MEDIA
**Frequency:** Affects every Tajibos commercial contract (30-40/year)
**Impact:** 1-3 day delays or 5-10 day delays if client negotiates

**Root Cause:**
- Once contract sent to external client/vendor for review, response time unpredictable
- Client may approve immediately OR request modifications
- Modifications trigger new review cycle
- No SLA enforced with external parties

**Evidence from Flows:**
- Tajibos Commercial: "Envio al cliente para revision, si no tiene modificaciones se envia para firma (1 dia o 2)"
- "o 2" means 2 days, but could be 5-10 if client negotiating
- No mechanism to accelerate external review

**Impact:**
- Internal team completes work in 5 days, but project takes 10-15 days due to external delays
- Cannot control timeline from Tajibos perspective
- Frustration: "Our legal is slow" even though internal process is fast

**Mitigation Strategy:**
1. **Contract review SLA with clients** - Template includes "Response due within 3 days"
2. **Escalation** - Tracker shows when client overdue
3. **Direct follow-up** - Sales manager sends reminder
4. **Standard language** - Contract includes review timeline obligation
5. **Pre-negotiation** - More discussion before contract is drafted to reduce revision cycles

**Potential Impact:**
- External delays reduced from 3-7 days to 1-2 days
- Overall project timeline compressed 20-30%
- Only partially controllable, but worth effort

**Implementation Priority:** LOW-MEDIUM (Partial control available)

---

#### BOTTLENECK #7: Patricia Urdininea Low Specificity (Highest Clarification Cycles)

**Severity:** MEDIA-ALTA
**Frequency:** 60-80 requests/year from Patricia
**Impact:** 2.5-3.0 clarification cycles average = 30-40% time waste

**Root Cause:**
- Patricia: Senior manager at Bolivian Foods, 5/10 average specificity
- Requests often vague: "Preparar carta para X" (no content, tone, objective)
- Root cause: Patricia doesn't work with legal regularly enough to understand what info needed
- Training opportunity exists

**Evidence from Corpus:**
- "Preparar carta para X" (no legal objective)
- "Revisar contrato" (no specific focus areas)
- "Tema SUBWAY" (only subject, no context - this became multi-week analysis)
- Avg 2.5-3.0 clarification cycles per request

**Impact:**
- Highest volume requester (60-80/year) + lowest specificity = maximum waste
- 60-80 requests × 2.5 cycles × 1 hour per cycle = 150-200 hours/year
- Gabriela's frustration: "Same patterns every time"

**Mitigation Strategy:**
1. **One-on-one training** - Patricia education on what legal needs
2. **Template + checklist** - "When requesting a contract review, provide:"
3. **Pre-submission form** - Structured request intake for Patricia's team
4. **Batch review** - Weekly meeting with Patricia to discuss patterns
5. **Mentorship** - Assign Gabriela to coach Patricia for 1 month

**Potential Impact:**
- Specificity improved from 5/10 to 8/10
- Clarification cycles reduced from 2.5 to 1.0
- Time savings: 60-100 hours/year
- Relationship improvement

**Implementation Priority:** HIGH (ROI = 60-100 hours/year from one person)

---

#### BOTTLENECK #8: Lack of Process Visibility / SLA Tracking

**Severity:** MEDIA
**Frequency:** Affects ALL requests (400-500/year)
**Impact:** Cannot measure performance, cannot optimize, creates "everything urgent" culture

**Root Cause:**
- No centralized tracking system
- Requests arrive via multiple channels (email, WhatsApp, phone)
- No timestamp, no queue status visible
- Cannot answer: "Where is my request?" or "How many in queue?"
- Result: "Always urgent" culture develops because no one knows priority

**Evidence from Transcript:**
> "Porque tan rápido, ahí no tomas ni 3 minutos, es todo un día acá." (Everything takes a day here)
> Translation: It feels like everything is urgent because there's no visibility into what's actually critical

**Impact:**
- SLA non-compliance cannot be measured
- Cannot justify additional staffing based on data
- Cannot identify which document types need automation
- "Urgency inflation" - users mark everything urgent because no process visibility
- Team burnout from perpetual urgency

**Mitigation Strategy:**
1. **Request tracking system** - Timestamp, queue position, status visible
2. **SLA enforcement** - System alerts when SLA approaching
3. **Metrics dashboard** - Response time by document type, by requester, by company
4. **Capacity planning** - Data-driven decisions on prioritization
5. **Monthly reporting** - Share metrics with stakeholders

**Potential Impact:**
- Visibility into actual delays (vs. perceived)
- Data-driven prioritization
- User expectation management (clear SLAs)
- Team morale improvement (visibility of accomplishment)

**Implementation Priority:** HIGH (Foundation for all optimization)

---

### 6.2 Bottleneck Summary Table

| Bottleneck | Severity | Volume Impact | Time Impact | Financial Impact | Automation Potential | Fix Priority |
|-----------|----------|---------------|------------|------------------|-------------------|--------------|
| Gabriela Loza overload | CRÍTICA | 400-500 req/yr | 350-400 hrs/yr | $17,500-$20,000 | ⭐⭐⭐⭐⭐ | 1 |
| Manual document search | ALTA | 50-60 req/yr | 25-60 hrs/yr | $1,250-$3,000 | ⭐⭐⭐⭐⭐ | 2 |
| Low specificity reviews | ALTA | 15-20 req/yr | 40-80 hrs/yr | $2,000-$4,000 | ⭐⭐⭐⭐ | 3 |
| Multi-channel intake | MEDIA | ~100 req/yr | 30-50 hrs/yr | $1,500-$2,500 | ⭐⭐⭐⭐⭐ | 4 |
| Patricia Urdininea (specificity) | MEDIA-ALTA | 60-80 req/yr | 60-100 hrs/yr | $3,000-$5,000 | ⭐⭐⭐ | 5 |
| Approval threshold ambiguity | MEDIA | 30-50 req/yr | 10-20 hrs/yr | $500-$1,000 | ⭐⭐⭐⭐ | 6 |
| External client delays | MEDIA | 30-40 req/yr | 20-40 hrs/yr | $1,000-$2,000 | ⭐⭐ | 7 |
| No visibility/SLA tracking | MEDIA | 400-500 req/yr | N/A but systemic | $5,000+ (perception) | ⭐⭐⭐⭐⭐ | 8 |

---

## 7. QUICK WINS - IMMEDIATE ACTIONS (0-30 days)

Based on bottleneck analysis, these can be implemented quickly with high impact:

### Quick Win #1: Create Structured Contract Review Form
- **Effort:** 2 hours
- **Impact:** Reduce Patricia Urdininea clarifications from 2.5 to 1.5 cycles = 30 hours/yr saved
- **Action:** Google Form with mandatory fields (review objective, critical clauses, context)
- **Timeline:** 1 week

### Quick Win #2: Document Approval Thresholds
- **Effort:** 4 hours
- **Impact:** Eliminate 1-3 day delays in approval determinations
- **Action:** Create approval matrix table for each company/contract type
- **Timeline:** 1-2 weeks

### Quick Win #3: Implement Request Tracking Portal
- **Effort:** 8 hours (setup)
- **Impact:** Visible SLAs, eliminates "invisible work" problem
- **Action:** Google Form + simple spreadsheet tracker with status column
- **Timeline:** 2 weeks

### Quick Win #4: Create Minuta Checklist
- **Effort:** 3 hours
- **Impact:** Reduce minuta elaboration errors, improve speed
- **Action:** Pre-submission checklist (buyer info, property docs, payment terms)
- **Timeline:** 1 week

---

## 8. CONCLUSIONS & RECOMMENDATIONS

### Executive Summary

**Current State:**
- 400-500 legal requests/year across 3 companies
- 70-80% automation potential identified
- Gabriela Loza is single point of failure (100% capacity on routine reviews)
- Multiple bottlenecks cause 2-5 clarification cycles per request
- No SLA framework or process visibility
- Multiple approval threshold ambiguities causing delays

**Key Findings:**
1. **Minuta Transferencia** is the easiest automation target (95/100 readiness)
2. **Manual document search** wastes 25-60 hours/year with simple fix
3. **Contract review specificity** is highest leverage (Patricia Urdininea + others)
4. **Gabriela's approval cycle** is the single biggest bottleneck (350-400 hrs/yr)
5. **Approval matrices** are inconsistent across companies and unclear

**Recommended Implementation Priority:**
1. **Week 1-2:** Approval threshold documentation + Contract review form
2. **Week 3-4:** Request tracking portal + Minuta checklist
3. **Month 2:** Document digitization project (30-60 min search → 5 min)
4. **Month 3:** Minuta template automation (Word mail-merge)
5. **Month 4-5:** Full portal + workflow automation

**Expected Benefits (Year 1):**
- **Time savings:** 260-390 hours/year (13-20% of team capacity)
- **Financial savings:** $13,000-$19,500 (at $50/hour rate)
- **Capability:** Gabriela freed for 350+ hours strategic work
- **Morale:** Reduced "everything is urgent" burnout
- **Compliance:** SLA tracking and audit trail established

---

**Document Generated:** February 4, 2026
**Workflow Landscape Version:** 1.0
**Classification:** Internal - Legal Operations Strategy
**Confidentiality:** Grupo Doria Medina - Exclusive Use

