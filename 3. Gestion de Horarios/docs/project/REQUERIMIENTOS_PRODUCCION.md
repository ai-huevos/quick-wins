# Requerimientos para Paso a Producción

Para migrar el sistema de Gestión de Horarios de prototipo a producción, necesitamos la siguiente información y accesos del equipo técnico de Grupo Doria Medina:

## 1. Conectividad WhatsApp (Kapso)
- [ ] **API Token de Kapso**: Credencial para envío y recepción de mensajes.
- [ ] **Número de Teléfono (Sender ID)**: El número oficial desde el cual operará el bot.
- [ ] **Webhook Secret**: Para validar que las peticiones entrantes provienen realmente de Kapso.

## 2. Integración de Datos (Opera y Biométrico)
- [ ] **Ruta de Exportación Automática de Opera**: 
  - ¿Puede Opera dejar el archivo XML/Excel automáticamente en una carpeta compartida (FTP/SMB) diariamente?
  - Necesitamos la ruta de red o credenciales de acceso a dicha carpeta.
- [ ] **Acceso a Logs del Biométrico**:
  - ¿Base de datos SQL (Connection String, Usuario, Password)? 
  - ¿O es un archivo plano exportado? (Ubicación).

## 3. Infraestructura y Despliegue
- [ ] **Servidor de Producción**:
  - ¿Dónde se alojará el contenedor Docker? (Ej: Servidor On-Premise con Ubuntu, AWS, Azure).
  - Acceso SSH o Credenciales de Despliegue.
- [ ] **Variables de Entorno**:
  - Definir si existen proxies o firewalls que bloqueen la salida a Internet (para conectar con Kapso).

## 4. Reglas de Negocio (Confirmación)
- [ ] **Validación Legal (Mujeres)**: ¿Debemos bloquear estrictamente horarios de >40 horas para mujeres, o solo emitir una advertencia? (Actualmente configurado como advertencia).
- [ ] **Política de Aprobación**: ¿Quiénes son los usuarios (Emails/Teléfonos) autorizados para aprobar las ausencias reportadas por el bot?

---
*Favor de enviar esta información a [Correo del Arquitecto/PM] para proceder con la configuración final.*
