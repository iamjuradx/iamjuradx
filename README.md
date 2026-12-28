![Sebastián Jurado · AI Automation Engineer](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cover.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998/"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/connect.svg" width="150" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contact.svg" width="150" alt="Correo"></a>
</p>

Lidero operaciones en **PASIMÉTRICA**. Participo en el desarrollo de un CRM para devoluciones de IVA que reúne en cada orden los mensajes de WhatsApp, los documentos y el estado de los pagos.

Trabajo con **agentes de IA, APIs REST y webhooks**. Me interesa especialmente detectar cuándo una automatización necesita que una persona revise el resultado.

**[Resolver seis casos →](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)**　·　[Ver experiencia](#experience)　·　[English](https://github.com/iamjuradx/iamjuradx/blob/main/EN.md)

## Tecnologías y experiencia aplicada

| Tecnologías | Cómo las he usado |
| --- | --- |
| ![Python](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-python.svg) ![AI Agents](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-ai.svg) | Diseñé agentes para ventas y cobranza. En mi laboratorio evalúo la extracción de importes de facturas ficticias. |
| ![n8n](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-n8n.svg) ![WhatsApp API](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-whatsapp.svg) | En KeAI conecté WhatsApp con el CRM y Google Sheets para actualizar registros. |
| ![Ruby on Rails](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-rails.svg) ![REST APIs](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-rest.svg) | Desarrollé módulos para consultar y actualizar datos e integré aplicaciones mediante APIs. |
| ![JavaScript](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-javascript.svg) ![Apps Script](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-googleappsscript.svg) | En Emergia automaticé reportes de operación con datos de telefonía y CRM. |
| ![RPA](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-code.svg) | Automaticé pasos repetitivos del agendamiento de citas y el seguimiento de solicitudes. |
| ![Docker](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-docker.svg) ![Ubuntu](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-ubuntu.svg) | En prácticas universitarias configuré servicios en Linux y ejecuté aplicaciones en contenedores. |
| ![Git](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-git.svg) ![Vercel](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-vercel.svg) | En Senderos de Saberes trabajé con ramas de desarrollo y versiones de prueba de la aplicación móvil. |
| ![Team Lead](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-team.svg) | En Konecta acompañé a los agentes con planes individuales de mejora. En KeAI coordiné el desarrollo de producto. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-es-dark.svg">
  <img width="100%" alt="Hasta 30 personas en Konecta, tres desarrolladores en KeAI, más de 180 órdenes en el CRM y 26 fichas en Senderos." src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-es-light.svg">
</picture>

## Laboratorios de automatización

### 01 · ¿Qué pasa si la IA y el CRM se equivocan igual?

En seis facturas ficticias comparo los importes extraídos con una referencia independiente. En el primer caso, dos dígitos invertidos ocultan una diferencia de **720.000 COP**.

[![Comparación simulada de factura, extracción y CRM](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/invoice-es.svg)](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)

**[Probar sin clave ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb)** · [Evaluar una respuesta de ChatGPT](https://github.com/iamjuradx/iamjuradx/blob/main/eval/README.md) · [Python](https://github.com/iamjuradx/iamjuradx/blob/main/eval/check.py)

### 02 · ¿Guardarías dos veces el mismo mensaje?

Replay procesa cinco entregas en memoria. Un mensaje es un reintento idéntico. Otro reutiliza el mismo ID con un importe distinto. Ese cambio requiere revisión.

[![Replay · Python · MATCH, REVIEW, DUPLICATE, MISSING, CONFLICT](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-replay-console.svg)](https://github.com/iamjuradx/iamjuradx/tree/main/lab)

**[Cambiar los importes ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Python](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py) · [Pruebas](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)

<details>
<summary><strong>03 · Sigue el recorrido de un mensaje en n8n</strong></summary>

Este ejemplo ilustra cómo un webhook de WhatsApp puede dirigir datos a un CRM o a Google Sheets. El nodo de JavaScript del laboratorio clasifica importes simulados antes del enrutamiento.

![WhatsApp → n8n → CRM / Google Sheets](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/flow.svg)

[Examinar el nodo](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) · [Ver las seis pruebas](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

</details>

<a name="experience"></a>

## Experiencia y liderazgo

<details>
<summary><strong>PASIMÉTRICA</strong> · Líder de Operaciones · 2026 – Actualidad</summary>

Participo en el levantamiento de requerimientos, el desarrollo y las pruebas del CRM. Coordino con el equipo operativo la revisión de documentos y el seguimiento de incidencias.

</details>

<details>
<summary><strong>Emergia</strong> · Analista de Workforce Management · 2026</summary>

Automaticé reportes en Google Sheets con Apps Script e integré datos de telefonía y CRM para planificar turnos y seguir la operación.

</details>

<details>
<summary><strong>KeAI · Evolución Inteligente</strong> · AI Product Engineer · 2025</summary>

Coordiné a tres desarrolladores y diseñé agentes para ventas, cobranza y logística. Desarrollé módulos en Ruby on Rails y conecté WhatsApp Cloud API con el CRM y Google Sheets mediante n8n.

</details>

<details>
<summary><strong>Konecta</strong> · Supervisor de Operaciones · 2021 – 2025</summary>

Supervisé equipos de 20 a 30 agentes para Simyo España. Usé los indicadores de resolución en primer contacto, tiempo de atención y satisfacción para orientar el acompañamiento individual.

</details>

## Universidad y formación

**Senderos de Saberes** · Desarrollo en equipo una aplicación educativa para zonas con conectividad limitada. El prototipo organiza 26 fichas de plantas en dos niveles. Utilizamos almacenamiento local para conservar el progreso y un servicio de caché para acceder a los recursos sin conexión.

Estudio Ingeniería de Sistemas y Telecomunicaciones en la Universidad de Manizales. En mis prácticas de infraestructura utilizo Ubuntu y Docker. Mi siguiente objetivo es desplegar y monitorear aplicaciones de IA en Microsoft Azure.

## Pruebas automatizadas

[![Portfolio labs](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml/badge.svg?branch=main)](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml)

[7 · Extracción](https://github.com/iamjuradx/iamjuradx/blob/main/eval/test_check.py)　·　[8 · Replay](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)　·　[6 · n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

Las pruebas usan datos ficticios y respuestas simuladas. Puedes ejecutarlas sin credenciales.

---

© 2026 Juan Sebastián Jurado García · [Créditos y derechos de autor](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
