# EXCEL INVENTORY - Hub Automatización Financiera GDM

## Resumen Ejecutivo

- **Total archivos analizados**: 45
- **Bolivia Foods**: 5 archivos
- **Los Tajibos**: 40 archivos
- **Período de datos**: Octubre-Noviembre 2025 (con histórico 2018-2024)
- **Sistemas identificados**: 6

## Inventario por Empresa

### Bolivia Foods

| Archivo | Hojas | Sistema | Descripción |
|---------|-------|--------|-------------|
| 2. Kardex Octubre 2025.xlsx | 5 | Kardex | REV, kardex MOV, MERMA, +2 |
| 4. Verificacion mensual al Costo.xlsx | 1 | Consolidado | 2025 |
| 5. CV Ejecutado Octubre 2025.xlsx | 5 | Consolidado | CPP, USO BK, CPP SW, +2 |
| Inventario Finale Octubre 2025 (Ballivian).xlsx | 1 | Kardex | ballivian |
| PROVEEDORES Y DETALLE HISTORICO DE PRODUCTOS COMPRADOS GESTIÓN 2024 - 2025.xlsx | 1 | Consolidado | Compras 2024-2025 |

### Los Tajibos - Reportes por Negocio (SAP)

| Archivo | Hojas | Sistema | Período |
|---------|-------|--------|---------|
| 2025-BAR CIELO SCZ.xlsx | 5 | Consolidado | 2024-2025 |
| 2025-CALIENTE.xlsx | 5 | SAP | 2023E-2025 |
| 2025-CCC.xlsx | 5 | SAP | 2018-2025 |
| 2025-CIELO BAR LP.xlsx | 5 | SAP | 2023-2025 |
| 2025-CLUB SPA.xlsx | 5 | SAP | 2018-2025 |
| 2025-ECKO.xlsx | 5 | SAP | 2023E-2025 |
| 2025-GG GOP ADM.xlsx | 5 | SAP | 2018-2025 |
| 2025-HABITACIONES.xlsx | 5 | SAP | 2019-2025 |
| 2025-IT_.xlsx | 5 | SAP | 2018-2025 |
| 2025-JARDIN_DE_ASIA.xlsx | 5 | SAP | 2018-2025 |
| 2025-LA SUISSE.xlsx | 5 | SAP | 2021-2025 |
| 2025-LA TERRAZA.xlsx | 5 | SAP | 2018-2025 |
| 2025-LAVANDERIA.xlsx | 5 | SAP | 2018-2025 |
| 2025-LIMPIEZA.xlsx | 5 | Consolidado | 2024E-2025 |
| 2025-MANTENIMIENTO.xlsx | 5 | SAP | 2018-2025 |
| 2025-MARKETING Y VENTAS.xlsx | 5 | SAP | 2018-2025 |
| 2025-NAZCA.xlsx | 5 | SAP | 2023-2025 |
| 2025-NINA.xlsx | 5 | SAP | 2023E-2025 |
| 2025-RECURSOS HUMANOS.xlsx | 5 | SAP | 2018-2025 |
| 2025-SEGURIDAD.xlsx | 5 | SAP | 2018-2025 |
| 2025-SERVICIOS GT.xlsx | 5 | Consolidado | 2025 |

### Los Tajibos - Reportes de Sistemas y Conciliaciones

| Archivo | Hojas | Sistema | Descripción |
|---------|-------|--------|-------------|
| Reporte Opera D110 Nov25.xlsx | 1 | Opera | Ventas hoteleras/turísticas Noviembre |
| Rep. Satcom Nov25.xlsx | 1 | Satcom/Micros | POS Restaurantes Noviembre |
| SIAT archivoVentas Nov25.xlsx | 1 | SIAT | Archivo fiscal Noviembre |
| xls3. Conciliacion Opera.xlsx | 5 | Opera | Validación Opera vs sistemas |
| xls2. Reporte RB003 - Satcom.xlsx | 1 | Satcom/Micros | RB003 Satcom |
| xls5. Conciliacion Micros-Simphony.xlsx | 5 | Satcom/Micros | Conciliación Micros-Simphony |
| xls6. Reporte de Ventas SIAT.xlsx | 1 | SIAT | Archivo SIAT Octubre |
| xls7. Revision Satcom Vs. SIAT.xlsx | 5 | Satcom/Micros | Validación cruzada Satcom-SIAT |
| xls10. Conciliacion de Anuladas.xlsx | 2 | SIAT | Facturas anuladas consolidadas |
| 1.- REVISION DE FACT HOTELERAS Y TURISTICA DESDE OPERA CON MYSATCOM | 5 | Opera | Opera vs Satcom 31.10-03.11 |
| 1.- REVISION DE FACT. DUPLICADAS EN LIBRO DE VENTAS | 5 | Consolidado | Duplicados LV 31.10-03.11 |
| 2. Revision SATCOM 01.11-09.11.xlsx | 5 | Satcom/Micros | Códigos Satcom 01-09 Noviembre |
| 2. Revision SIAT 01.11-09.11.xlsx | 4 | Satcom/Micros | Validación SIAT 01-09 Noviembre |
| Reporte Restaurantes Nov25.xlsx | 5 | Consolidado | Consolidado restaurantes |
| xls4. Reportes Ventas Octubre 2025.xlsx | 5 | Consolidado | Ventas La Suisse, Cielo LP, La Terraza |
| xls8. Reporte facturas Anuladas.xlsx | 1 | Consolidado | Facturas anuladas |

### Los Tajibos - Reportes Auxiliares

| Archivo | Hojas | Sistema | Descripción |
|---------|-------|--------|-------------|
| Antigüedad de saldos de proveedores Bruto.xlsx | 1 | Consolidado | Análisis de deuda a proveedores |
| Libro mayor 11.xlsx | 1 | Consolidado | Mayor contable |
| Rep. Ppresentado a GG.xlsx | 1 | Consolidado | Reporte a Gerencia General |

## Sistemas y Fuentes de Datos

### Mapeo de Sistemas Identificados

- **Opera (3 archivos)**
  - Sistema PMS hotelero (Property Management System)
  - Fuente de: Ventas hoteleras, turísticas, datos de huéspedes
  - Archivos: Reporte Opera D110, Conciliación Opera, Revisión Opera vs Satcom

- **Satcom/Micros (6 archivos)**
  - Sistema de punto de venta (POS) para restaurantes
  - Fuente de: Ventas de alimentos/bebidas, transacciones de servicios
  - Archivos: Rep. RB003, Revisiones Satcom, Conciliaciones Micros-Simphony

- **SIAT (3 archivos)**
  - Sistema de Impuestos Integrados (SIAT - Bolivia)
  - Fuente de: Validación fiscal, archivo de facturas
  - Archivos: Archivo ventas SIAT, Reporte SIAT, Conciliación anuladas

- **SAP (18 archivos)**
  - Sistema de planificación empresarial (costeo, nómina)
  - Fuente de: Análisis de costos por negocio, presupuestos, estructuras de costos
  - Archivos: Todos los reportes por negocio (2025-XXXXX.xlsx)

- **Kardex (2 archivos - Bolivia Foods)**
  - Sistema de gestión de inventarios
  - Fuente de: Movimientos de almacén, mermas, refacciones
  - Archivos: Kardex Octubre 2025, Inventario Final Ballivian

- **Consolidado/Personalizado (10 archivos)**
  - Reportes ad-hoc y consolidaciones manuales
  - Fuente: Múltiples sistemas integrados manualmente
  - Archivos: Verificaciones, conciliaciones, reportes gerenciales

## Relaciones y Dependencias Detectadas

### Flujo de Datos: Los Tajibos (Ventas)

```
Opera (D110)                    Satcom (POS)
  ↓                                ↓
  └────→ Conciliación Opera ←─────┘
         └→ Revisión Opera vs Satcom → SIAT
                                       ↓
                              Validación fiscal
                                       ↓
                              Reporte SIAT Ventas
```

**Sistemas relacionados:**
- Opera y Satcom generan datos de ventas paralelos
- 8 archivos de conciliación/revisión indicando frecuentes desajustes
- SIAT valida y formaliza las transacciones

### Flujo de Datos: Bolivia Foods (Costos)

```
Compras (Proveedores)
  ↓
Kardex (Movimientos)
  ├→ Revesamble (REV)
  ├→ Merma
  └→ Inventario Final
       ↓
  Costo de Venta (CV)
       ↓
  Verificación Mensual
```

**Sistemas relacionados:**
- Kardex es fuente principal de datos de inventario
- CV Ejecutado consolida costos de múltiples fuentes
- Verificación mensual valida integridad

### Consolidaciones Detectadas

**Por negocio (21 archivos):**
- Estructura estándar: SAP-Nómina + histórico años anteriores
- Algunos contienen datos de Satcom (BAR CIELO, LIMPIEZA, SERVICIOS GT)
- Período mixto: años 2018-2025 sin clara segregación

**Conciliaciones (8 archivos):**
- Opera vs Satcom vs SIAT: 4 archivos
- Micros-Simphony: 1 archivo
- Anuladas: 1 archivo
- Duplicados libro ventas: 1 archivo
- Revisión general: 1 archivo

**Reportes consolidados (7 archivos):**
- Libro mayor, antigüedad de proveedores, reportes a GG
- Datos contables integrados de múltiples fuentes

## Problemas de Calidad Identificados

### Bolivia Foods

1. **Archivos de Kardex con hojas adicionales sin documentación**
   - Hojas REV, MERMA, REFRIGERIO sin clara explicación de contenido
   - Riesgo: Confusión en interpretación de datos

2. **Inventario final aislado**
   - Archivo "Ballivian" en formato separado
   - Falta reconciliación con Kardex oficial
   - Riesgo: Divergencia entre inventarios

3. **CV Ejecutado con estructura compleja**
   - Múltiples hojas (CPP, USO BK, CPP SW, CV BK 2025)
   - Sin documentación de transformaciones de datos
   - Riesgo: Imposibilidad de auditar cálculos

4. **Período limitado**
   - Solo Octubre 2025 disponible
   - Falta histórico para análisis de tendencias
   - Riesgo: Análisis incompleto

5. **Proveedores histórico sin integración**
   - Datos 2024-2025 en archivo separado
   - No reconcilia con Kardex ni CV
   - Riesgo: Análisis fragmentado de costos

### Los Tajibos

1. **Duplicación extrema de sistemas**
   - Opera, Satcom y SIAT generan datos en paralelo
   - 8 archivos de conciliación = síntoma de desajustes crónicos
   - Riesgo: Imposibilidad de identificar fuente de verdad

2. **Inconsistencia severa de períodos**
   - Reportes 2025-XXXXX contienen datos 2018-2024
   - Sin clara segregación de histórico vs actual
   - Riesgo: Análisis de tendencias distorsionado

3. **Datos redundantes y dinámicos**
   - Presencia de hojas dinámicas (_xlnm._FilterDatabase, microsoft.com:RD)
   - Reportes por negocio tienen estructuras variables
   - Riesgo: Inconsistencia de datos entre análisis

4. **Conciliaciones crónicas múltiples**
   - 8 archivos de validación cruzada entre sistemas
   - Indica desajustes continuos en transacciones
   - Riesgo: Integridad de datos comprometida

5. **Facturas anuladas separadas del flujo**
   - Reporte aislado sin integración con sistemas origen
   - Conciliación de anuladas en archivo diferente
   - Riesgo: Incompletitud de registros fiscales

6. **Estructura heterogénea de reportes por negocio**
   - Algunos archivos SAP-Nom pero contienen datos Satcom
   - Nombres de negocio inconsistentes entre reportes
   - Riesgo: Imposibilidad de consolidación automática

7. **Validación de proveedores fragmentada**
   - Antigüedad de saldos aislada
   - No reconcilia con libro mayor ni compras
   - Riesgo: Análisis incompleto de pasivos

8. **Sin versionamiento ni trazabilidad**
   - Archivos sin fecha de actualización clara
   - Imposible identificar si datos son actuales o históricos
   - Riesgo: Decisiones basadas en datos obsoletos

## Análisis de Integridad

### Campos Comunes Detectados

**Entre Bolivia Foods:**
- `Fecha`, `Descripción` → Identificación de transacción
- `Cantidad`, `Precio Unitario`, `Valor` → Datos contables
- `Concepto`, `Código` → Clasificación

**Entre Los Tajibos (sistemas):**
- `Factura/Folio`, `Fecha` → Identificación de venta
- `Monto`, `Impuesto`, `Total` → Desglose fiscal
- `Vendedor/Negocio` → Segregación de ingresos

**Entre archivos de reconciliación:**
- `ID Transacción`, `Sistema Origen`, `Monto` → Validación
- `Estado` → Indicador de concordancia
- `Diferencia` → Variancia identificada

### Tipos de Datos Detectados

**Excel Types:**
- `Numérico`: Montos, cantidades, tasas
- `Texto`: Descripciones, códigos, nombres
- `Fecha`: Transacciones, períodos
- `Booleano`: Flags de estado, validación
- `Fórmula`: Cálculos derivados (riesgo de pérdida en exportación)

**Riesgos identificados:**
- Fórmulas sin copia de valores → Dependencias ocultas
- Textos con espacios inconsistentes → Problemas de búsqueda
- Fechas en formato texto → Imposible ordenar
- Montos en formato texto → Problemas de suma

## Recomendaciones

### Corto Plazo (1-2 semanas)

1. **Documentación urgente de estructura**
   - Crear diccionario de datos para cada archivo
   - Explicar propósito de hojas adicionales (REV, MERMA, etc.)
   - Documento: "Estructura_Archivos_Costos.xlsx"

2. **Establecer fuente de verdad para sistemas**
   - Definir cuál es la fuente oficial (Opera, Satcom o SIAT)
   - Crear mapeo de relaciones (Opera ↔ Satcom ↔ SIAT)
   - Documento: "Matriz_Sistemas_Relaciones.xlsx"

3. **Segregar histórico de actual**
   - Mover datos 2018-2024 a carpeta "Histórico"
   - Mantener solo 2025 en reportes activos
   - Aplicar a Bolivia Foods y Los Tajibos

4. **Validar integridad crítica**
   - Verificar que Kardex (BF) = Inventario Final (BF)
   - Verificar que Opera + Satcom = SIAT (LT)
   - Documento: "Validaciones_Críticas_Mes.xlsx"

### Mediano Plazo (1-2 meses)

1. **Centralizar Kardex Bolivia Foods**
   - Combinar Kardex oficial + Ballivian en un solo archivo
   - Crear hojas clara (Movimientos, Mermas, Validación)
   - Automatizar reconciliación de saldos

2. **Automatizar conciliaciones Los Tajibos**
   - Crear macro/script que compare Opera vs Satcom diariamente
   - Generar reporte de diferencias automático
   - Reducir de 8 archivos manuales a 1 automático

3. **Consolidar reportes por negocio**
   - Crear estructura estándar: SAP-Nom + Presupuesto + Cierre
   - Eliminar hojas dinámicas (usar valores fijos)
   - Aplicar a los 21 reportes por negocio

4. **Implementar versionamiento**
   - Nombrar archivos con fecha: "Reportes_LT_2025_11_15.xlsx"
   - Mantener histórico mensual en carpeta "Archivos_Historicos"
   - Crear control de cambios por archivo

### Largo Plazo (3-6 meses)

1. **Migración a base de datos**
   - Evaluar DataBase (SQL Server, PostgreSQL) vs BI Tool (Power BI, Tableau)
   - Crear modelo de datos unificado
   - Implementar en fases (primero LT ventas, luego BF costos)

2. **Integración de sistemas fuente**
   - Implementar API con Opera para descargas automáticas
   - Integrar Satcom via API o SFTP
   - Eliminar descargas manuales

3. **Auditoría histórica completa**
   - Validar integridad de datos 2018-2024
   - Identificar y corregir discrepancias conocidas
   - Crear base limpia para análisis histórico

4. **Governance y control**
   - Designar propietario de datos por empresa (BF, LT)
   - Crear SLA de actualización de archivos
   - Implementar firmas digitales/control de acceso

## Matriz de Contacto

**Análisis completado:** 2025-11-15
**Archivos analizados:** 45 Excel files
**Directorio:** `/sessions/epic-quirky-galileo/mnt/facturacion_siat/4. Gestión de Costos/`
**Período de datos:** Octubre-Noviembre 2025 (con histórico 2018-2024)

---

*Este inventario fue generado mediante análisis automático de metadatos de archivos. Requiere validación manual de contenido específico para asegurar precisión.*
