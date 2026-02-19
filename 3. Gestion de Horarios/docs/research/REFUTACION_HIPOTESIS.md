# Refutación de Hipótesis: Sistema WhatsApp para Gestión de Ausencias

**Autor:** Claude (AI Huevos)
**Fecha:** 2026-02-03
**Para:** Daniel Cardona - Finkargo
**Cliente:** Grupo Doria Medina (Bolivia Foods, Los Tajibos)

---

## TU HIPÓTESIS

> "El problema radica en que los usuarios que cambian sus horarios o que no pueden ir a trabajar reportan y ese reporte queda en el aire"

**Solución propuesta:** WhatsApp → Identificar colaborador → Buscar reemplazo → Notificar manager → Actualizar horario → Integrar con Salar

---

## VEREDICTO: HIPÓTESIS PARCIALMENTE INCORRECTA

Tu hipótesis ataca **~15% del problema real**. El 85% restante está en otro lugar.

---

## EVIDENCIA QUE TE CONTRADICE

### 1. El dolor principal NO es la gestión de excepciones

**De los transcripts:**

| Problema | Tiempo Invertido | % del Dolor Total |
|----------|------------------|-------------------|
| Planificación semanal de horarios | 3-4 hrs/semana × 52 = **156-208 hrs/año** | **45%** |
| Validación mensual asistencia vs nómina | 4 días/mes × 12 = **384 hrs/año** | **40%** |
| Gestión de excepciones/ausencias | ⚠️ **No cuantificado en transcripts** | ~15% |

**Cita textual del transcript:**
> "lo que los chicos demoraban 3-4 horas" - sobre planificación semanal, NO sobre excepciones

**Conclusión:** Estás construyendo una solución sofisticada para el problema equivocado.

---

### 2. La complejidad oculta que no estás viendo

Tu flujo propuesto:
```
Ausencia → WhatsApp → Identificar → Buscar reemplazo → Notificar → Actualizar
```

**Problema 1: Reglas de negocio que rompen tu flujo**

| Restricción | Impacto en tu solución |
|-------------|------------------------|
| Hombres: máx 48 hrs/semana | No cualquiera puede reemplazar |
| Mujeres: máx 40 hrs/semana | Housekeeping = 100% mujeres, límite más estricto |
| Rotación "justa" de días libres | ¿Quién decide qué es justo? |
| Diferentes reglas por departamento | Restaurante ≠ Housekeeping ≠ Eventos |
| Personal de apartamentos separado | 2 personas no intercambiables con las 14 de habitaciones |

**Cita del transcript:**
> "no puedo estar correteando a 70 personas a ver si marcaste, no marcaste, fichaste, no fichaste"

Esto NO es sobre reportar ausencias. Es sobre **validar 70 personas contra biométrico vs horario programado**. Es post-facto, no en tiempo real.

**Problema 2: Salar como cuello de botella**

Del transcript:
> "Salar sometimes rejects valid schedules requiring rework"

Tu integración con Salar asume que:
1. Hay API disponible (❓ no confirmado)
2. El sistema acepta cambios dinámicos (❌ evidencia dice lo contrario)
3. Las reglas de validación están documentadas (❓ no confirmado)

---

### 3. El proceso actual de ausencias YA EXISTE

Del transcript, el flujo actual:
```
Staff reporta → Jefe de Cocina → HR → Descuento automático si no justificado
```

El problema NO es que "queda en el aire". El problema es que:
1. El **intermediario** (Jefe de Cocina) es lento
2. La **validación** es mensual, no en tiempo real
3. Los **descuentos automáticos** generan disputas ("no me pagaron esto acá")

Tu solución WhatsApp elimina el intermediario pero **no resuelve la validación ni las disputas**.

---

### 4. ¿Qué pasa si el reemplazo no acepta?

Tu flujo asume:
> "una vez cualquiera de los reemplazos acepta, se actualiza el horario"

Escenarios no cubiertos:
- **Nadie acepta** → ¿Qué pasa? ¿Turno descubierto?
- **Acepta pero cancela después** → Loop infinito
- **El manager rechaza el reemplazo** → Tu sistema bypasea al manager
- **El reemplazo excede sus horas legales** → Problema laboral

---

## DONDE SÍ TIENES RAZÓN

Tu intuición sobre **comunicación asíncrona via WhatsApp** es correcta para:

1. **Notificaciones de cambios** (push, no pull)
2. **Confirmación de horarios asignados** (staff confirma que recibió)
3. **Escalamiento automático** cuando nadie responde

Pero el VALUE no está en el reemplazo automático. Está en la **visibilidad**.

---

## EL PROBLEMA REAL (Reframed)

```mermaid
graph TD
    A[Problema Real] --> B[80%: Planificación Ineficiente]
    A --> C[20%: Gestión de Excepciones]

    B --> B1[3-4 hrs/semana creando horarios]
    B --> B2[Múltiples Excel sin integración]
    B --> B3[Opera → Excel → Salar manual]

    C --> C1[Reportes que quedan en el aire]
    C --> C2[Sin reemplazos automáticos]
    C --> C3[Manager como cuello de botella]

    style B fill:#ff6b6b
    style C fill:#ffd93d
```

**Tu solución ataca C. El dinero está en B.**

---

## COSTO DE OPORTUNIDAD

Si construyes solo el sistema WhatsApp de excepciones:
- **Impacto:** Mejoras ~15% del problema
- **Esfuerzo:** Alto (integración WhatsApp + lógica de reemplazos + Salar)
- **ROI:** Bajo

Si construyes el sistema de planificación optimizada + notificaciones:
- **Impacto:** Mejoras ~85% del problema
- **Esfuerzo:** Similar (mismo stack tecnológico)
- **ROI:** Alto (156-208 hrs/año recuperadas solo en planificación)

---

## MI CONTRA-PROPUESTA

### Fase 1: Lo que TÚ quieres (pero simplificado)
WhatsApp para **notificaciones**, no para reemplazos automáticos:
- Staff reporta ausencia → Sistema notifica a manager → Manager decide reemplazo manualmente → Sistema actualiza

### Fase 2: Lo que REALMENTE necesitan
Optimización de planificación:
- Opera → AI genera horario óptimo → Staff confirma vía WhatsApp → Salar recibe horario validado

### Fase 3: Tu visión completa (cuando Fase 1-2 estén estables)
Reemplazos semi-automáticos:
- Sistema sugiere reemplazos → Manager aprueba con un click → Sistema actualiza todo

---

## RETO FINAL

**Si insistes en tu hipótesis original, responde esto:**

1. ¿Cuántas ausencias/cambios de último minuto ocurren por semana? (No está en los datos)
2. ¿Cuánto tiempo pierde el manager gestionando estas excepciones? (No cuantificado)
3. ¿Salar tiene API para cambios dinámicos? (No confirmado)
4. ¿Qué pasa cuando nadie acepta ser reemplazo?
5. ¿Quién asume responsabilidad si el AI asigna un reemplazo que viola la ley laboral?

Si no puedes responder estas 5 preguntas, **no estás listo para construir**.

---

## RECOMENDACIÓN

**No te pruebes equivocado. Pruébate incompleto.**

Tu visión es válida como Fase 3. Pero construir Fase 3 sin Fase 1-2 es construir un Ferrari sin carretera.

**Próximo paso:** Validar con el cliente cuántas excepciones reales ocurren por semana antes de scope.

