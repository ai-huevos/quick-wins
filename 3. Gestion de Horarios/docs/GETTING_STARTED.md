# Guía paso a paso — Probar el repositorio

Sistema de Gestión de Horarios (Grupo Doria Medina). Sigue estos pasos para configurar, ejecutar y probar el proyecto.

---

## 1. Requisitos

- **Python 3.9+**
- **Poetry** (recomendado) o `pip` para dependencias

---

## 2. Clonar y entrar al proyecto

```bash
cd "/Users/tatooine/Documents/Development/Comversa/Quick Wins/3. Gestion de Horarios"
```

---

## 3. Crear entorno e instalar dependencias

**Con Poetry:**

```bash
poetry install
poetry shell   # activa el entorno
```

**Con pip/venv (recomendado si no tienes Poetry):**

```bash
# Crear entorno virtual
python3 -m venv .venv
source .venv/bin/activate   # en Windows: .venv\Scripts\activate

# Instalar dependencias (producción + desarrollo)
pip install -r requirements-dev.txt

# O solo producción:
# pip install -r requirements.txt
```

---

## 4. Variables de entorno (opcional para empezar)

Para la API y WhatsApp (Kapso) puedes crear un `.env` en la raíz:

```bash
# .env
ENVIRONMENT=development
KAPSO_API_TOKEN=your_token_here
KAPSO_API_URL=https://api.kapso.io/v1
```

Sin `.env` la app arranca igual; las integraciones externas quedarán sin token.

---

## 5. Verificar que todo está bien

```bash
# Comprobar estructura de módulos
python3 tests/verify_structure.py

# Ejecutar tests
python3 -m pytest
```

---

## 6. Arrancar la API

```bash
python3 -m uvicorn app.main:app --reload --port 8000
```

En otro terminal (o en el navegador):

- **Raíz:** http://localhost:8000/  
- **Health:** http://localhost:8000/health  

Deberías ver el mensaje de bienvenida y `{"status": "ok"}`.

---

## 7. Probar scripts con datos del repo

**Nota:** Los scripts generan reportes y archivos en la carpeta `output/`. Esta carpeta está en `.gitignore` y no se versiona.

### 7.1 Validar horarios (ley laboral, máx 48 h/semana)

Usa un Excel de horarios que tenga filas con días (LUNES, MARTES, etc.):

```bash
python3 scripts/validate_schedule.py "data/bolivian_foods/HORARIOS BK CONSOLIDADO SCZ dpr.xlsx"
```

O con datos de Los Tajibos:

```bash
python3 scripts/validate_schedule.py "data/los_tajibos/Horarios Housekeeping y mantenimiento/HORARIOS JUNIO HK.xlsx"
```

### 7.2 Inspeccionar un Excel

Para ver estructura y hojas:

```bash
python3 scripts/inspect_excel.py "data/bolivian_foods/HORARIOS BK CONSOLIDADO SCZ dpr.xlsx"
```

### 7.3 Peek de filas

Ver filas concretas (ej. 0–15):

```bash
python3 scripts/peek_excel.py "data/bolivian_foods/HORARIOS BK CONSOLIDADO SCZ dpr.xlsx" 0 15
```

### 7.4 Variación de asistencia (nómina)

Un solo archivo de seguimiento de asistencia:

```bash
python3 scripts/check_attendance_variance.py "data/bolivian_foods/Escenario BK La Guardia/SeguimientoAsistencia - 2025 - 11 La Guardia.xlsx"
```

### 7.5 Generar horario optimizado (Housekeeping)

Necesitas:

1. Export Opera (habitaciones/dirty)  
2. Archivo de personal (staff)

**Opción A — Con mocks generados en el repo:**

```bash
# Crear datos de prueba Opera y staff
python3 scripts/mock_opera_export.py data/mock_opera_daily_report.xlsx
python3 scripts/mock_staff_db.py data/mock_staff_db.xlsx

# Generar horario optimizado
python3 scripts/generate_optimized_schedule.py data/mock_opera_daily_report.xlsx data/mock_staff_db.xlsx
```

**Opción B — Con tus propios archivos:**

```bash
python3 scripts/generate_optimized_schedule.py <ruta_export_opera.xlsx> <ruta_staff.xlsx>
```

---

## 8. Simulación E2E

Ejecuta el flujo de extremo a extremo (validación, optimización, etc.):

```bash
python3 tests/e2e_simulation.py
```

---

## 9. Tests con cobertura

```bash
python3 -m pytest --cov=app tests/
```

---

## 10. Ejecutar con Docker (opcional)

```bash
docker build -t gestion-horarios .
docker run -p 8000:8000 gestion-horarios
```

Luego abre http://localhost:8000/ y http://localhost:8000/health.

---

## Resumen rápido (orden sugerido)

| Paso | Comando |
|------|--------|
| 1 | `poetry install && poetry shell` (o venv + pip) |
| 2 | `python3 tests/verify_structure.py` |
| 3 | `python3 -m pytest` |
| 4 | `python3 -m uvicorn app.main:app --reload --port 8000` → probar http://localhost:8000 |
| 5 | `python3 scripts/validate_schedule.py "data/bolivian_foods/HORARIOS BK CONSOLIDADO SCZ dpr.xlsx"` |
| 6 | `python3 scripts/mock_opera_export.py data/mock_opera.xlsx && python3 scripts/mock_staff_db.py data/mock_staff.xlsx` |
| 7 | `python3 scripts/generate_optimized_schedule.py data/mock_opera.xlsx data/mock_staff.xlsx` |
| 8 | `python3 tests/e2e_simulation.py` |

Si algo falla, revisa que estés en el directorio raíz del proyecto y que el entorno virtual esté activado.
