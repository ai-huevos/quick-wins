# Guía de Validación para el Cliente (Pre-SAP)

**Objetivo**: Confirmar que los datos "limpios" y la estructura del proyecto reflejan la realidad operativa antes de conectar SAP Business One.

---

## 1. Validación de Inventario (Bolivia Foods)
*Pida a Carla Flores que revise el archivo procesado.*

**Preguntas Clave:**
1.  **Diferencia de Idioma**: Notamos que el Kardex original exportado del sistema tiene columnas en portugués (`codartigo`, `datamov`). ¿Es esto normal en sus reportes crudos anteriores a la migración?
    *   *Razón*: El sistema de validación se ajustó para leer estos campos.
2.  **Unidades de Medida**: Hemos visto conversiones (ej. Libras a Kilos) en el archivo de Inventario. ¿Las cantidades en `qtdemov` ya son netas o requieren conversión?

## 2. Validación de Costos (Bolivia Foods)
*Pida a Carla o al equipo de Contabilidad.*

**Validación de Ejecución:**
1.  **Datos de Ventas**: El archivo `CV Ejecutado Octubre 2025.xlsx` contiene costos, pero no ventas de ese mes para calcular el ratio.
    *   *Solicitud*: "¿Podemos asumir que los montos en la columna `Venta` del archivo `1. Kardex...` son la fuente única de verdad para el denominador del Costo %?"?
2.  **Rubros**: Hemos mapeado "ACEITE LIQUIDO" como insumo clave. ¿Existen otros rubros críticos (Top 5) que debamos monitorear con prioridad?

## 3. Estructura del Proyecto (Entregable TI)
*Para el equipo técnico interno.*

**Confirmación de Arquitectura:**
1.  Se ha implementado una estructura "**Finance Hub**" en Python estándar.
2.  Todos los archivos viejos de Excel se han movido a `data/raw/`. ¿Existe algún proceso automático que siga buscando los archivos en la raíz antigua?

---

## Próximos Pasos (Inmediatos)
Una vez validados estos puntos con un "SÍ/NO" rápido:
1.  Ingresaremos las credenciales de SAP B1.
2.  Ejecutaremos el "Discovery Bot" para mapear la API real.
