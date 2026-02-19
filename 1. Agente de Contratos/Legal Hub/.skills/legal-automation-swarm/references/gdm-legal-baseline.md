# Grupo Doria Medina - Legal Baseline Reference

Extracted from forensic analysis (Nov 2025). Use as context for automation analysis.

---

## Key Metrics

| Metric | Value |
|--------|-------|
| Total requests/year | 400-500 |
| Repetitive (automatable) | 70-80% |
| High-value (non-automatable) | 20-25% |
| Potential savings | 150-250 hrs/year |
| ROI Phase 1 | 148% in 6 months |

---

## Request Distribution by Company

| Company | Volume | % | Characteristics |
|---------|--------|---|-----------------|
| Comversa | 240-300 | 60% | Transactional, high automation |
| Bolivian Foods | 120-150 | 30% | Strategic, complex, low specificity |
| Los Tajibos | 40-50 | 10% | Specialized (IP, events) |

---

## Request Types Ranked by Automation Potential

### TIER 1: HIGH (⭐⭐⭐⭐⭐)
1. **Minutas Transferencia GT** - 30-40/yr, 2-3h each → 15-30min
2. **Solicitud Documentos Inmuebles** - 50-60/yr, 30-60min each → 5min
3. **Poderes Especiales EPSAS/SIN** - 25-30/yr, 1-2h each → 15-30min

### TIER 2: MEDIUM (⭐⭐⭐⭐)
4. Contratos Arrendamiento GT - 20-25/yr
5. Revocatorias de Poderes - 15-20/yr
6. Envío Copias/Testimonios

### TIER 3: SYSTEMATIZE (⭐⭐⭐)
7. Actas Directorio/Accionistas - Templates library
8. Protocolizaciones - Checklist + tracking

### NOT AUTOMATABLE (❌)
- Análisis estratégico legal
- Revisión contratos terceros
- Consultoría especializada
- Negociaciones contractuales

---

## Critical Stakeholders

### TIER 1: MÁXIMA PRIORIDAD
| Remitente | Urgencia | Especificidad | Respuesta |
|-----------|----------|---------------|-----------|
| Samuel Doria Medina | 100% CRÍTICA | 4/10 | MISMO DÍA |
| Fabián Doria Medina | 80% ALTA | 7/10 | 24h |

### TIER 2: ALTA FRECUENCIA
| Remitente | Empresa | Volumen | Especificidad |
|-----------|---------|---------|---------------|
| Patricia Urdininea | Bolivian Foods | 60-80/yr | 5/10 ⚠️ |
| Ezequiel Escobar | Comversa | 50-70/yr | 8/10 ✅ |
| Camila Roca | Comversa | 30-40/yr | 7/10 |
| Gonzalo Belaunde | Comversa | 25-35/yr | 6/10 |
| Silvia Vaca | Externa | 40-50/yr | 9/10 ✅ |

---

## Urgency Detection Rules

| Trigger | Urgency Level | Response SLA |
|---------|---------------|--------------|
| Remitente = SDM | CRÍTICA | Mismo día |
| "URGENTE" (mayúsculas) | CRÍTICA | <24h |
| Flag alta importancia | ALTA | 24-48h |
| Después 18:00 | 85% urgente | <24h |
| Fin de semana | 95% urgente | Inmediato |
| Sin indicadores | MEDIA | 3-5 días |

---

## Specificity Issues (Action Required)

| Problem | Remitters Affected | Solution |
|---------|-------------------|----------|
| Falta objetivo revisión | Patricia U., Pavel A. | Formulario estructurado |
| Datos incompletos | Múltiples | Checklist obligatorio |
| Contexto asumido | Alta dirección | Workflow de validación |
| Multi-canal | Todos | Centralizar en portal |

---

## Required Variables by Document Type

### Minuta Transferencia GT
- [ ] Número inmueble (oficina/parqueo/local)
- [ ] Matrícula registral
- [ ] Nombre completo comprador
- [ ] CI comprador
- [ ] Precio USD
- [ ] Forma de pago
- [ ] Fecha firma
- [ ] Folio real
- [ ] Certificado alodial
- [ ] Plano catastral

### Poder Especial
- [ ] Tipo (EPSAS/SIN/DDRR/Otro)
- [ ] Poderdante (empresa/persona)
- [ ] Apoderado (nombre, CI)
- [ ] Objeto del poder
- [ ] Facultades específicas
- [ ] Plazo (definido/indefinido)

### Contrato Arrendamiento GT
- [ ] Datos arrendatario (nombre, CI, NIT)
- [ ] Número inmueble
- [ ] Precio alquiler mensual
- [ ] Plazo contrato
- [ ] Fecha inicio
- [ ] Condiciones especiales
- [ ] Parqueos incluidos

---

## ROI Summary Phase 1

| Proceso | Inversión | Ahorro Anual | ROI | Payback |
|---------|-----------|--------------|-----|---------|
| Minutas transferencia | 40h | 50-110h | 225% | 2-3 sem |
| Docs inmuebles | 60h | 20-55h | 75% | 2-3 meses |
| Poderes especiales | 30h | 20-55h | 133% | 1-2 meses |
| **TOTAL** | **130h** | **90-220h** | **148%** | **2-3 meses** |

---

## Legal Team Structure

| Person | Role | Focus Areas |
|--------|------|-------------|
| Gabriela Loza | Senior Attorney | Strategic, supervision, SDM contact |
| Luciana Calderón | Junior Attorney | Execution, drafting, coordination |

**Current Bottleneck**: Gabriela reviews ALL documents, including repetitive ones. Automation would free strategic capacity.
