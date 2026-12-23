![Sebastián Jurado · AI Automation Engineer · Manizales, Colombia](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/manizales.svg)

**[English](https://github.com/iamjuradx/iamjuradx/blob/main/EN.md)**　·　[LinkedIn](https://www.linkedin.com/in/sebastianjuradx1998)　·　[Correo](mailto:juansebastianjuradogarcia@gmail.com)　·　[▶ Jugar a Turno de noche](https://github.com/iamjuradx/iamjuradx/blob/main/turno/inicio.md)

Soy **Sebastián Jurado García**. Lidero operaciones en **PASIMÉTRICA** y desarrollo automatizaciones con Python, JavaScript y n8n. Trabajo en el punto donde una decisión técnica cambia lo que le pasa a un cliente. Por ejemplo, ¿qué hacemos si la IA lee mal un dígito de una factura?

## Cinco mensajes. ¿Cuántos eventos guardarías?

[![Replay · Cinco entregas simuladas. W-42 se repite y W-41 vuelve con otro importe.](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/replay.svg)](https://github.com/iamjuradx/iamjuradx/tree/main/lab)

**Replay** es un experimento en Python y SQLite. Cambia los importes y el número de reintentos para ver qué se guarda, qué se ignora y qué requiere revisión. Usa datos ficticios.

**[Probar en Colab ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)**　·　[Ver el código](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py)　·　[8 pruebas](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)

<details>
<summary><strong>Ver la respuesta y el caso que puede pasar desapercibido</strong></summary>

Quedan **tres eventos únicos**. Solo uno tiene importes coincidentes. El segundo necesita revisión y al tercero le falta un dato. El ejemplo se detiene antes de crear órdenes.

La trampa está en el último mensaje. El proveedor reutiliza el ID de un evento anterior con un importe diferente. Descartarlo como duplicado ocultaría el cambio. Replay conserva el valor original y señala el conflicto.

</details>

> **Turno de noche** · 22:07 · Manizales  
> Llegan dos avisos a la vez. Una factura no cuadra. La API deja de responder.  
> **[Tomar la guardia →](https://github.com/iamjuradx/iamjuradx/blob/main/turno/inicio.md)**　Tres decisiones dentro de GitHub.

## Del mensaje al expediente

En **PASIMÉTRICA** participo en el levantamiento de requerimientos, el desarrollo y las pruebas de un CRM para devoluciones de IVA. Cada orden reúne la conversación de WhatsApp, los documentos y el estado de los pagos. Combino extracción de datos con IA y revisión humana para detectar diferencias entre facturas y certificados de la UPME.

En **Evolución Inteligente** coordiné a **3 desarrolladores** y diseñé agentes de IA para ventas, cobranza y logística. Antes, en **Konecta**, lideré equipos de **20 a 30 personas**. Esa experiencia influye en cómo diseño las automatizaciones: la persona que recibe una incidencia necesita saber qué pasó y qué puede hacer.

<details>
<summary><strong>Más proyectos y formación</strong></summary>

- **Rocasol** · Desarrollé una pasarela con validación de pagos que procesa más de 50 millones de COP al mes.
- **100% Huevos** · Desarrollé un flujo de preventa que identifica clientes a menos de 5 km y activa el contacto comercial.
- **Distribución** · Participé en un asistente de IA que organiza rutas y prioridades de entrega.
- **Emergia** · Automaticé informes de planificación operativa con SQL y Google Apps Script, integrando datos de telefonía, CRM y asistencia.

Estudio Ingeniería de Sistemas y Telecomunicaciones en la Universidad de Manizales. Trabajo con APIs REST, webhooks, WhatsApp Cloud API y Ruby on Rails.

</details>
