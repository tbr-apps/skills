---
name: reporte-campanas-atribucion-tbr
description: Genera el reporte mensual o parcial de campañas, atribución de ventas, costo de mensajes (email/WhatsApp/SMS), pauta y desempeño comercial de TBR desde GHL y call_auditor.
---

# Reporte de campañas y atribución de ventas · TBR

Reporte para Carlos Andrés (procesos). Responde: cuánto se vendió, qué campaña y canal trajo cada venta, cuánto costaron los mensajes y la pauta, qué devolvió cada campaña, cómo trabajó el equipo comercial y qué hacer después. Se entrega como Claude Doc en español, con tablas, y opcionalmente PDF y Excel de verificación.

## Reglas que no se rompen

- **Confidencialidad.** Las cifras de ventas, costos y retorno solo van a Carlos Andrés, Javier o Juliana, y solo para presupuesto o estrategia. Nunca se copian al repositorio compartido. Los reportes se guardan en la carpeta restringida "ENTREGA CARLOS ANDRES › Reportes de campañas y ventas 2026" (Drive id `1JoRu6HgvGFxrFMLRXOPyco3vexugwwfW`).
- **No decidir por Diana.** Precios fuera de tabla, promesas al estudiante ("15 meses de membresía", becas no documentadas) y precios de campaña se listan en "Para llevar a Diana". No se juzgan ni se corrigen.
- **Separar dato de inferencia.** Lo que no sale de los datos se marca "hipótesis" o "recomendación de esta herramienta".
- **Asesores: datos de trabajo, no juicios.** Siempre aclarar que el tipo de lead explica parte de las diferencias. Muestras chicas (<10 conversaciones analizadas) se dicen.
- **GHL es solo lectura.** No asignar, etiquetar ni editar contactos; entregar listas para que el equipo actúe.
- **Verificar contra el repositorio vigente** (CLAUDE.md del proyecto): tabla de precios y estrategia del mes. Si lo que pasó no coincide con lo documentado, es alerta, no se rellena suponiendo.

## Datos que hay que pedir al usuario

- Período (mes completo o "lo que va del mes"). Todo en hora Colombia (UTC-5).
- Gasto de pauta por campaña (Facebook Ads, Google Ads) del período. Si no lo tiene, el reporte sale con la sección de pauta pendiente.
- Tarifas por envío (por defecto: WhatsApp 0,04 · SMS 0,018 por segmento · email 0,0007).
- Opcional: hoja de ventas del área comercial (para contrastar la fuente que anota el asesor).

## Paso 0 · Crear el doc primero

Carga el skill de docs. Crea el Claude Doc con título "Reporte de campañas y atribución de ventas — <Mes> 2026 (<período>)" y un bloque pendiente por sección, en este orden:

1. Resumen
2. Ventas por tipo y por programa, y precios cobrados frente a la tabla vigente
3. Qué campaña trajo cada venta (atribución)
4. Mensajes enviados y su costo por campaña
5. Análisis de los eventos del mes (embudo y seguimiento)
6. Pauta y embudo de webinar
7. Departamento comercial
8. Conclusiones, recomendaciones y "Para llevar a Diana"
9. Cómo se armó el reporte

Llena una sección por llamada, en orden.

## Paso 1 · Ventas (GHL)

Conexión GHL: location `WGuCvlXKNiGLY58o4wVx`. Algunas operaciones exigen `locationId` explícito. Usa `_save_result_to_file: true` y procesa con python/jq (ver `scripts/`).

1. `list-transactions` con `query: {startAt, endAt, limit: 100, paymentMode: "live", altId, altType: "location"}`. Rango en UTC: inicio del día local = 05:00Z.
   - Cuenta solo `status = succeeded`. Un pago fallido seguido de uno exitoso cuenta una vez. Los `refunded` no cuentan (revisa la nota de cierre: a veces es un doble cobro).
   - Convierte `createdAt` a hora local para asignar el día.
2. `list-orders` (mismo rango, `altType: location`): `sourceMeta.pageUrl` dice el producto/precio del checkout; `sourceMeta.affiliateManager.id` dice el asesor del link (ej. `stiven1765`, `andrea7314`, `daniela1193`). `chargeSnapshot.description` y `entitySourceName` completan el producto. Invoices: el email del creador indica el asesor.
3. Clasifica cada pago en: Venta nueva Avanzado · Venta nueva Mentoría · Paso a Mentoría (upsell) · Renovación · Evento/servicio (Orlando, consultoría, libros) · Saldo/cuota/abono. Usa producto, monto, nota de cierre del asesor y si ya es estudiante (tag que contiene `acceso_tbr_cliente`).
   - Abonos de Mentoría: registra el valor contratado (de la nota de cierre) y el saldo pendiente.
4. Tabla: tipo · pagos · USD, comparada con el mismo tramo del período anterior. Métrica principal: **venta nueva + paso a Mentoría**.

## Paso 2 · Atribución (toque decisivo)

`search-contacts-advanced` con `body: {locationId, pageLimit: 100, filters: [{field: "id", operator: "eq", value: [ids]}]}`. Para paginar usa `searchAfter` del último contacto.

Campos personalizados clave:

| Campo | id |
| --- | --- |
| Nota de cierre | gp3FinkhA47OvV9X8tSq |
| Negociación | KfVuJNFab6vLISa5eOjb |
| Programa ofrecido | rSPaHIX2cxyjdwIa1kTR |
| Asesor (closer) | q9UE2IK8pxzCdGKO6TJq |
| Historial CTA | GRU7Het7Vgy8HlArhQXA |
| Trigger links | WPNaccwLX0lb89N3LtlE |
| Historial UTM | kCXDbUvqWVIXkGzLY2VT |
| Fuente original | yt1AxoniJaUKIIoH5FUb |
| Eventos | jkyPMXq0VCXuJUNNGZfp |
| Acciones en embudo | YMtZxGYRUZxV8DlBY0Gl |
| Asignaciones histórico | 0BTn1ybgflQwTZ3ZTyKq |
| Fecha último contacto por asesor | F14AWlu4trFgpUoVUld6 |
| Fecha último contacto efectivo por asesor | GFCmNNRLf64tBf8l2pSw |
| Fecha último contacto por closer | rzwqMRjkhtsIz6HtP5mi |
| Canal de contacto (form closer) | it4uwNsuyPSoCGkzCwTq / 8xfnShSHy433VeZyRnwU |

Regla de atribución: la campaña es la del **último toque con intención antes del pago** (clic a carta de ventas, respuesta a botón de WhatsApp, "asistió y vio oferta", levantó la mano, "Asesor"), mirando CTA, triggers, acciones y eventos con sus fechas. El origen del lead (fuente original, UTM) se reporta aparte: un lead de Facebook Ads que cierra por la promo va a la promo, y se menciona que vino de pauta.

Familias de campaña habituales: Embudo Webinar (Facebook Ads / Google Ads / YouTube orgánico / Instagram orgánico) · MasterClass o evento en vivo del mes · Promo del mes (mensajes a la base; pauta; orgánico; web/popup/chat) · Evento para estudiantes · Embudo de Continuidad (renovaciones y paso a Mentoría) · Seguimiento del asesor (secuencia No contestó, leads viejos) · Referido · Venta automática (pago desde carrito sin llamada).

Cierre: asesor (de nota de cierre, affiliate del checkout o creador del invoice) o automático. Canal del toque decisivo: WhatsApp, email, SMS, llamada, evento, web.

Salida: tabla campaña · ventas · USD · canal · quiénes (asesor). Debe sumar exactamente la venta nueva + paso a Mentoría.

## Paso 3 · Mensajes enviados y costo

**Email (campañas).** `list-email-campaigns` (`status: sent`, `limit: 20`, paginar con `offset`) → por cada campaña del período `get-campaign-stats` con `path: {source: "email-campaigns", sourceId}`: sent, delivered, opened, clicked, unsubscribed, replied.

**Email (automatizaciones).** `export-messages-by-location` con `channel: Email, limit: 10` da el `total` del período. Emails de automatizaciones ≈ total − suma de campañas. No descargues los emails (son cientos de miles y pesados).

**WhatsApp y SMS.** `export-messages-by-location` con `channel: WhatsApp|SMS`, `startDate/endDate` ISO UTC, `limit` hasta 1000, `sortOrder asc|desc`, `cursor` (válido 2 minutos).

- Total por día: una llamada por día con `limit: 10` y lee `total`.
- Días con envío masivo (muy por encima de la base de ~700 WhatsApp/día): toma una muestra de 1.000 `asc` y otra `desc` para identificar las plantillas; si hay dos envíos el mismo día, parte el día en franjas horarias y pide el `total` de cada franja.
- SMS suele ser ~13 mil por quincena: se puede bajar completo o por día.
- Clasifica por el texto del mensaje (normaliza quitando el saludo con nombre) en familias: invitación/recordatorios del evento, evento estudiantes, promo (lanzamiento, venta relámpago), automatizaciones base (webinar EG, no contestó, bienvenida, renovaciones). Ver `scripts/clasificar_mensajes.py`.
- Cuenta solo `direction = outbound`. Mide el % de `failed`/`undelivered` en las muestras (en dic-2026 fue 25–40 % en WhatsApp masivo, ~9 % en listas segmentadas).
- Costo = envíos salientes × tarifa. Indica cuánto bajaría si Meta cobra solo entregados.
- Di siempre qué parte es exacta y qué parte es estimada por muestras.

Tabla final: campaña · WhatsApp · SMS · email · costo USD · venta atribuida · USD vendidos por cada USD.

## Paso 4 · Eventos del mes (embudo y seguimiento)

Para cada MasterClass/evento:

1. Conteos por tag con `search-contacts-advanced` (`filters: [{field: "tags", operator: "eq", value: "<tag>"}]`, `pageLimit: 1` y lee `total`): registrados (`behavior_registro zoom mc <fecha>`, `form_registro mc <fecha>`), asistieron (`asistio_mc <fecha>`), vio oferta (`asistio-vio-oferta_mc <fecha>`), interés / levantó la mano / clic carta de ventas post evento. Compara con el evento del mes anterior.
2. Baja todos los asistentes (paginado) y sepáralos en: leads calientes, leads que vieron la oferta, leads que no la vieron, estudiantes actuales.
3. Seguimiento después del evento (desde la hora de cierre del evento):
   - Llamadas del marcador en call_auditor por `contacto_id` (ver Paso 6).
   - Campo "Fecha último contacto por asesor" (lo llena el formulario de gestión, incluido WhatsApp personal) y "contacto efectivo".
   - Por grupo: llamados en 24 h, con contacto registrado, contacto efectivo, conversación de 3+ min, sin ningún contacto.
4. Leads sin contacto: revisa si tienen teléfono y asesor. Contactos creados el día del evento solo con email de Zoom suelen ser **duplicados**: búsquelos con `search-contacts-advanced` + `query: "<nombre>"` y crúzalos por email parecido, nombre poco común o registro al evento. Marca coincidencia alta/media y si son estudiantes. Entrega la lista de trabajo con links a GHL (`https://app.gohighlevel.com/v2/location/WGuCvlXKNiGLY58o4wVx/contacts/detail/<id>`) y una columna Gestión vacía.
5. Explica por qué vendió más o menos que el anterior: oferta y precio, mezcla de audiencia (estudiantes), saturación de la base, seguimiento, ofertas que se pisan, época. Separa dato de hipótesis.

## Paso 5 · Pauta y webinar

- Venta del webinar = ventas con fuente/UTM de anuncio ("con pauta") vs YouTube orgánico, Instagram y web ("orgánico").
- USD vendidos por cada USD de pauta, por campaña, con y sin ventas asistidas (leads de anuncio que cerraron por otra campaña).
- Si no hay gasto, deja la sección pendiente y pídelo.

## Paso 6 · Departamento comercial (call_auditor)

Llama `guia` antes de la primera consulta. Reglas: excluir `origen = 'historico_ghl'`; puntajes solo `rubrica = 'v2'`; fechas por `dia` (America/Bogota) o `inicio_utc`.

Consulta base por asesor:

```sql
WITH l AS (SELECT * FROM llamadas WHERE dia BETWEEN :ini AND :fin AND origen <> 'historico_ghl'),
a AS (SELECT call_id, puntaje_100 FROM analisis WHERE rubrica='v2')
SELECT coalesce(l.asesor,'(sin asesor)') asesor, count(*) llamadas, count(distinct contacto_id) contactos,
 sum(CASE WHEN duracion_s>=180 THEN 1 ELSE 0 END) conv_3min, count(a.call_id) analizadas, round(avg(a.puntaje_100),1) v2
FROM l LEFT JOIN a ON a.call_id=l.call_id GROUP BY 1 ORDER BY 2 DESC
```

Agrega: `resultado` (contestadas), objeciones de precio y % resueltas, comparación con el mismo tramo anterior, y **USD por conversación de 3+ min**. Cruza con las ventas cerradas por asesor. Recuerda que el WhatsApp personal no aparece en el marcador: usa el campo de último contacto para completarlo.

## Paso 7 · Precios y promesas

Compara cada precio cobrado con la tabla vigente del CLAUDE.md (niveles A–D, precios del mes, cuotas, paso a Mentoría por meses cursados, renovaciones por tramos). Lista lo que está fuera de tabla y cualquier promesa al estudiante en notas de cierre. Todo eso va a "Para llevar a Diana" como lista de tareas.

## Paso 8 · Conclusiones y entrega

- Lo que funcionó / lo que no (con cifras) y recomendaciones de esta herramienta para el siguiente tramo.
- "Cómo se armó el reporte": fuentes, qué es estimado, qué falta.
- Si el usuario lo pide: PDF con `export` del doc (decodificar `data.bytes_b64`), Excel de verificación (una fila por pago con campaña, canal, toque, cierre, programa, confianza) y subida a la carpeta restringida de Drive (copiar el archivo bajo /home/claude antes de `create_file`; para reemplazar, subir el nuevo y enviar el anterior a la papelera).
- Respuesta en el chat: dos a cuatro cifras clave y el link del doc. Nada más.

## Trampas conocidas

- `cursor` del export expira a los 2 minutos; no intercales otras consultas largas.
- `search-contacts-advanced` devuelve máximo 100 por página aunque pidas más.
- Las fechas de los campos de contacto son solo fecha (sin hora) y guardan solo el último contacto.
- El nombre de la transacción puede diferir del contacto (ej. "Carmen" paga en la ficha de "Miguel").
- Compras de un día pueden caer el día siguiente en UTC: convierte siempre a UTC-5.
- Cuentas internas ("Usuario de Zoom", Diana Campo, Carlos Devis, "Taller de Bienes Raíces") se excluyen de las listas de leads.
