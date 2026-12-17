# reporte-campanas-atribucion-tbr

Skill de Claude para armar el reporte de campañas y atribución de ventas de TBR: ventas, atribución por campaña y canal, costo de WhatsApp, SMS y email, pauta, eventos del mes y desempeño del equipo comercial.

## Qué necesita

- Conectores: GHL (Taller de Bienes Raíces), call_auditor, Claude Docs y Google Drive (para guardar PDF y Excel).
- Datos del usuario: período, gasto de pauta y tarifas por envío.

## Estructura

- `SKILL.md`: la metodología completa (lo que lee Claude).
- `scripts/ventas_periodo.py`: resume transacciones exportadas de GHL en hora Colombia.
- `scripts/clasificar_mensajes.py`: clasifica WhatsApp/SMS exportados por familia de campaña y mide fallas.

## Confidencialidad

Este repositorio no debe contener datos de ventas, contactos ni exportaciones de GHL. Los reportes generados viven en la carpeta restringida de Drive indicada en `SKILL.md`. El `.gitignore` excluye `datos/`, `*.json` y `*.xlsx`.

## Pendiente (para Claude Code)

- Automatizar la descarga paginada de mensajes y la clasificación por franjas horarias.
- Generar el Excel de verificación desde los JSON.
- Pruebas con un período conocido (por ejemplo, 1–15 dic 2026).
