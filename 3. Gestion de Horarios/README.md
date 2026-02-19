# 🗓️ Sistema de Gestión de Horarios - Grupo Doria Medina

Sistema automatizado de gestión y optimización de horarios laborales para **Bolivia Foods** (La Guardia) y **Hotel Los Tajibos**. Este proyecto busca reducir la carga administrativa manual de **+1,500 horas/año a menos de 100 horas/año** mediante automatización, validación legal y notificaciones inteligentes vía WhatsApp.

---

## 🚀 Visión General del Proyecto

El sistema aborda tres problemas críticos identificados en el **PM Briefing**:
1.  **Gestión Manual de Horarios:** 3-4 horas semanales por ubicación para crear horarios.
2.  **Validación de Nómina:** 4 días mensuales para comparar registros biométricos vs. horarios programados.
3.  **Cumplimiento Legal:** Riesgos de sanciones por incumplimiento de la Ley General del Trabajo en Bolivia (48h hombres, 40h mujeres).

### Objetivos Clave
- ✅ **Automatización de Notificaciones:** Envío de horarios y reportes de ausencia vía WhatsApp (Kapso).
- ✅ **Validación Legal:** Motor de reglas que garantiza el cumplimiento de la jornada laboral boliviana.
- ✅ **Optimización por Ocupación:** Cálculo automático de personal de limpieza basado en la ocupación de Opera.
- ✅ **Detección de Variaciones:** Identificación automática de llegadas tarde, salidas tempranas y ausencias.

---

## 🏗️ Arquitectura (Modular Monolith)

El sistema está migrando de scripts aislados ("Quick Wins") a una arquitectura de **Monolito Modular** robusta y lista para producción.

```text
app/
├── core/              # Lógica de negocio (Reglas legales, Optimización, Nómina)
├── connectors/        # Integraciones externas (WhatsApp, Opera, Salar)
├── api/               # Rutas FastAPI y Schemas
└── db/                # Modelos de base de datos (PostgreSQL/SQLite)

config/                # Configuración y variables de entorno
scripts/               # Scripts de transición y utilidades de automatización
tests/                 # Pruebas unitarias, de integración y simulaciones E2E
```

### Componentes Principales
- **LaborLawValidator:** Valida horarios contra límites legales (48h/40h).
- **HousekeepingOptimizer:** Calcula necesidades de personal basado en ocupación hotelera.
- **AttendanceVarianceChecker:** Compara el "Punch" biométrico vs el horario programado.
- **WhatsAppHandler:** Gestiona el estado de las conversaciones con el bot (Kapso API).

---

## 🗺️ Roadmap de Implementación

Basado en el **[PM_BRIEFING_FINAL.md](docs/project/PM_BRIEFING_FINAL.md)**:

### Fase 1: Quick Wins (Actual)
- Validación de cumplimiento legal en plantillas de Excel.
- Detección automática de variaciones de asistencia (>15 min).
- Estandarización de plantillas de demanda para restaurantes.

### Fase 2: Integraciones Core (En Progreso)
- Conectividad diaria con Opera (reemplazando el pull manual de los viernes).
- Flujo de auto-aprobación de excepciones (certificados médicos).
- Alertas de costos de insumos (SAP → Chef).

### Fase 3: AI Hub & Automatización Total
- Motor de optimización de horarios basado en IA.
- Puente directo entre Biométrico y Salar.
- Reducción de planificación manual a <30 min/semana.

---

## 🛠️ Guía de Desarrollo

### Requisitos Previos
- Python 3.10+
- Docker (opcional)
- `.env` configurado con `KAPSO_API_TOKEN`

### Comandos Rápidos
```bash
# Instalación de dependencias
pip install -r requirements.txt

# Iniciar servidor de desarrollo
python3 -m uvicorn app.main:app --reload

# Ejecutar pruebas
python3 -m pytest

# Simulación E2E de flujo de trabajo
python3 tests/e2e_simulation.py
```

### Scripts de Utilidad
Localizados en `/scripts`, permiten ejecutar tareas específicas de la Fase 1:
- `validate_schedule.py`: Valida un archivo Excel contra leyes laborales.
- `check_attendance_variance.py`: Compara horario vs. biométrico.
- `mock_opera_export.py`: Genera datos de prueba de ocupación.

---

## 🇪🇸 Estándares de Código (Spanish-First)
- **Idioma:** Todos los términos de negocio, comentarios y mensajes de error deben estar en **Español**.
- **Terminología:** No traducir términos del dominio (*horarios, nómina, colaboradores*).
- **Excel:** Las cabeceras de archivos procesados se esperan en español (LUNES, MARTES, etc.).

---

## 📋 Estado de Producción
Consulta el archivo **[REQUERIMIENTOS_PRODUCCION.md](docs/project/REQUERIMIENTOS_PRODUCCION.md)** para ver la lista de pendientes técnicos (Tokens, Accesos SQL, Rutas FTP) necesarios para el despliegue final.
