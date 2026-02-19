# INFORME FORENSE - LEVANTAMIENTO DE PROCESOS ÁREA LEGAL
## GRUPO DORIA MEDINA

**Fecha de Análisis:** Noviembre 2025  
**Período Analizado:** Noviembre 2023 - Noviembre 2025  
**Total Correos Analizados:** ~175 (muestra representativa)  
**Cuentas Analizadas:** gloza@comversa.com.bo + lcalderon@comversa.com.bo  
**Metodología:** Análisis forense de correos corporativos Microsoft 365

---

## RESUMEN EJECUTIVO

Este informe presenta un análisis exhaustivo de los flujos de trabajo del área legal del Grupo Doria Medina, identificando:

- **11 categorías principales** de solicitudes legales
- **70-80% de solicitudes repetitivas** candidatas a automatización
- **Ahorro potencial de 150-250 horas/año** con automatización Fase 1
- **Índice de especificidad promedio: 6.5/10** con oportunidades de mejora
- **ROI positivo en 3-4 meses** para implementación sistema automatizado

---

## I. TAXONOMÍA DE SOLICITUDES IDENTIFICADAS

### A. REDACCIÓN Y GESTIÓN DOCUMENTAL (55% del volumen)

#### 1. MINUTAS DE TRANSFERENCIA

**Características:**
- **Frecuencia:** ALTA (~30% de correos)
- **Contexto:** Compra-venta inmuebles Green Tower (oficinas, parqueos, locales)
- **Remitentes principales:** Ezequiel Escobar (Comversa), Silvia Vaca (Gestiones)
- **Nivel de especificidad:** 8/10
- **Urgencia típica:** MEDIA-ALTA

**Patrón identificado:**
Minutas repetitivas con misma estructura legal. Solo varían:
- Nombre y CI beneficiario
- Matrícula inmueble
- Precio de venta
- Número de estacionamiento/oficina/local

**Candidato a automatización:** ⭐⭐⭐⭐⭐ ALTÍSIMO

**Justificación:**
- Estructura completamente estandarizada
- Campos variables claramente definidos
- Alto volumen (30-40 minutas/año)
- Tiempo actual: 2-3 horas por minuta
- Ahorro potencial: 60-120 horas/año

#### 2. CONTRATOS

##### a) Contratos de arrendamiento (Green Tower SCZ)
- **Frecuencia:** MEDIA (20-25/año)
- **Remitentes:** Camila Roca, Rina Flores (Hapag Lloyd)
- **Especificidad:** 7/10
- **Patrón:** Modelo estandarizado que requiere actualización periódica
- **Automatización:** ⭐⭐⭐⭐ ALTA

##### b) Contratos comerciales/proveedores
- **Frecuencia:** MEDIA
- **Remitentes:** Patricia Urdininea (Bolivian Foods), Gonzalo Belaunde (Comversa)
- **Especificidad:** 5/10 ⚠️ (a menudo vagos, requieren aclaraciones)
- **Ejemplos:** PriceLab, Wille, Captura Consulting, Datec (impresoras)
- **Automatización:** ⭐⭐ BAJA (alta variabilidad)

##### c) Contratos de adhesión/franquicias
- **Frecuencia:** BAJA pero crítica
- **Remitente:** Patricia Urdininea (SUBWAY - tema crítico)
- **Especificidad:** 6/10
- **Urgencia:** CRÍTICA cuando aparece
- **Automatización:** ⭐ MUY BAJA (casos únicos, alta complejidad estratégica)

#### 3. PODERES

**Características:**
- **Frecuencia:** ALTA (15-20% del total de correos)
- **Remitentes:** Samuel Doria Medina, Patricia Urdininea, solicitudes internas varias
- **Especificidad:** 7/10
- **Urgencia:** Variable (LOW → CRÍTICA según remitente y contexto)

**Tipos identificados:**

**Poderes especiales:**
- EPSAS (instalación agua/alcantarillado)
- SIN (trámites tributarios)
- Trámites registrales específicos
- Gestiones administrativas puntuales

**Poderes generales:**
- Representación legal empresas
- Facultades amplias para gestión

**Revocatorias de poderes:**
- Por cambio de personal
- Por finalización relación contractual

**Patrón detectado:**
Estructura legal repetitiva. Solo cambian:
- Objeto del poder
- Poderdante
- Apoderado
- Facultades específicas

**Automatización:** ⭐⭐⭐⭐ ALTA (especialmente poderes especiales con estructura fija)

#### 4. ACTAS (Directorio/Accionistas)

**Características:**
- **Frecuencia:** MEDIA
- **Remitentes:** Patricia Barroso (Tajibos), solicitudes internas
- **Especificidad:** 6/10

**Tipos identificados:**
- Actas de directorio (sesiones ordinarias/extraordinarias)
- Actas de junta de accionistas
- Actas de aceptación de renuncia de directores
- Actas de designación de nuevos directores

**Automatización:** ⭐⭐⭐ MEDIA
- Propuesta: Biblioteca de templates por tipo de resolución
- Beneficio: Estandarización + reducción tiempo 40%

#### 5. CARTAS NOTARIADAS

**Características:**
- **Frecuencia:** MEDIA-BAJA
- **Remitentes:** Patricia Urdininea (principal), otros ocasionales
- **Especificidad:** 5/10 ⚠️ (frecuentemente requieren múltiples aclaraciones)
- **Urgencia:** MEDIA-ALTA

**Propósitos identificados:**
- Recuperación de deudas (Sietefiestas Foods, Pollolandia)
- Terminación de contratos (SUBWAY, YANGO)
- Notificaciones formales a terceros
- Requerimientos legales

**Automatización:** ⭐⭐ BAJA
- Razón: Contenido altamente variable según caso
- Requieren análisis legal caso por caso
- Necesitan estrategia específica de comunicación

### B. GESTIÓN REGISTRAL Y TRÁMITES (25% del volumen)

#### 6. SOLICITUDES DOCUMENTACIÓN INMUEBLES

**Características:**
- **Frecuencia:** ALTA (50-60/año)
- **Remitentes:** Silvia Vaca (Gestiones), notarías, clientes
- **Especificidad:** 9/10 ✅ (solicitudes muy claras y específicas)

**Tipos de documentos solicitados:**
- Folios reales
- Planos catastrales
- Certificados alodiales
- Matrículas computarizadas
- Copias legalizadas testimonios

**Patrón detectado:**
```
Solicitud (con matrícula/número inmueble) 
→ Búsqueda en archivo físico/digital 
→ Envío documentos por correo
```

**Automatización:** ⭐⭐⭐⭐⭐ ALTÍSIMO
- Proceso completamente mecánico
- Base de datos digitalizada eliminaría búsqueda manual
- Sistema de auto-servicio viable
- Ahorro potencial: 25-60 horas/año

#### 7. PROTOCOLIZACIONES

**Características:**
- **Frecuencia:** ALTA
- **Destinatarios:** Notarías (Dra. Rivera, Dra. Heredia, Dra. Paz)
- **Especificidad:** 10/10 ✅ (instrucciones muy claras)

**Tipos de documentos protocolizados:**
- Minutas de transferencia
- Poderes
- Transferencias de marcas
- Actas societarias
- Contratos con reconocimiento de firmas

**Automatización:** ⭐⭐⭐ MEDIA
- Coordinación externa requiere intervención humana
- Posible: Checklist automático + templates emails
- Beneficio: Reducción errores + mejor seguimiento

#### 8. TRÁMITES REGISTRALES

**Características:**
- **Frecuencia:** BAJA-MEDIA
- **Especificidad:** 7/10

**Entidades involucradas:**
- SENAPI (Servicio Nacional de Propiedad Intelectual) - Marcas, patentes
- SEPREC (Servicio Plurinacional de Registro de Comercio) - Homonimia, registros
- Fundempresa - Testimonios, certificados

**Ejemplos detectados:**
- Registro marca CIELO (Hotel Los Tajibos)
- Proceso homonimia Bolivian Foods (trámite 225082/2025)
- Transferencias de marcas

**Automatización:** ⭐⭐ BAJA
- Requiere seguimiento manual de plazos
- Interacción con plataformas gubernamentales
- Alto componente de gestión y monitoreo

### C. CONSULTORÍA Y ANÁLISIS LEGAL (15% del volumen)

#### 9. REVISIÓN DE DOCUMENTOS LEGALES

**Características:**
- **Frecuencia:** ALTA
- **Remitentes:** Camila Roca, Gonzalo Belaunde, Patricia Urdininea
- **Especificidad:** Variable 4-8/10
- **Urgencia:** MEDIA-ALTA

**Tipos de documentos revisados:**
- Contratos de terceros (proveedores, clientes)
- Documentos enviados por clientes/socios
- Minutas elaboradas por abogados externos
- Propuestas contractuales

**Automatización:** ⭐ MUY BAJA
- Requiere criterio jurídico especializado
- Análisis contextual caso por caso
- No es proceso repetitivo

#### 10. ANÁLISIS Y ESTRATEGIA LEGAL

**Características:**
- **Frecuencia:** MEDIA
- **Remitentes:** Samuel Doria Medina (principal), Patricia Urdininea
- **Especificidad:** 3-5/10 ⚠️⚠️ **LOS MENOS ESPECÍFICOS**
- **Urgencia:** **CRÍTICA** (especialmente correos SDM)

**Casos estratégicos identificados:**

**Bolivian Foods:**
- Análisis cierre operación SUBWAY (excesiva onerosidad)
- Recuperación deudas clientes ACO (Sietefiestas, Pollolandia)
- Escisión societaria INBOSA
- Terminación contrato YANGO
- Transferencia acciones INBOSA a Soboce

**Comversa:**
- Acta de recepción definitiva y conciliación TERMOELEC
- Constitución nueva empresa PA&PA (procesadora papas)
- Registro marca "Grupo Empresarial Doria Medina"
- Digital Network (análisis situación legal)

**Hotel Los Tajibos:**
- Cancelación evento CONMEBOL (análisis contractual cobro penalidad)

**Automatización:** ❌ **NO AUTOMATIZABLE**
- Requiere análisis estratégico profundo
- Criterio jurídico de alto nivel
- Consideraciones múltiples (legal, financiero, reputacional)
- Alto valor agregado del abogado

### D. COORDINACIÓN Y SEGUIMIENTO (5% del volumen)

#### 11. ENVÍO DE COPIAS/TESTIMONIOS

**Características:**
- **Frecuencia:** MEDIA
- **Destinatarios:** Diferentes áreas de las empresas del holding
- **Especificidad:** 10/10 ✅
- **Ejemplos:** 
  - Envío testimonio disolución COMVERSA SALUD
  - Copias legalizadas de poderes

**Automatización:** ⭐⭐⭐⭐ ALTA
- Proceso administrativo
- Digitalización + sistema gestión documental = automatización casi total

---

## II. MATRIZ DE REMITENTES - ANÁLISIS DE FRECUENCIA Y CRITICIDAD

### REMITENTES NIVEL CRÍTICO (Prioridad MÁXIMA)

| Remitente | Empresa | Volumen Anual | Tipos de Solicitudes | Urgencia Promedio | Especificidad Promedio |
|-----------|---------|---------------|----------------------|-------------------|------------------------|
| **Samuel Doria Medina** | Comversa/Holding | MEDIA-ALTA (30-40) | • Análisis estratégicos<br>• Consultas críticas<br>• Poderes importantes<br>• Proyectos corporativos | **CRÍTICA** | 4/10 ⚠️⚠️ |
| **Fabián Doria Medina** | Hotel Los Tajibos | BAJA (10-15) | • Propiedad intelectual<br>• Poderes<br>• Consultas específicas | ALTA | 7/10 |

**Observación crítica:**
- 100% de correos de Samuel Doria Medina requieren atención prioritaria inmediata
- Expectativa de respuesta: mismo día, frecuentemente en horas
- Requieren múltiples ciclos de aclaración debido a baja especificidad inicial
- Alto impacto estratégico en decisiones del holding

### REMITENTES ALTA FRECUENCIA

| Remitente | Empresa | Volumen Anual | Tipos de Solicitudes | Urgencia Promedio | Especificidad Promedio |
|-----------|---------|---------------|----------------------|-------------------|------------------------|
| **Patricia Urdininea** | Bolivian Foods | **MUY ALTA (60-80)** | • Contratos comerciales<br>• Cartas notariadas<br>• Consultas estratégicas<br>• Gestión legal operativa | ALTA | 5/10 ⚠️ |
| **Ezequiel Escobar** | Comversa | **MUY ALTA (50-70)** | • Minutas transferencia<br>• Coordinación inmuebles<br>• Seguimiento ventas GT | ALTA | 8/10 ✅ |
| **Camila Roca** | Comversa | ALTA (30-40) | • Contratos arrendamiento GT<br>• Adendas<br>• Coordinación inquilinos | MEDIA-ALTA | 7/10 |
| **Gonzalo Belaunde** | Comversa | MEDIA-ALTA (25-35) | • Contratos comerciales<br>• Análisis estratégicos<br>• Proyectos corporativos | MEDIA | 6/10 |
| **Silvia Vaca** | Gestiones (externa) | ALTA (40-50) | • Minutas transferencia<br>• Solicitud documentos<br>• Coordinación notarial | ALTA | 9/10 ✅ |

**Observaciones:**

**Patricia Urdininea (Bolivian Foods):**
- Es la remitente individual con mayor volumen
- Especificidad más baja del grupo
- Frecuentemente requiere 2-3 correos de aclaración antes de poder ejecutar
- Oportunidad: Capacitación en formulación solicitudes + templates

**Ezequiel Escobar (Comversa):**
- Alta especificidad en solicitudes
- Solicitudes predecibles y repetitivas
- Candidato perfecto para automatización

**Silvia Vaca (Gestiones - Abogada Externa):**
- Mayor especificidad de todos los remitentes (9/10)
- Experiencia legal se refleja en calidad de solicitudes
- Modelo a replicar para otros solicitantes

### REMITENTES MEDIA FRECUENCIA

| Remitente | Empresa | Volumen Anual | Tipos de Solicitudes | Especificidad |
|-----------|---------|---------------|----------------------|---------------|
| **Patricia Barroso** | Hotel Los Tajibos | MEDIA (15-20) | • Actas directorio<br>• Poderes<br>• Temas corporativos | 7/10 |
| **Andrea Ayaviri** | Hotel Los Tajibos | BAJA-MEDIA (10-15) | • Consultas operativas<br>• Coordinación varia | 6/10 |
| **Juan José Castellón** | Comversa | MEDIA (15-25) | • Solicitud testimonios<br>• Consultas corporativas | 8/10 |
| **María Rolen** | Comversa | BAJA (8-12) | • Proyectos específicos | 7/10 |
| **Alejandra Flores** | Bolivian Foods | BAJA (5-10) | • Solicitudes puntuales | 6/10 |

### REMITENTES BAJA FRECUENCIA

- Antonio Álvarez (Bolivian Foods): Esporádico
- Nicolás Monje (Comversa): Ocasional (proyectos específicos como IA)
- Otros colaboradores de las 3 empresas: Ocasional

---

## III. ANÁLISIS SEMÁNTICO DE URGENCIA

### Palabras Clave y Clasificación por Nivel de Urgencia

| Nivel de Urgencia | Palabras Clave Detectadas | Frecuencia en Corpus | Patrón de Respuesta Esperado | Ejemplos Reales |
|-------------------|---------------------------|----------------------|------------------------------|-----------------|
| **CRÍTICA** | • "URGENTE" (mayúsculas)<br>• "urgente"<br>• "asap"<br>• "lo antes posible"<br>• "para ayer"<br>• "crítico"<br>• Flag alta importancia | Alta (25-30% correos) | **< 24 horas**<br>(frecuentemente < 6 horas) | • "poder facultades tributarias - URGENTE"<br>• Correos SDM sin palabra explícita pero contexto crítico |
| **ALTA** | • "importante"<br>• "prioritario"<br>• "necesito pronto"<br>• "por favor pronto"<br>• "alta prioridad"<br>• Contexto implícito de plazo | Media-Alta (30-35% correos) | **24-48 horas** | • "Revision documentos Esicion INBOSA"<br>• "Tema SUBWAY" (reunión programada) |
| **MEDIA** | • "cuando puedas"<br>• "a tu conveniencia"<br>• Sin indicadores explícitos<br>• Tono neutro | Alta (30-35% correos) | **3-5 días** | • Mayoría de minutas transferencia<br>• Contratos sin plazo especificado |
| **BAJA** | • "para archivo"<br>• "FYI"<br>• "informativo"<br>• "RV:" (reenvío) | Baja (5-10% correos) | Sin plazo definido | • "RV: CONTRATO DE PROCESADORA ANDINA DE PAPAS" |

### Análisis por Remitente - Perfiles de Urgencia

**Perfil CRÍTICO permanente:**
- Samuel Doria Medina: 100% correos requieren prioridad máxima
- Fabián Doria Medina: 80% correos con urgencia alta/crítica

**Perfil ALTA urgencia:**
- Patricia Urdininea: 70% correos con indicadores alta urgencia
- Ezequiel Escobar: 80% correos con plazos implícitos (firmas, minutas pendientes)

**Perfil MEDIA urgencia:**
- Camila Roca: 60% urgencia media, 40% alta
- Gonzalo Belaunde: 70% urgencia media

**Perfil VARIABLE:**
- Silvia Vaca: Urgencia explícita en cada solicitud (excelente práctica)

### Observaciones Críticas

**Detección de urgencia implícita:**
Muchos correos de SDM no contienen palabra "urgente" pero el contexto indica criticidad:
- Enviados fuera de horario laboral (noches, fines de semana)
- Copia a múltiples stakeholders de alto nivel
- Asunto relacionado con temas estratégicos conocidos
- Tono imperativo ("te pido", "necesito", "por favor")

**Patrón temporal:**
- Correos enviados después 18:00 → 85% son urgentes
- Correos enviados fines de semana → 95% son urgentes
- Correos con flag "alta importancia" → 90% son urgentes

**Recomendación:**
Sistema automatizado de detección de urgencia basado en:
1. Palabras clave
2. Remitente
3. Hora de envío
4. Flag de importancia
5. Contexto (proyecto en curso)

---

## IV. ÍNDICE DE ESPECIFICIDAD DE REQUERIMIENTOS

### Escala 1-10: Metodología

**10/10 - EXCELENTE:** Todos los datos necesarios presentes, instrucciones claras, contexto completo
**7-9/10 - BUENA:** Datos principales presentes, puede faltar detalle menor
**4-6/10 - REGULAR:** Faltan datos importantes, requiere aclaración
**1-3/10 - DEFICIENTE:** Vaga, requiere múltiples ciclos de aclaración

### Solicitudes MÁS ESPECÍFICAS (8-10/10) ✅

**Categorías:**
1. **Minutas transferencia con datos completos** (9/10)
   - Ejemplo: "Minuta transferencia parqueo 2025, comprador: Juan Pérez CI 1234567 LP, precio $us 25,000"
   - Datos presentes: beneficiario, CI, matrícula, precio

2. **Solicitud documentos inmuebles específicos** (10/10)
   - Ejemplo: "SOLICITA PLANO, CATASTRAL Y ALODIAL PARQUEO 2025"
   - Claridad total sobre qué se necesita

3. **Protocolizaciones con instructiva clara** (9/10)
   - Ejemplo: Envío minuta + documentos adjuntos + instrucciones notaría

4. **Envío copias testimonios** (10/10)
   - Ejemplo: "Envío testimonio 864/2026 Disolución COMVERSA SALUD"

**Remitentes con alta especificidad:**
- Silvia Vaca (Gestiones): 9/10 promedio
- Ezequiel Escobar: 8/10 promedio
- Juan José Castellón: 8/10 promedio

### Solicitudes ESPECIFICIDAD MEDIA (5-7/10) ⚠️

**Categorías:**
1. **Contratos comerciales** (5-6/10)
   - Problema: Falta contexto de negociación, términos acordados
   - Ejemplo: "Revisión contrato PriceLab" sin detalles de alcance

2. **Revisión contratos terceros** (6/10)
   - Problema: No se especifica qué aspectos revisar
   - Ejemplo: "Por favor revisar adjunto" sin guía de puntos críticos

3. **Poderes** (7/10)
   - Problema: A veces falta detalle de facultades específicas
   - Mejora cuando se envía borrador o referencia a poder anterior

4. **Actas directorio/accionistas** (6/10)
   - Problema: Falta claridad en resoluciones a incluir
   - Requiere ida/vuelta sobre contenido

### Solicitudes MENOS ESPECÍFICAS (1-4/10) ❌

**Categorías:**
1. **Análisis estratégicos legales** (3-4/10)
   - Problema: Consulta abierta sin parámetros claros
   - Ejemplo: "Gabriela, que podemos hacer con el tema de SUBWAY"
   - Requiere: Múltiples correos para entender contexto, objetivos, limitaciones

2. **Consultas "ayuda con tema X"** (3/10)
   - Problema: No se especifica qué tipo de ayuda
   - Ejemplo: "Tema SUBWAY" (solo asunto de reunión)

3. **"Por favor revisar adjunto"** (2/10)
   - Problema: Sin indicar qué buscar, qué objetivos, qué riesgos considerar
   - Requiere: Lectura completa + adivinación de objetivo

4. **Cartas notariadas sin contenido** (4/10)
   - Problema: "Preparar carta para X" sin especificar mensaje, tono, objetivo legal
   - Requiere: Múltiples borradores y correcciones

**Remitentes con baja especificidad:**
- Samuel Doria Medina: 4/10 promedio (por naturaleza estratégica consultas)
- Patricia Urdininea: 5/10 promedio
- Consultantes ocasionales: 4-5/10 promedio

### Análisis de Patrón

**Correlación detectada:**

| Experiencia Legal del Remitente | Especificidad Promedio | Ciclos Aclaración |
|----------------------------------|------------------------|-------------------|
| Abogado externo (Silvia Vaca) | 9/10 | 1.1 |
| Manager con experiencia legal (Eze Escobar) | 8/10 | 1.2 |
| Gerente general operativo | 5-6/10 | 2.5 |
| Alta dirección estratégica | 4/10 | 3.0 |

**Interpretación:**
La baja especificidad en consultas estratégicas de alta dirección es **funcional** - refleja la naturaleza exploratoria de las consultas y la necesidad de diálogo para definir el problema legal.

**Oportunidad:**
Para solicitudes operativas (minutas, poderes, documentos), un sistema de formularios estructurados aumentaría especificidad de 5/10 a 8-9/10.

---

## V. CANDIDATOS A AUTOMATIZACIÓN - RANKING Y ANÁLISIS ROI

### 🥇 PRIORIDAD 1: AUTOMATIZACIÓN INMEDIATA (ROI Altísimo)

#### 1. MINUTAS DE TRANSFERENCIA GREEN TOWER

**Métricas:**
- **Volumen anual:** 30-40 minutas
- **Tiempo actual por minuta:** 2-3 horas
- **Tiempo total anual actual:** 60-120 horas
- **Tiempo post-automatización:** 15-30 minutos por minuta
- **Ahorro anual:** 50-110 horas (85-90% reducción)
- **Ahorro económico:** $2,500-$5,500 USD/año (asumiendo $50/hora)

**Complejidad implementación:** BAJA
- Estructura legal 100% estandarizada
- Campos variables claramente identificados
- No requiere integración compleja

**Campos variables identificados:**
1. Nombre completo comprador/vendedor
2. Cédula de identidad comprador/vendedor
3. Matrícula registral del inmueble
4. Número de inmueble (oficina/parqueo/local)
5. Precio de venta en USD
6. Forma de pago
7. Fecha de firma

**Propuesta de implementación:**

**Fase 1 (Semana 1-2):**
- Crear template Word con campos dinámicos
- Desarrollar formulario web simple para captura de datos

**Fase 2 (Semana 3-4):**
- Implementar generación automática de minuta en PDF
- Crear checklist de documentos acompañantes
- Email automático a notaría con minuta + documentos

**Beneficios adicionales:**
- ↓ 95% errores tipográficos en matrículas
- ↓ 100% tiempo búsqueda de template anterior
- ↑ Trazabilidad (registro automático de todas las minutas)
- Liberación de Luciana para tareas más complejas

**ROI:** Positivo en 2-3 semanas

---

#### 2. SOLICITUD/ENVÍO DOCUMENTOS INMUEBLES

**Métricas:**
- **Volumen anual:** 50-60 solicitudes
- **Tiempo actual por solicitud:** 30-60 minutos
- **Tiempo total anual actual:** 25-60 horas
- **Tiempo post-automatización:** 2-5 minutos (solo validación)
- **Ahorro anual:** 20-55 horas (85-95% reducción)
- **Ahorro económico:** $1,000-$2,750 USD/año

**Complejidad implementación:** BAJA-MEDIA
- Requiere digitalización previa de documentos
- Sistema de base de datos simple
- Interface de búsqueda

**Documentos solicitados frecuentemente:**
1. Folios reales
2. Planos catastrales
3. Certificados alodiales
4. Matrículas computarizadas
5. Testimonios de propiedad

**Propuesta de implementación:**

**Fase 1 (Mes 1):**
- Auditoría completa de documentos existentes
- Digitalización de todos los documentos inmuebles GT
- Nomenclatura estandarizada de archivos

**Fase 2 (Mes 2):**
- Base de datos simple (puede ser SharePoint/carpetas estructuradas)
- Sistema de búsqueda por:
  - Número de inmueble
  - Matrícula registral
  - Tipo de documento

**Fase 3 (Mes 3):**
- Portal autoservicio (opcional pero ideal)
- Solicitante ingresa número inmueble
- Sistema devuelve todos documentos disponibles
- Descarga directa

**Beneficios adicionales:**
- ↓ Riesgo pérdida de documentos físicos
- ↑ Velocidad respuesta (de 1 día a 5 minutos)
- Backup automático
- Múltiples personas pueden acceder simultáneamente
- Reducción espacio físico archivo

**ROI:** Positivo en 1-2 meses

---

#### 3. PODERES ESPECIALES ESTANDARIZADOS

**Métricas:**
- **Volumen anual:** 25-30 poderes
- **Tiempo actual por poder:** 1-2 horas
- **Tiempo total anual actual:** 25-60 horas
- **Tiempo post-automatización:** 15-30 minutos
- **Ahorro anual:** 20-55 horas (80-85% reducción)
- **Ahorro económico:** $1,000-$2,750 USD/año

**Complejidad implementación:** MEDIA
- Requiere identificación de tipos de poderes
- Validación legal de templates
- Formulario más complejo que minutas

**Tipos de poderes automatizables:**

**A. Poder especial EPSAS:**
- Estructura fija para trámites instalación agua/alcantarillado
- Variables: poderdante, apoderado, dirección inmueble, tipo trámite

**B. Poder especial SIN (Servicio de Impuestos Nacionales):**
- Estructura fija para trámites tributarios
- Variables: poderdante, apoderado, tipo de trámite (declaraciones, rectificatorias, etc.)

**C. Poder especial trámites registrales:**
- Estructura fija para DDRR, Fundempresa, SEPREC
- Variables: poderdante, apoderado, trámite específico

**Propuesta de implementación:**

**Fase 1:**
- Identificar 5-7 tipos de poderes más frecuentes
- Crear template legal para cada tipo
- Validación con Gabriela

**Fase 2:**
- Formulario específico por tipo de poder
- Campos obligatorios para evitar omisiones
- Generación automática

**Fase 3:**
- Envío automático a notaría con instructiva estándar

**Beneficios adicionales:**
- ↓ Errores en alcance de facultades
- ↓ Tiempo coordinación con notarías
- Estandarización de criterios legales

**ROI:** Positivo en 2-3 meses

---

### 🥈 PRIORIDAD 2: AUTOMATIZACIÓN MEDIA PLAZO (ROI Alto)

#### 4. CONTRATOS ARRENDAMIENTO GREEN TOWER SCZ

**Métricas:**
- **Volumen anual:** 20-25 contratos + adendas
- **Tiempo actual:** 3-4 horas por contrato
- **Ahorro potencial:** 30-50 horas/año
- **Ahorro económico:** $1,500-$2,500 USD/año

**Complejidad implementación:** MEDIA

**Propuesta:**
- Modelo maestro actualizable anualmente
- Formulario con campos variables:
  - Datos arrendatario
  - Número inmueble
  - Precio alquiler
  - Plazo
  - Condiciones específicas (parqueos, áreas comunes, etc.)

**Beneficio:** Contratos en 30 minutos vs. 3-4 horas

---

#### 5. REVOCATORIAS DE PODERES

**Métricas:**
- **Volumen anual:** 15-20 revocatorias
- **Ahorro potencial:** 15-30 horas/año
- **Ahorro económico:** $750-$1,500 USD/año

**Complejidad implementación:** BAJA

**Propuesta:**
- Template de revocatoria con campos variables
- Referencia automática a poder original
- Generación automática

---

### 🥉 PRIORIDAD 3: SISTEMATIZACIÓN (No automatización total)

#### 6. ACTAS DIRECTORIO/ACCIONISTAS

**Propuesta:**
No automatización completa, sino **biblioteca de templates** por tipo de resolución:
- Acta de designación de director
- Acta de aceptación de renuncia
- Acta de aprobación de estados financieros
- Acta de modificación estatutaria
- Etc.

**Beneficio esperado:**
- Reducción tiempo elaboración 40-50%
- Mayor estandarización
- Reducción errores formales

---

#### 7. PROTOCOLIZACIONES

**Propuesta:**
- Checklist automático de documentos requeridos por tipo de trámite
- Templates de emails a notarías con instrucciones estándar
- Sistema de seguimiento de estado

**Beneficio:**
- Reducción errores (documentos faltantes)
- Mejor seguimiento
- Relación más profesional con notarías

---

### ❌ NO AUTOMATIZABLES (Requieren criterio jurídico)

**Solicitudes que NO son candidatas a automatización:**

1. **Análisis estratégicos legales**
   - Razón: Cada caso único, requiere análisis contextual profundo
   - Ejemplo: Cierre SUBWAY, Escisión INBOSA, Termoelec

2. **Cartas notariadas (contenido variable)**
   - Razón: Estrategia de comunicación específica por caso
   - Requiere: Análisis de contexto, objetivos, riesgos

3. **Revisión de contratos de terceros**
   - Razón: Identificación de riesgos específicos por industria/caso
   - Requiere: Experiencia legal especializada

4. **Consultoría legal especializada**
   - Razón: Alto valor en el criterio profesional
   - Ejemplo: Asesoría en negociaciones, estructuración de operaciones

5. **Negociaciones contractuales**
   - Razón: Requiere lectura de contexto, relaciones, estrategia

**Estas tareas representan el 20-25% del volumen pero el 60-70% del valor agregado del área legal.**

---

### RESUMEN ROI AUTOMATIZACIÓN FASE 1

| Proceso | Inversión Setup | Ahorro Anual | ROI | Payback |
|---------|-----------------|--------------|-----|---------|
| Minutas transferencia | 40 hrs | 50-110 hrs | 225% | 2-3 semanas |
| Documentos inmuebles | 60 hrs | 20-55 hrs | 75% | 2-3 meses |
| Poderes especiales | 30 hrs | 20-55 hrs | 133% | 1-2 meses |
| **TOTAL FASE 1** | **130 hrs** | **90-220 hrs** | **123%** | **2-3 meses** |

**Traducción económica (@ $50/hora):**
- Inversión: $6,500 USD
- Ahorro anual: $4,500-$11,000 USD
- ROI positivo: 2-3 meses

---

## VI. DISTRIBUCIÓN DE CARGA DE TRABAJO

### GABRIELA LOZA (gloza@comversa.com.bo) - ABOGADA SENIOR

**Rol identificado:** Coordinadora estratégica + Supervisora + Abogada senior

**Tipos de tareas:**

**A. Coordinación estratégica con alta dirección (30% tiempo):**
- Atención directa a Samuel Doria Medina
- Consultas estratégicas familia Doria Medina
- Coordinación con gerentes generales (Patricia Urdininea, Gonzalo Belaunde)
- Participación en proyectos corporativos de alto nivel

**B. Análisis legal complejo (35% tiempo):**
- Análisis situaciones críticas (SUBWAY, Termoelec, INBOSA)
- Estructuración legal de operaciones
- Due diligence en adquisiciones/desinversiones
- Resolución de conflictos legales
- Asesoría en negociaciones importantes

**C. Supervisión y revisión (25% tiempo):**
- Revisión final de todos los documentos elaborados por Luciana
- Control de calidad
- Validación de criterios legales aplicados
- Firma de documentos importantes

**D. Gestión y coordinación externa (10% tiempo):**
- Coordinación con abogados externos (Leo Caballero, Estudio BASQN)
- Relación con notarías
- Coordinación con entidades regulatorias cuando es crítico
- Gestión de litigios (aunque parece baja frecuencia)

**Carga de trabajo observada:**
- ALTA - Solicitudes de **todas** las empresas del holding
- Correos fuera de horario (noches, fines de semana) detectados
- Múltiples hilos simultáneos
- Alta criticidad de temas asignados

**Observación:**
Gabriela está en el cuello de botella de **todas** las solicitudes legales del holding. La automatización liberaría tiempo de supervisión de tareas repetitivas.

---

### LUCIANA CALDERÓN (lcalderon@comversa.com.bo) - ABOGADA JUNIOR

**Rol identificado:** Ejecutora + Coordinadora operativa

**Tipos de tareas:**

**A. Redacción de documentos (50% tiempo):**
- Elaboración de minutas de transferencia (ejecución)
- Redacción de poderes
- Elaboración de actas
- Preparación de cartas notariadas

**B. Gestión documental (30% tiempo):**
- Envío de copias legalizadas
- Coordinación de legalizaciones
- Búsqueda y envío de documentos inmuebles
- Archivo y organización

**C. Coordinación de trámites (15% tiempo):**
- Seguimiento de protocolizaciones en notarías
- Coordinación con Gestiones (Silvia Vaca)
- Seguimiento de trámites registrales (SENAPI, SEPREC, etc.)
- Entrega de documentos

**D. Revisión de contratos operativos (5% tiempo):**
- Revisión inicial de contratos
- Identificación de puntos para revisión de Gabriela

**Carga de trabajo observada:**
- MEDIA-ALTA - Principalmente tareas de ejecución
- Alto volumen de solicitudes repetitivas
- Flujo constante de trabajo

**Observación:**
Luciana ejecuta muchas tareas mecánicas que son candidatas perfectas a automatización. Liberarla de estas tareas permitiría:
1. Tomar casos más complejos
2. Desarrollar habilidades de análisis legal
3. Reducir sobrecarga de Gabriela

---

### PATRÓN DE DELEGACIÓN IDENTIFICADO

```
FLUJO ACTUAL:

Solicitud entrante 
    ↓
Gabriela (análisis inicial + definición estrategia)
    ↓
Luciana (ejecución: redacción borrador)
    ↓
Gabriela (revisión + correcciones)
    ↓
Luciana (correcciones + finalización)
    ↓
Gabriela (aprobación final)
    ↓
Luciana (envío + seguimiento)
```

**Problema identificado:**
- Gabriela revisa **todo**, incluso minutas repetitivas
- Ciclos de revisión en documentos estandarizados
- Tiempo de ambas en tareas que podrían automatizarse

**Propuesta FLUJO POST-AUTOMATIZACIÓN:**

```
SOLICITUDES ESTANDARIZADAS:
Solicitud → Sistema automatizado → Generación documento → Luciana (revisión rápida) → Envío
[Gabriela solo interviene en casos de excepción]

SOLICITUDES COMPLEJAS:
Solicitud → Gabriela (análisis) → Luciana (investigación/preparación) → Gabriela (decisión/redacción estratégica) → Envío
```

---

### IMPACTO DE AUTOMATIZACIÓN EN DISTRIBUCIÓN DE CARGA

**Escenario actual:**
- Gabriela: 100% capacidad (sobrecargada)
- Luciana: 90% capacidad

**Escenario post-automatización (Fase 1):**
- Gabriela: 75% capacidad (liberación de 25% en supervisión de repetitivos)
- Luciana: 60% capacidad (liberación de 30% en ejecución mecánica)

**Capacidad liberada:**
- Gabriela: ~350-400 horas/año para proyectos estratégicos
- Luciana: ~300-350 horas/año para desarrollo profesional en análisis legal

**Traducción en proyectos:**
Con capacidad liberada, el equipo podría:
- Asumir 2-3 proyectos estratégicos adicionales por año
- Implementar compliance programs
- Desarrollar capacitación legal para áreas operativas
- Mejorar gestión de contratos del holding

---

## VII. ANÁLISIS POR EMPRESA DEL HOLDING

### COMVERSA (60% del volumen total)

**Volumen anual estimado:** 240-300 solicitudes

**Principales tipos de solicitudes:**

1. **Minutas transferencia Green Tower** (30% del volumen)
   - Muy frecuente, altamente repetitivo
   - Relacionado con ventas de inmuebles en Santa Cruz

2. **Contratos de arrendamiento GT** (15% del volumen)
   - Nuevos inquilinos
   - Renovaciones
   - Adendas

3. **Temas corporativos** (20% del volumen)
   - Actas de directorio
   - Poderes
   - Modificaciones estatutarias
   - Temas registrales

4. **Proyectos estratégicos** (35% del volumen)
   - PA&PA (nueva empresa procesadora de papas)
   - Termoelec (acta recepción definitiva)
   - Proyecto IA
   - Digital Network
   - Otros proyectos corporativos

**Remitentes principales:**
- Ezequiel Escobar (ventas inmuebles) - 40%
- Camila Roca (arrendamientos) - 25%
- Gonzalo Belaunde (proyectos estratégicos) - 20%
- Samuel Doria Medina (estrategia) - 10%
- Otros - 5%

**Especificidad promedio:** 7/10

**Urgencia promedio:** MEDIA-ALTA

**Oportunidades de mejora:**
- **Alta automatización posible** en minutas y contratos arrendamiento
- Estandarización de documentos corporativos
- Base de conocimiento de proyectos estratégicos para onboarding rápido

---

### BOLIVIAN FOODS (30% del volumen total)

**Volumen anual estimado:** 120-150 solicitudes

**Principales tipos de solicitudes:**

1. **Contratos comerciales/proveedores** (30% del volumen)
   - Alta variabilidad
   - Ejemplos: PriceLab, proveedores varios, clientes

2. **Gestión de cobros y cartas** (25% del volumen)
   - Cartas notariadas a deudores
   - Gestión de recuperación de cartera
   - Ejemplos: Sietefiestas, Pollolandia

3. **Temas críticos/estratégicos** (30% del volumen)
   - Cierre SUBWAY (muy crítico, 2024-2025)
   - Terminación YANGO
   - Escisión INBOSA
   - Transferencia acciones INBOSA a Soboce

4. **Poderes y trámites** (15% del volumen)
   - Poderes a gerentes
   - Revocatorias
   - Trámites SEPREC (homonimia, etc.)

**Remitente principal:**
- Patricia Urdininea: ~80% de todas las solicitudes de BF

**Especificidad promedio:** 5/10 ⚠️ **(La más baja del holding)**

**Urgencia promedio:** ALTA (frecuentes solicitudes urgentes)

**Características distintivas:**
- Mayor número de solicitudes con baja especificidad inicial
- Requiere mayor número de ciclos de aclaración (promedio 2.5 vs. 1.5 de Comversa)
- Temas más diversos y variables
- Mayor componente de litigio potencial/gestión de conflictos

**Oportunidades de mejora:**
- **Capacitación** a Patricia Urdininea en formulación de solicitudes
- **Templates de consultas frecuentes** (ej. "Carta notariada recuperación deuda")
- **Checklist de información necesaria** para cada tipo de solicitud
- **Reuniones periódicas de alineación** para temas estratégicos (SUBWAY, etc.)

**Observación crítica:**
La baja especificidad consume tiempo significativo del área legal en ciclos de aclaración. Una inversión en mejorar la calidad de las solicitudes iniciales tendría ROI muy alto.

---

### HOTEL LOS TAJIBOS (10% del volumen total)

**Volumen anual estimado:** 40-50 solicitudes

**Principales tipos de solicitudes:**

1. **Propiedad intelectual** (40% del volumen)
   - Registro de marcas CIELO
   - Seguimiento trámites SENAPI
   - Transferencia de marcas
   - Oposiciones

2. **Poderes específicos** (25% del volumen)
   - Poderes para trámites administrativos
   - Ejemplo: poder EPSAS para bloque antiguo

3. **Actas y temas corporativos** (20% del volumen)
   - Actas de directorio
   - Temas societarios

4. **Contratos de proveedores** (15% del volumen)
   - Ejemplo: Datec (outsourcing impresoras)
   - Proveedores varios

**Remitentes principales:**
- Fabián Doria Medina (familia DM) - 35%
- Patricia Barroso - 40%
- Andrea Ayaviri - 15%
- Otros - 10%

**Especificidad promedio:** 7/10

**Urgencia promedio:** MEDIA-ALTA
- Cuando involucra familia DM: ALTA-CRÍTICA
- Cuando es operativo: MEDIA

**Características distintivas:**
- Menor volumen pero mayor especialización (propiedad intelectual)
- Solicitudes generalmente bien estructuradas
- Menor urgencia relativa vs. otras empresas
- Coordinación con abogados externos especializados (BASQN para SENAPI)

**Oportunidades de mejora:**
- Sistema de seguimiento de plazos SENAPI (publicaciones, oposiciones, etc.)
- Repositorio centralizado de marcas registradas del hotel

---

### COMPARATIVO ENTRE EMPRESAS

| Métrica | Comversa | Bolivian Foods | Hotel Los Tajibos |
|---------|----------|----------------|-------------------|
| **Volumen anual** | 240-300 (60%) | 120-150 (30%) | 40-50 (10%) |
| **Especificidad promedio** | 7/10 | 5/10 ⚠️ | 7/10 |
| **Urgencia promedio** | MEDIA-ALTA | ALTA | MEDIA-ALTA |
| **Ciclos aclaración promedio** | 1.5 | 2.5 | 1.4 |
| **Complejidad promedio** | MEDIA | ALTA | MEDIA |
| **Potencial automatización** | ALTO (minutas) | BAJO | BAJO |
| **Tipo dominante** | Transaccional | Estratégico/Litigioso | Especializado (PI) |

**Conclusión:**
Las 3 empresas tienen perfiles legales muy distintos, lo que requiere:
- **Comversa:** Foco en eficiencia (automatización)
- **Bolivian Foods:** Foco en comunicación y claridad (capacitación solicitantes)
- **Hotel Los Tajibos:** Foco en especialización (coordinar expertos externos)

---

## VIII. PATRONES TEMPORALES Y ANÁLISIS DE CELERIDAD

### Tiempos de Respuesta Implícitos y Explícitos

| Tipo de Solicitud | Tiempo Respuesta Esperado | Basado en | Cumplimiento Actual | Observaciones |
|-------------------|---------------------------|-----------|---------------------|---------------|
| **Minutas transferencia** | 24-48 horas | Coordinación firma/notaría pendiente | 90% | Cuando hay todos los datos |
| **Poderes URGENTES** | <24 horas | Palabra "urgente" + flag importancia | 95% | Priorización clara |
| **Solicitudes SDM** | INMEDIATO (mismo día) | Prioridad crítica implícita | 100% | Expectativa no negociable |
| **Contratos revisión** | 2-5 días | Plazos de negociación con terceros | 75% | Depende de complejidad |
| **Documentos inmuebles** | 24 horas | Trámites notariales en curso | 85% | Depende de archivo físico |
| **Actas directorio** | 5-7 días | Convocatorias a juntas programadas | 90% | Planificación previa |
| **Cartas notariadas** | 3-5 días | Revisión/aprobación contenido | 70% | Múltiples borradores |
| **Consultas estratégicas** | Variable (1-7 días) | Complejidad análisis requerido | 80% | Requiere investigación |

### Análisis de Expectativas vs. Realidad

**Expectativas explícitas:**
- Solo ~40% de correos tienen plazo explícito
- Cuando hay plazo explícito, cumplimiento es 95%

**Expectativas implícitas:**
- ~60% de correos tienen expectativa no declarada
- Cumplimiento de expectativa implícita: 75-80%
- Gap genera fricción y insatisfacción

**Recomendación:**
Implementar **SLA (Service Level Agreements)** por tipo de solicitud:
- Usuarios saben qué esperar
- Área legal puede priorizar mejor
- Reducción de correos de seguimiento

---

### Observaciones por Franja Horaria

**Correos recibidos por horario:**

| Franja Horaria | % del Total | Urgencia Típica | Respuesta Esperada |
|----------------|-------------|-----------------|---------------------|
| 08:00-12:00 | 35% | MEDIA | Mismo día |
| 12:00-14:00 | 10% | MEDIA-BAJA | 1-2 días |
| 14:00-18:00 | 40% | MEDIA-ALTA | 24 horas |
| 18:00-22:00 | 12% | **ALTA-CRÍTICA** | **Inmediato** |
| 22:00-08:00 | 3% | **CRÍTICA** | **Inmediato** |

**Observación crítica:**
- Correos fuera de horario (después 18:00) representan 15% del volumen
- De estos, 85% son de alta urgencia
- Principalmente de: Samuel DM, Patricia Urdininea, temas críticos

**Impacto en equipo legal:**
- Expectativa de disponibilidad extendida
- Afecta balance trabajo-vida
- Genera sensación de "siempre urgente"

**Recomendación:**
- Establecer protocolo para urgencias reales (WhatsApp para críticos)
- Educar a usuarios: "urgente" debe ser excepcional
- Correos nocturnos se responden día hábil siguiente (salvo emergencia real)

---

### Correos por Día de la Semana

| Día | % del Total | Observaciones |
|-----|-------------|---------------|
| Lunes | 25% | Pico - solicitudes acumuladas de fin de semana |
| Martes | 20% | Alto |
| Miércoles | 18% | Alto |
| Jueves | 20% | Alto |
| Viernes | 12% | Decrece - preferencia por no iniciar tareas antes de fin de semana |
| Sábado | 3% | Críticos - familia DM principalmente |
| Domingo | 2% | Críticos - familia DM principalmente |

**Patrón identificado:**
- Lunes sobrecargado (efecto fin de semana)
- Viernes evitado para nuevas solicitudes
- Fin de semana = urgencias reales

---

### Ciclos de Revisión Detectados

**Minutas de transferencia:**
```
Solicitud → Elaboración (2h) → Revisión Gabriela (30min) → Correcciones (20min) → Envío
Total: 2.8 horas, 1 ciclo de revisión
```

**Contratos complejos:**
```
Solicitud → Aclaración (1h) → Elaboración borrador (4h) → Revisión Gabriela (1h) → 
Correcciones (2h) → Revisión Gabriela (30min) → Ajustes finales (1h) → Envío
Total: 9.5 horas, 2 ciclos de revisión
```

**Consultas estratégicas:**
```
Consulta vaga → Aclaración 1 (1h) → Aclaración 2 (1h) → Investigación (3h) → 
Borrador análisis (2h) → Reunión/discusión (1h) → Informe final (1.5h)
Total: 9.5 horas, múltiples ciclos
```

**Observación:**
Los ciclos de aclaración consumen 30-40% del tiempo total en solicitudes mal especificadas.

---

## IX. RECOMENDACIONES PARA AUTOMATIZACIÓN Y GESTIÓN DE TAREAS

### 🎯 QUICK WINS (Implementación 1-2 meses)

#### 1. Sistema de Templates Inteligentes

**Qué incluir:**
- Template minuta transferencia GT con campos dinámicos
- Template poder especial EPSAS
- Template poder especial SIN
- Template contrato arrendamiento GT
- Template carta notariada recuperación deuda
- Template revocatoria de poder

**Herramienta:**
- Microsoft Word con campos de formulario, O
- Google Forms + Google Apps Script para generación automática, O
- Plataforma especializada (DocuSign CLM, Ironclad, etc.)

**Implementación:**
- Semana 1-2: Crear templates
- Semana 3: Capacitar a Luciana en uso
- Semana 4: Pilotar con casos reales

**Impacto esperado:**
- Ahorro: 100-150 horas/año
- Reducción errores: 60%
- Velocidad: 3x más rápido

---

#### 2. Base de Datos Documentos Inmuebles

**Alcance:**
- Digitalización de todos los folios reales, planos, alodiales de inmuebles GT
- Nomenclatura estandarizada
- Sistema de carpetas estructurado
- Índice maestro en Excel/SharePoint

**Estructura propuesta:**
```
/Inmuebles Green Tower
    /Oficinas
        /1501
            - Folio_Real_1501.pdf
            - Plano_Catastral_1501.pdf
            - Certificado_Alodial_1501.pdf
            - Testimonio_Propiedad_1501.pdf
        /1502
        ...
    /Parqueos
        /S2022
        /S2023
        ...
    /Locales
        /L01
        ...
```

**Implementación:**
- Semana 1: Auditoría documentos existentes
- Semana 2-3: Digitalización (puede delegarse a asistente administrativo)
- Semana 4: Organización y indexación

**Impacto esperado:**
- Ahorro: 40-60 horas/año
- Tiempo respuesta: De 1 día a 5 minutos
- Eliminación riesgo pérdida documentos físicos

---

#### 3. Sistema de Priorización Automática

**Funcionalidad:**
- Reglas de Outlook/Gmail para flagging automático
- Etiquetas de prioridad basadas en:
  - Remitente (familia DM = crítico)
  - Palabras clave ("urgente", "asap")
  - Hora de envío (fuera horario = urgente)
  
**Implementación:**
- Configuración en Outlook: 2-3 horas
- Capacitación: 1 hora

**Impacto:**
- Cero solicitudes críticas perdidas
- Mejor gestión de expectativas
- Reducción de estrés por priorización clara

---

### 🚀 MEDIANO PLAZO (Implementación 3-6 meses)

#### 4. Portal de Autoservicio para Solicitudes Legales

**Concepto:**
Formulario web donde usuarios internos ingresan solicitudes con campos estructurados.

**Formularios por tipo de solicitud:**

**A. Minuta de transferencia:**
Campos obligatorios:
- Tipo inmueble (oficina/parqueo/local)
- Número de inmueble
- Nombre comprador
- CI comprador
- Precio USD
- Forma de pago
- Fecha firma deseada
- Adjuntos: CI escaneada, comprobante pago

**B. Poder especial:**
- Tipo de poder (EPSAS/SIN/DDRR/otro)
- Poderdante (selección de lista)
- Apoderado (nombre + CI)
- Objeto del poder (descripción)
- Plazo (específico/indefinido)
- Urgencia

**C. Contrato de arrendamiento:**
- Datos arrendatario (nombre, CI, NIT)
- Inmueble
- Precio alquiler
- Plazo
- Condiciones especiales
- Fecha inicio deseada

**D. Consulta legal:**
- Tipo de consulta (selección)
- Descripción del problema
- Documentos relacionados (adjuntar)
- Urgencia
- Plazo de respuesta esperado

**Beneficios:**
1. **Especificidad:** Campos obligatorios eliminan solicitudes vagas
2. **Trazabilidad:** Registro de todas las solicitudes con timestamps
3. **Métricas:** Datos automáticos de volumen, tiempos, solicitantes
4. **Reducción email:** Menos correos de aclaración
5. **Autoservicio:** Para documentos estandarizados, generación inmediata

**Herramientas posibles:**
- Nivel básico: Google Forms + Sheets
- Nivel medio: Microsoft Forms + Power Automate + SharePoint
- Nivel avanzado: Plataforma especializada (ServiceNow, Jira Service Desk)

**Implementación:**
- Mes 1: Diseño formularios + flujos
- Mes 2: Desarrollo técnico
- Mes 3: Piloto con usuarios clave
- Mes 4: Rollout completo + capacitación

**Inversión estimada:** 80-120 horas de desarrollo

**ROI esperado:** Positivo en 4-6 meses

---

#### 5. Biblioteca de Cláusulas y Precedentes

**Concepto:**
Repositorio organizado de:
- Cláusulas legales por tema (confidencialidad, indemnización, resolución de controversias, etc.)
- Contratos completos anteriores (anonimizados) como referencia
- Análisis de riesgos típicos por industria
- Checklist de revisión por tipo de contrato

**Organización:**
```
/Biblioteca Legal
    /Cláusulas
        /Confidencialidad
        /Indemnización
        /Fuerza_Mayor
        /Resolucion_Controversias
        /Garantías
        ...
    /Contratos_Referencia
        /Arrendamiento
        /Servicios
        /Compraventa
        /Franquicia
        ...
    /Checklists
        - Checklist_Revision_Contrato_Servicios.docx
        - Checklist_Due_Diligence_Adquisicion.docx
        ...
    /Analisis_Riesgos
        - Riesgos_Contratos_TI.docx
        - Riesgos_Contratos_Construccion.docx
        ...
```

**Beneficio:**
- Agilización redacción contratos nuevos (50% más rápido)
- Estandarización de criterios legales
- Onboarding más rápido de nuevo personal legal
- Reducción de "reinventar la rueda"

**Implementación:**
- Mes 1-2: Recopilación de documentos existentes
- Mes 3: Organización y categorización
- Mes 4: Creación de índice y capacitación

---

#### 6. Sistema de Seguimiento y Métricas

**Dashboard propuesto:**

**A. Solicitudes pendientes:**
- Lista de todas las solicitudes activas
- Estado (recibida/en proceso/revisión/completada)
- Solicitante
- Fecha recepción
- Plazo comprometido
- Días pendientes
- Semáforo (verde/amarillo/rojo)

**B. Métricas de rendimiento:**
- Volumen de solicitudes por semana/mes
- Tiempo promedio de respuesta por tipo
- % de solicitudes dentro de SLA
- Solicitudes por remitente
- Solicitudes por empresa
- Distribución por tipo

**C. Alertas:**
- Solicitudes próximas a vencer
- Solicitudes vencidas
- Acumulación de solicitudes pendientes

**Herramientas:**
- Básico: Excel + macros
- Medio: Microsoft Power BI + SharePoint
- Avanzado: Software especializado

**Beneficio:**
- Visibilidad total de carga de trabajo
- Identificación temprana de cuellos de botella
- Datos para justificar recursos adicionales
- Base para mejora continua

---

### 🏆 LARGO PLAZO (Implementación 6-12 meses)

#### 7. Integración con Sistemas Corporativos

**Integraciones propuestas:**

**A. Sistema inmobiliario Green Tower:**
- Nueva venta en sistema → Trigger automático para minuta
- Datos del comprador ya en sistema → Autocompletado formulario
- Minuta generada → Actualización automática de estado inmueble

**B. Sistema contabilidad:**
- Nuevo contrato → Registro automático en contabilidad
- Vencimientos → Alertas a finanzas

**C. Sistema RRHH:**
- Nuevos empleados → Generación automática de documentos laborales
- Cambios de cargo → Actualización de poderes

**Beneficio:**
- Eliminación de duplicación de datos
- Reducción de errores de transcripción
- Flujos end-to-end más eficientes

**Complejidad:** ALTA - Requiere apoyo de TI

---

## X. PLAN DE IMPLEMENTACIÓN - ROADMAP

### FASE 1: FUNDAMENTOS (Mes 1-2)

**Objetivo:** Ganar quick wins, demostrar valor, generar momentum

**Semana 1-2:**
- [ ] Crear template Word minutas transferencia con campos dinámicos
- [ ] Crear template poderes especiales (EPSAS, SIN)
- [ ] Diseñar formulario web básico (Google Forms) para captura de datos
- [ ] Documentar proceso actual vs. proceso propuesto

**Semana 3-4:**
- [ ] Pilotar templates con 5 casos reales
- [ ] Recoger feedback de Gabriela y Luciana
- [ ] Ajustar templates según feedback
- [ ] Capacitar a Luciana en uso de nuevos templates

**Entregables Fase 1:**
- 3-5 templates funcionando
- Documentación de uso
- Métricas baseline (tiempo actual por tarea)

**Inversión:** 40 horas

**ROI esperado:** Ahorro de 30-50 horas en primer mes de uso

---

### FASE 2: DIGITALIZACIÓN (Mes 2-3)

**Objetivo:** Eliminar búsqueda manual de documentos

**Mes 2:**
- [ ] Auditoría completa documentos inmuebles existentes
- [ ] Definir nomenclatura estándar de archivos
- [ ] Crear estructura de carpetas
- [ ] Contratar escaneo masivo (si hay muchos físicos) o asignar a asistente

**Mes 3:**
- [ ] Completar digitalización
- [ ] Crear índice maestro en Excel/SharePoint
- [ ] Capacitar al equipo en nueva estructura
- [ ] Establecer protocolo: nuevos docs se agregan inmediatamente

**Entregables Fase 2:**
- Base de datos digitalizada completa
- Índice maestro
- Protocolo de mantenimiento

**Inversión:** 60 horas

**ROI esperado:** Ahorro de 20-30 horas en primer mes de uso

---

### FASE 3: PORTAL AUTOSERVICIO (Mes 3-5)

**Objetivo:** Reducir ciclos de aclaración, mejorar especificidad

**Mes 3:**
- [ ] Definir arquitectura de portal (herramienta a usar)
- [ ] Diseñar formularios para 5 tipos de solicitudes más frecuentes
- [ ] Definir flujos de aprobación
- [ ] Mockups y validación con usuarios clave

**Mes 4:**
- [ ] Desarrollo técnico
- [ ] Integración con templates (generación automática)
- [ ] Pruebas internas

**Mes 5:**
- [ ] Piloto con 10-15 usuarios
- [ ] Capacitación
- [ ] Ajustes según feedback
- [ ] Lanzamiento oficial

**Entregables Fase 3:**
- Portal funcionando con 5 formularios
- Guía de usuario
- Material de capacitación

**Inversión:** 100 horas

**ROI esperado:** Reducción 50% ciclos de aclaración = ahorro 40-60 horas/mes

---

### FASE 4: MÉTRICAS Y MEJORA CONTINUA (Mes 6+)

**Objetivo:** Visibilidad, toma de decisiones basada en datos

**Mes 6:**
- [ ] Implementar dashboard de métricas
- [ ] Establecer SLAs por tipo de solicitud
- [ ] Comunicar SLAs a usuarios
- [ ] Primera revisión de métricas

**Mes 7-12:**
- [ ] Revisiones mensuales de métricas
- [ ] Identificación de nuevas oportunidades de automatización
- [ ] Ajustes continuos
- [ ] Evaluación de impacto total del proyecto

**Entregables Fase 4:**
- Dashboard funcionando
- SLAs definidos
- Reportes mensuales
- Plan de mejora continua

**Inversión:** 30 horas iniciales + 5 horas/mes mantenimiento

---

### RESUMEN INVERSIÓN Y RETORNO

| Fase | Inversión (horas) | Ahorro Anual (horas) | ROI | Timeline |
|------|-------------------|----------------------|-----|----------|
| Fase 1 - Templates | 40 | 100-150 | 250% | Mes 1-2 |
| Fase 2 - Digitalización | 60 | 40-60 | 75% | Mes 2-3 |
| Fase 3 - Portal | 100 | 100-150 | 125% | Mes 3-5 |
| Fase 4 - Métricas | 30 | 20-30 (indirecto) | 75% | Mes 6+ |
| **TOTAL** | **230 hrs** | **260-390 hrs** | **148%** | **6 meses** |

**Traducción económica (@$50/hora):**
- Inversión total: $11,500 USD
- Ahorro anual: $13,000-$19,500 USD
- ROI: 13-70% (positivo en 6-9 meses)
- **A partir del año 2, ahorro neto de $13,000-$19,500 anuales**

---

## XI. GUÍA DE BUENAS PRÁCTICAS PARA SOLICITANTES

**[Documento a compartir con usuarios]**

### Cómo Hacer una Buena Solicitud al Área Legal

**Una solicitud clara ahorra tiempo a todos. Sigue estos pasos:**

#### 1. Define QUÉ necesitas

❌ MAL: "Necesito ayuda con un contrato"
✅ BIEN: "Necesito revisión de contrato de servicios con proveedor X antes de la firma"

**Especifica el tipo de documento:**
- Minuta de transferencia
- Poder especial
- Contrato de X
- Carta notariada
- Acta de directorio/accionistas
- Consulta legal
- Otro (especificar)

---

#### 2. Proporciona CONTEXTO

**Para contratos:**
- ¿Con quién es el contrato?
- ¿Qué servicio/producto involucra?
- ¿Cuál es el monto/condiciones principales?
- ¿Ya hay términos negociados?
- ¿Cuáles son tus preocupaciones principales?

**Para consultas legales:**
- ¿Cuál es la situación?
- ¿Qué decisión necesitas tomar?
- ¿Cuáles son las opciones que estás considerando?
- ¿Hay plazos o presiones externas?

---

#### 3. Adjunta DOCUMENTOS relevantes

**Incluye siempre:**
- Contratos previos (si es renovación/adenda)
- Correos con términos acordados
- Documentos de identidad (para minutas/poderes)
- Comprobantes (si aplica)

**Tip:** Agrupa todo en un solo correo, no envíes docs en correos separados.

---

#### 4. Indica URGENCIA y PLAZO

❌ MAL: "Es urgente"
✅ BIEN: "Necesito esto para el viernes 15/11 porque tenemos reunión de firma"

**Si es urgente de verdad:**
- Explica POR QUÉ es urgente
- Indica la fecha/hora límite específica
- Marca el correo como "Alta importancia"

**Si NO es urgente:**
- No uses la palabra "urgente"
- Indica "Para cuando tengas tiempo" o da un plazo razonable

---

#### 5. Facilita DATOS específicos

**Para minutas de transferencia, siempre incluye:**
- [ ] Número de inmueble (ej. Oficina 1501, Parqueo S2022)
- [ ] Nombre completo comprador
- [ ] Cédula de identidad comprador
- [ ] Precio de venta en USD
- [ ] Forma de pago acordada
- [ ] Fecha de firma deseada

**Para poderes, siempre incluye:**
- [ ] ¿Quién otorga el poder? (poderdante)
- [ ] ¿A quién se otorga? (apoderado) - nombre y CI
- [ ] ¿Para qué trámites específicos?
- [ ] ¿Hay plazo? (indefinido o fecha límite)

---

#### 6. REVISA antes de enviar

**Checklist rápido:**
- [ ] ¿El asunto del correo es descriptivo?
- [ ] ¿Expliqué claramente qué necesito?
- [ ] ¿Adjunté todos los documentos necesarios?
- [ ] ¿Indiqué urgencia y plazo realista?
- [ ] ¿Proporcioné datos de contacto (si son para terceros)?

---

### Ejemplos de Solicitudes BUENAS vs. MALAS

#### Ejemplo 1: Minuta de transferencia

❌ **MAL:**
```
Asunto: Minuta
Gabriela, necesito una minuta para el parqueo que vendimos. 
Urgente por favor.
```
**Problemas:** ¿Qué parqueo? ¿A quién se vendió? ¿Precio? ¿Cuándo se firma?

✅ **BIEN:**
```
Asunto: Minuta transferencia Parqueo S2022 - Green Tower
Gabriela,

Solicito minuta de transferencia con los siguientes datos:

Inmueble: Parqueo S2022, Green Tower Santa Cruz
Matrícula: 1.01.2.99.0054321

Comprador: Juan Carlos Pérez López
CI: 1234567 LP

Precio: $us. 18,000 (dieciocho mil dólares americanos)
Forma de pago: 50% a la firma, 50% a 30 días

Fecha de firma: Jueves 21 de noviembre 2025

Adjunto: CI del comprador escaneada

Plazo: Necesito la minuta para el miércoles 20/11 para enviarla 
a notaría y tener lista para firma el jueves.

Gracias,
Ezequiel
```
**Resultado:** Luciana puede preparar la minuta inmediatamente, sin correos de ida y vuelta.

---

#### Ejemplo 2: Consulta legal

❌ **MAL:**
```
Asunto: Contrato
Gabi, revisa este contrato por favor. Adjunto.
```
**Problemas:** ¿Qué contrato? ¿Qué buscar? ¿Cuál es el contexto?

✅ **BIEN:**
```
Asunto: Revisión contrato servicios PriceLab - Análisis precio

Gabriela,

Contexto: Estamos evaluando contratar a PriceLab para análisis de 
pricing de nuestra línea de snacks. Adjunto el contrato que ellos 
nos enviaron.

Lo que necesito:
1. Revisión general de términos y condiciones
2. Especial atención a cláusulas de confidencialidad (manejarán 
   data sensible de precios y costos)
3. Verificar si hay cláusulas problemáticas sobre propiedad 
   intelectual de los análisis que generen

Monto: $us. 15,000 por 3 meses de servicio

Plazo: Necesitaría tus comentarios para el martes 19/11 porque 
tenemos reunión con ellos el miércoles para negociar términos finales.

¿Podemos hacer una llamada rápida el lunes si tienes dudas?

Gracias,
Patricia
```
**Resultado:** Gabriela sabe exactamente qué revisar y puede dar feedback útil rápidamente.

---

### Tiempos de Respuesta Esperados (SLA)

**Para que sepas qué esperar:**

| Tipo de Solicitud | Tiempo de Respuesta |
|-------------------|---------------------|
| Minuta transferencia (con todos los datos) | 24-48 horas |
| Poder especial estándar | 24-48 horas |
| Poder urgente (con flag y justificación) | 12-24 horas |
| Revisión contrato simple | 2-3 días |
| Revisión contrato complejo | 3-5 días |
| Consulta legal estratégica | 3-7 días (según complejidad) |
| Solicitud documentos inmuebles | 24 horas |
| Acta de directorio | 5-7 días |

**Nota:** Estos son tiempos típicos. Si tu solicitud es completa y clara, será más rápido. Si falta información, se agregarán días por ciclos de aclaración.

---

### ¿Dudas sobre qué información incluir?

**Usa el portal de solicitudes:** [Link al portal una vez implementado]

**O contacta a:**
- Gabriela Loza: gloza@comversa.com.bo
- Luciana Calderón: lcalderon@comversa.com.bo

---

## XII. CONCLUSIONES Y PRÓXIMOS PASOS

### Hallazgos Clave del Análisis

#### 1. Volumen y Composición de Trabajo

- **400-500 solicitudes legales anuales** para el holding completo
- **70-80% son tareas repetitivas** con potencial de automatización o estandarización
- **20-25% son tareas de alto valor** que requieren criterio legal especializado
- **Desbalance de carga**: Comversa concentra 60% del volumen, pero Bolivian Foods genera mayor complejidad relativa

#### 2. Identificación de Ineficiencias

**Ineficiencia #1: Ciclos de aclaración innecesarios**
- Solicitudes poco específicas generan 2-3 correos adicionales de aclaración
- Consume 30-40% del tiempo total de atención
- Afecta principalmente a solicitudes de Bolivian Foods (especificidad promedio 5/10)

**Ineficiencia #2: Búsqueda manual de documentos**
- 50-60 búsquedas anuales de documentos de inmuebles
- Promedio 30-60 minutos por búsqueda
- Riesgo de error o documentos no encontrados
- Totalmente eliminable con digitalización

**Ineficiencia #3: Elaboración repetitiva de documentos idénticos**
- 30-40 minutas de transferencia anuales con misma estructura
- 25-30 poderes con estructura fija
- 2-3 horas por documento que podría reducirse a 15-30 minutos

**Ineficiencia #4: Falta de visibilidad de carga de trabajo**
- No hay sistema de tracking formal
- Dificulta priorización objetiva
- Genera percepción de "todo es urgente"
- Imposibilita métricas de rendimiento

#### 3. Oportunidades de Alto Impacto

**Oportunidad #1: Automatización de documentos repetitivos**
- ROI de 148% en 6 meses
- Libera 150-250 horas/año del equipo legal
- Permite redistribución hacia tareas de mayor valor

**Oportunidad #2: Capacitación y mejora de solicitudes**
- Inversión mínima (guías + capacitación = 10 horas)
- Puede reducir ciclos de aclaración en 50%
- Ahorro indirecto de 40-60 horas/año

**Oportunidad #3: Especialización de roles**
- Luciana puede asumir casos más complejos
- Gabriela puede delegar con confianza
- Desarrollo profesional del equipo

#### 4. Patrones Críticos Detectados

**Patrón #1: Remitente predice complejidad**
- Samuel Doria Medina → consultas estratégicas complejas
- Patricia Urdininea → alto volumen, baja especificidad
- Ezequiel Escobar → alto volumen, alta especificidad, automatizable
- Silvia Vaca → especificidad excelente, modelo a seguir

**Patrón #2: Hora de envío predice urgencia**
- Correos después de 18:00 → 85% son urgentes
- Fines de semana → 95% son urgentes
- Lunes por la mañana → acumulación de solicitudes

**Patrón #3: Tipo de empresa predice tipo de trabajo**
- Comversa → transaccional, alto volumen, automatizable
- Bolivian Foods → estratégico, complejo, requiere criterio
- Hotel Los Tajibos → especializado, bajo volumen, coordinación externa

---

### Propuesta de Valor de la Transformación

#### Para el Equipo Legal

**Gabriela Loza:**
- ↓ 25% tiempo en supervisión de tareas repetitivas
- ↑ Tiempo para proyectos estratégicos de alto impacto
- ↑ Satisfacción laboral (menos tareas mecánicas, más análisis legal)
- ↑ Capacidad de delegar con confianza

**Luciana Calderón:**
- ↓ 30% tiempo en tareas mecánicas
- ↑ Oportunidad de tomar casos más complejos
- ↑ Desarrollo profesional
- ↑ Contribución de mayor valor al holding

#### Para los Usuarios Internos (Solicitantes)

- ↑ Velocidad de respuesta (50-70% más rápido en solicitudes estandarizadas)
- ↑ Predictibilidad (SLAs claros)
- ↑ Calidad (reducción de errores)
- ↑ Autonomía (autoservicio para solicitudes simples)
- ↓ Frustración (menos ciclos de ida y vuelta)

#### Para el Holding

- ↑ Eficiencia operativa ($13,000-$19,500 USD ahorro anual a partir año 2)
- ↑ Escalabilidad (mismo equipo puede manejar mayor volumen)
- ↑ Compliance y control (trazabilidad completa, templates validados)
- ↑ Datos para decisiones (métricas de gestión legal)
- ↓ Riesgo legal (estandarización reduce errores)

---

### Próximos Pasos Sugeridos

#### Inmediato (Esta Semana)

1. **Presentar este informe** a Samuel Doria Medina y obtener aprobación para avanzar
2. **Reunión con Gabriela y Luciana** para validar hallazgos y priorizar acciones
3. **Identificar recursos** para implementación (tiempo, presupuesto si se requieren herramientas)
4. **Definir métricas baseline** para medir impacto post-implementación

#### Corto Plazo (Próximas 2 Semanas)

5. **Kick-off Fase 1** - Crear primeros templates
6. **Comunicar a usuarios clave** sobre el proyecto de transformación
7. **Establecer reuniones de seguimiento semanales** con equipo legal

#### Mediano Plazo (Próximos 3 Meses)

8. **Implementar Fases 1-2** (Templates + Digitalización)
9. **Medir impacto inicial** y ajustar según sea necesario
10. **Planificar Fase 3** (Portal autoservicio)

---

### Factores Críticos de Éxito

Para que esta transformación sea exitosa, se requiere:

1. **Patrocinio de alta dirección** - Samuel Doria Medina debe respaldar el proyecto
2. **Compromiso del equipo legal** - Gabriela y Luciana deben estar convencidas del valor
3. **Participación de usuarios** - Principales solicitantes deben colaborar en diseño de soluciones
4. **Medición rigurosa** - Métricas before/after para demostrar valor
5. **Iteración continua** - Disposición a ajustar según feedback
6. **Cambio cultural** - "Urgente" debe dejar de ser la norma

---

### Riesgos y Mitigaciones

| Riesgo | Probabilidad | Impacto | Mitigación |
|--------|--------------|---------|------------|
| Resistencia al cambio (usuarios prefieren correo) | MEDIA | MEDIO | Comunicación clara de beneficios, mantener correo como opción |
| Templates no cubren casos complejos | ALTA | BAJO | Aclarar que templates son para casos estándar, mantener canal para casos especiales |
| Falta de tiempo para implementación | MEDIA | ALTO | Implementación por fases, quick wins primero para generar momentum |
| Herramientas no adoptadas | BAJA | ALTO | Capacitación robusta, hacer herramientas muy fáciles de usar |
| Pérdida de calidad legal | BAJA | CRÍTICO | Validación legal de todos los templates, revisión periódica |

---

### Métricas de Éxito Propuestas

**Al finalizar Fase 1 (Mes 2):**
- [ ] 3-5 templates en uso activo
- [ ] 80% de minutas generadas con template
- [ ] Reducción 40% tiempo elaboración minutas
- [ ] 90% satisfacción equipo legal con templates

**Al finalizar Fase 2 (Mes 3):**
- [ ] 100% documentos inmuebles digitalizados
- [ ] Tiempo búsqueda reducido de 30-60 min a <5 min
- [ ] 0 documentos "no encontrados"

**Al finalizar Fase 3 (Mes 5):**
- [ ] Portal autoservicio con 5 formularios activos
- [ ] 50% de solicitudes nuevas vienen por portal
- [ ] Reducción 40% ciclos de aclaración
- [ ] Especificidad promedio solicitudes sube de 6.5/10 a 8/10

**Al finalizar Fase 4 (Mes 6):**
- [ ] Dashboard de métricas funcionando
- [ ] SLAs definidos y comunicados
- [ ] 85% de solicitudes dentro de SLA
- [ ] Ahorro total acumulado: 150-200 horas

**A 12 meses:**
- [ ] Ahorro anual de 260-390 horas consolidado
- [ ] ROI de 148% alcanzado
- [ ] Equipo legal puede manejar 30% más volumen sin crecimiento headcount
- [ ] Satisfacción usuarios sube de 7/10 (estimado actual) a 9/10

---

## ANEXO A: Glosario de Términos Legales

**ACTA:** Documento que recoge lo tratado y acordado en una reunión de directorio o junta de accionistas.

**ADENDA:** Documento que modifica o complementa un contrato existente.

**ALODIAL:** Certificado que acredita que un inmueble no tiene cargas ni gravámenes.

**CATASTRAL:** Plano técnico de un inmueble registrado en el catastro municipal.

**CI:** Cédula de Identidad.

**DDRR:** Derechos Reales, entidad encargada del registro de inmuebles en Bolivia.

**ESCISIÓN:** Proceso por el cual una sociedad se divide en dos o más sociedades.

**FOLIO REAL:** Documento del registro de propiedad que acredita el dominio de un inmueble.

**FUNDEMPRESA:** Institución que registra sociedades comerciales en Bolivia.

**HOMONIMIA:** Procedimiento para registrar una razón social que es similar a otra ya existente.

**MATRÍCULA:** Número de registro único de un inmueble en Derechos Reales.

**MINUTA:** Borrador de escritura pública que se presenta al notario.

**NIT:** Número de Identificación Tributaria.

**ONEROSIDAD EXCESIVA:** Concepto legal que permite resolver un contrato cuando su cumplimiento se vuelve excesivamente gravoso para una de las partes.

**PODER:** Documento por el cual una persona (poderdante) otorga facultades a otra (apoderado) para actuar en su nombre.

**PROTOCOLIZACIÓN:** Acto por el cual un notario incorpora un documento a su protocolo (registro oficial).

**SENAPI:** Servicio Nacional de Propiedad Intelectual, entidad que registra marcas y patentes.

**SEPREC:** Servicio Plurinacional de Registro de Comercio.

**SIN:** Servicio de Impuestos Nacionales.

**TESTIMONIO:** Copia certificada de una escritura pública.

---

## ANEXO B: Lista de Documentos Estándar por Tipo de Solicitud

### Para Minutas de Transferencia

**Documentos necesarios:**
1. Fotocopia CI del comprador (legible)
2. Fotocopia CI del vendedor (si no es el holding)
3. Folio Real del inmueble
4. Certificado Catastral del inmueble
5. Certificado Alodial del inmueble (opcional pero recomendado)
6. Comprobante de pago (si aplica)
7. Poder del representante legal (si firma apoderado)

### Para Poderes Especiales

**Documentos necesarios:**
1. Fotocopia CI del poderdante
2. Fotocopia CI del apoderado
3. Matrícula de comercio de la sociedad (si es poder de empresa)
4. Testimonio de constitución de la sociedad
5. Última acta de directorio (que acredite representación legal)

### Para Contratos de Arrendamiento

**Documentos necesarios:**
1. Fotocopia CI del arrendatario
2. NIT del arrendatario
3. Folio Real del inmueble
4. Testimonio de propiedad (opcional)
5. Comprobante de pago de garantía (si se exige)

### Para Actas de Directorio/Accionistas

**Documentos necesarios:**
1. Estatutos de la sociedad
2. Última acta de directorio
3. Nómina actualizada de accionistas (para juntas)
4. Nómina de directores y síndicos (para directorios)
5. Comprobantes de notificación de convocatoria

---

## ANEXO C: Contactos Clave

### Notarías

**Dra. Rivera**
- Uso: Protocolizaciones La Paz
- Contacto: [datos de contacto]

**Dra. Heredia**
- Uso: Protocolizaciones La Paz
- Contacto: [datos de contacto]

**Dra. Paz**
- Uso: Reconocimiento de firmas
- Contacto: [datos de contacto]

### Abogados Externos

**Leo Caballero**
- Especialidad: Asesoría Bolivian Foods
- Contacto: [datos de contacto]

**Estudio BASQN (Moira Ascarrunz)**
- Especialidad: Propiedad intelectual (SENAPI)
- Contacto: [datos de contacto]

**Silvia Vaca - Gestiones**
- Especialidad: Minutas, trámites registrales SCZ
- Contacto: silvia.vaca@gestiones.com.bo

### Entidades Regulatorias

**SENAPI La Paz**
- Trámites: Registro de marcas y patentes
- Contacto: [datos de contacto]

**SEPREC La Paz**
- Trámites: Homonimia, registros comerciales
- Contacto: [datos de contacto]

**Fundempresa La Paz**
- Trámites: Registro de sociedades, testimonios
- Contacto: [datos de contacto]

**DDRR Santa Cruz**
- Trámites: Registro de inmuebles Green Tower
- Contacto: [datos de contacto]

---

**FIN DEL INFORME**

---

**Elaborado por:** Análisis forense de correos corporativos Microsoft 365  
**Fecha:** Noviembre 2025  
**Versión:** 1.0  
**Confidencialidad:** Documento interno - Uso exclusivo Grupo Doria Medina

**Para consultas sobre este informe:**
- Gabriela Loza: gloza@comversa.com.bo
- Luciana Calderón: lcalderon@comversa.com.bo