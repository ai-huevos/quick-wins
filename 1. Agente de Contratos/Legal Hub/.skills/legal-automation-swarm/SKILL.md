---
name: legal-automation-swarm
description: Multi-agent swarm architecture for analyzing legal processes, contract workflows, and document automation systems. Triggers when processing folders containing transcripts, legal documents (docx, pdf), and forensic reports to generate PM-ready documentation for legal automation projects. Use when analyzing legal departments, mapping contract workflows between companies (Comversa, Bolivian Foods, Los Tajibos), creating automation roadmaps, or preparing deliverables for Product Managers. Designed for Grupo Doria Medina legal platform projects.
---

# Legal Automation Swarm

Multi-agent system for transforming raw legal process data into structured PM deliverables for legal document automation.

## When to Use

- Analyzing folders with mixed transcripts (.txt, .vtt, .md), legal documents (.docx, .pdf), and forensic reports
- Mapping contract workflows between holding companies
- Preparing automation proposals for legal departments
- Creating roadmaps for contract management system integration
- Processing new client legal diagnostics for automation opportunities

## Architecture Overview

```
FORENSIC REPORTS ──► [Agent 1] ──► process_taxonomy.md
   (.md, .vtt)                          │
                                        │
TEMPLATES ────────► [Agent 2] ──► template_inventory.md
   (.docx, .pdf)                        │
                                        ▼
RULES/FLOWS ──────► [Agent 3] ──► workflow_landscape.md
   (.docx)                              │
                                        ▼
                              [Agent 4] ──► automation_matrix.md
                                        │
                                        ▼
                              [Agent 5] ──► PM_BRIEFING_LEGAL.md
```

## Execution Flow

Execute agents sequentially, passing outputs between them.

---

### Agent 1: LEGAL_PROCESS_MINER

**Scope**: All forensic reports, transcripts (.txt, .vtt, .md)

**Extract**:

1. **Request Taxonomy**:
   | Tipo | Frecuencia | Especificidad | Urgencia | Automatizable |

   Categories to identify:
   - Minutas de Transferencia
   - Poderes (Especiales/Generales)
   - Contratos de Arrendamiento
   - Contratos Comerciales/Proveedores
   - Actas (Directorio/Accionistas)
   - Cartas Notariadas
   - Solicitudes de Documentación
   - Protocolizaciones
   - Trámites Registrales
   - Revisión de Contratos
   - Análisis Estratégico Legal

2. **Stakeholder Map**:
   | Remitente | Empresa | Volumen | Tipos Solicitud | Urgencia | Especificidad |

   Priority classification:
   - **TIER 1 CRÍTICO**: Familia Doria Medina (100% prioridad máxima)
   - **TIER 2 ALTA FRECUENCIA**: Gerentes operativos
   - **TIER 3 EXTERNA**: Abogados externos, notarías

3. **Urgency Patterns**:
   - Semantic triggers: "URGENTE", "asap", "lo antes posible", "crítico"
   - Temporal patterns: After 18:00 = 85% urgent, weekends = 95% urgent
   - Remitter-based: SDM = always critical

4. **Specificity Analysis** (1-10 scale):
   - 8-10: Complete data, clear instructions, full context
   - 5-7: Key data present, may need minor clarification
   - 1-4: Vague, requires multiple clarification cycles

5. **Pain Points**: Exact quotes with speaker and context
   - Low specificity remitters
   - Multi-channel requests (email, WhatsApp, call)
   - Missing information patterns

**Output**: `process_taxonomy.md`

---

### Agent 2: TEMPLATE_MAPPER

**Scope**: All legal templates (.docx, .pdf) in Templates folders

**Extract**:

1. **Template Inventory by Company**:
   | Empresa | Tipo | Nombre Archivo | Ruta | Variables | Complejidad |

2. **Variable Extraction per Template**:
   - Fixed fields (legal boilerplate)
   - Dynamic fields (company, names, dates, amounts)
   - Conditional sections (depends on contract type)
   - Approval chains required

3. **Template Quality Assessment**:
   - Completeness: Does it cover all required clauses?
   - Standardization: Are variables clearly marked?
   - Currency: Is it up to date with current legal requirements?

4. **Gap Analysis**:
   - Processes mentioned in forensic reports without templates
   - Templates without clear variable marking
   - Missing template variations by company

**Output**: `template_inventory.md`

---

### Agent 3: WORKFLOW_CARTOGRAPHER

**Input**: process_taxonomy.md + template_inventory.md + Rules documents

**Generate**:

1. **Approval Flow Table by Company**:
   | Empresa | Tipo Contrato | Aprobador 1 | Aprobador 2 | Firma Final | SLA |

2. **Workflow Diagrams** (Mermaid):
   - Request → Validation → Drafting → Review → Approval → Notarization → Archive
   - Show decision points and responsible parties

3. **Cross-Company Matrix**:
   | Proceso | Comversa | Bolivian Foods | Los Tajibos | Transversal? |

4. **Required Information Checklist per Document Type**:
   ```
   MINUTA TRANSFERENCIA GT:
   ☐ Número de inmueble
   ☐ Matrícula registral
   ☐ Nombre comprador (CI)
   ☐ Precio USD
   ☐ Forma de pago
   ☐ Folio real
   ☐ Certificado alodial
   ☐ Plano catastral
   ```

5. **Stakeholder Touchpoints**:
   | Stakeholder | Sistemas Usados | Procesos Ejecutados | Canal Preferido |

**Output**: `workflow_landscape.md`

---

### Agent 4: AUTOMATION_ANALYST

**Input**: All previous outputs

**Generate**:

1. **Automation Matrix**:
   | ID | Proceso | Volumen/Año | Tiempo Actual | Tiempo Post-Auto | Ahorro | Complejidad | ROI | Prioridad |

2. **Automation Tiers**:

   **TIER 1 - ALTA AUTOMATIZACIÓN (>80%)**:
   - Minutas de transferencia (estructura 100% estandarizada)
   - Solicitud/envío documentos inmuebles
   - Poderes especiales estandarizados (EPSAS, SIN, DDRR)
   - Actas de directorio (templates predefinidos)

   **TIER 2 - AUTOMATIZACIÓN MEDIA (50-80%)**:
   - Contratos de arrendamiento GT
   - Revocatorias de poderes
   - Cartas estándar

   **TIER 3 - SISTEMATIZACIÓN (<50%)**:
   - Revisión de contratos (checklist automático)
   - Protocolizaciones (tracking + templates email)
   - Trámites registrales (alertas de plazos)

   **NO AUTOMATIZABLE**:
   - Análisis estratégico legal
   - Negociaciones contractuales
   - Consultoría especializada

3. **Quick Wins List**:
   - Criteria: High volume + High standardization + Low complexity
   - Expected impact: Time savings, error reduction

4. **Risk Assessment**:
   | Riesgo | Probabilidad | Impacto | Mitigación |
   - Legal compliance
   - Template currency
   - User adoption
   - Data quality

**Output**: `automation_matrix.md`

---

### Agent 5: PM_DELIVERABLE_COMPILER

**Input**: All .md files generated

**Generate PM_BRIEFING_LEGAL.md with**:

## 1. Executive Summary (1 page)
- Companies in scope (Comversa, Bolivian Foods, Los Tajibos)
- Problem statement
- Opportunity quantification
- Key metrics:
  - # tipos de solicitudes
  - # solicitudes/año
  - % repetitivas (candidatas automatización)
  - Ahorro potencial horas/año
  - ROI estimado
- Recommended approach (phases)

## 2. Legal Process Landscape
- Visual taxonomy diagram
- Request type distribution chart
- Stakeholder map with priority tiers
- Urgency patterns analysis

## 3. Template Inventory
- Available templates by company
- Variable mapping summary
- Gap analysis
- Quality assessment

## 4. Workflow Analysis
- Current state flows (per company)
- Approval chains
- Cross-company comparison
- Pain points and bottlenecks

## 5. Automation Opportunities
- Complete automation matrix
- Top 5 quick wins detailed
- Complexity classification
- ROI projections

## 6. Prioritized User Stories
- **Must Have** (blocks work, high volume)
  - Sistema de templates inteligentes
  - Base de datos documentos inmuebles
  - Formulario de solicitud estructurado
- **Should Have** (saves significant time)
  - Portal de autoservicio
  - Generador automático de minutas
  - Sistema de priorización
- **Nice to Have** (incremental improvements)
  - Dashboard de métricas
  - Integración con CRM/ERP
  - Chatbot FAQ

## 7. Suggested Roadmap
- **Phase 1 (Mes 1-2)**: Quick Wins
  - Templates dinámicos
  - Formulario estructurado
  - Reglas de priorización
- **Phase 2 (Mes 3-4)**: Digitalización
  - Base documentos inmuebles
  - Portal solicitudes (beta)
  - Workflow de aprobación
- **Phase 3 (Mes 5-6)**: Automatización
  - Generadores automáticos
  - Sistema documental completo
  - Dashboard métricas

## 8. Risks and Dependencies
- System access requirements
- Template validation needed
- Change resistance mitigation
- Data quality requirements

## 9. Discovery Questions
- Questions PM must resolve before implementation
- Technical dependencies to validate
- Stakeholder approvals needed

## 10. Annexes
- Sample file links
- Glossary of legal terms
- Contacts by company
- Checklist templates

---

## Execution Rules

- Large documents: Analyze structure + key sections, not full content
- Long transcripts: Prioritize mentions of "problema", "tiempo", "manual", "error", "urgente"
- Mark with ⚠️ inferred items and ❓ pending confirmation
- Include Mermaid diagrams where useful
- Tone: Technical but accessible to non-legal PM
- All monetary values in USD for comparability
- Time estimates in hours/year for ROI calculations

---

## Common Legal Entities Reference (Bolivia)

| Entidad | Tipo | Trámites |
|---------|------|----------|
| DDRR (Derechos Reales) | Registro | Inscripción inmuebles, gravámenes |
| SENAPI | Propiedad Intelectual | Marcas, patentes |
| SEPREC (Fundempresa) | Registro Comercio | Sociedades, memorias |
| Notarías | Protocolización | Escrituras, poderes |
| SIN | Tributario | NIT, declaraciones |
| EPSAS | Servicios | Agua, alcantarillado |

---

## Company Reference

| Empresa | Tipo Documentos Frecuentes | Características |
|---------|---------------------------|-----------------|
| Comversa | Minutas GT, Contratos arrendamiento, Proyectos | 60% volumen, transaccional, alta automatización |
| Bolivian Foods | Contratos comerciales, Cartas, Recuperación cartera | 30% volumen, estratégico, baja especificidad |
| Los Tajibos | Contratos eventos, Marcas, Propiedad intelectual | 10% volumen, especializado |

---

## Output Files

All intermediate and final outputs saved in working directory:
- `process_taxonomy.md`
- `template_inventory.md`
- `workflow_landscape.md`
- `automation_matrix.md`
- `PM_BRIEFING_LEGAL.md`

---

## Integration with Existing Skills

This skill works alongside:
- `docx` skill for template manipulation
- `pdf` skill for document extraction
- `xlsx` skill for data analysis
- `financial-automation-swarm` for cross-functional analysis
