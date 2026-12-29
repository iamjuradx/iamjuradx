![Sebastián Jurado · AI Automation Engineer](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cover.svg?v=night1)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998/"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/connect.svg" width="150" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contact.svg" width="150" alt="Correo"></a>
</p>

Lidero operaciones en **PASIMÉTRICA**, donde defino requisitos y pruebo el CRM de devoluciones de IVA. He auditado **más de 180 órdenes**. Al comparar 48 registros de la UPME con sus facturas, detecté **8 inconsistencias**.

¿Cómo detectaría un error si la IA y el CRM coincidieran en el importe equivocado?

**[Resolver seis casos →](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)**　·　[Ver experiencia](#experience)　·　[English](https://github.com/iamjuradx/iamjuradx/blob/main/EN.md)

## Validación de facturas

Uso la factura original para comprobar ambos sistemas. Los dos laboratorios utilizan datos ficticios e importes en pesos colombianos.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-es-dark.svg">
  <img alt="F01 coincide con el CRM pero hay un error de 720.000 COP. F04 lee correctamente 72 millones." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-es-light.svg">
</picture>

**F01** · La lectura y el CRM coinciden, pero dos dígitos invertidos ocultan una diferencia de **720.000 COP**.

**F04** · La lectura es correcta. El CRM contiene el abono de 12 millones en el campo del total. Revisaría ese registro antes de ajustar el modelo.

**[Probar los seis casos](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb)** · [Evaluar una respuesta de ChatGPT](https://github.com/iamjuradx/iamjuradx/blob/main/eval/README.md) · [Ver código](https://github.com/iamjuradx/iamjuradx/blob/main/eval/check.py)

## Reintentos de un webhook

Replay recibe cinco mensajes y guarda tres eventos únicos. Para saber qué descartar, compara el contenido de los mensajes que comparten un ID.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-es-dark.svg">
  <img alt="Cinco entregas, tres IDs guardados, un duplicado y un conflicto." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-es-light.svg">
</picture>

**W-42** llega sin cambios. **W-41** vuelve con un importe menor, así que marco el conflicto y conservo el valor original. [La prueba de reintentos](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py#L14-L17) envía el mismo evento 100 veces y verifica que quede un solo registro. Los datos se conservan en memoria durante la ejecución.

**[Cambiar un importe y repetir](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Ver la lógica](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py)

## Tecnologías en uso

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-python-d.svg"><img alt="Python" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-python.svg" height="28" align="absmiddle"></picture> &nbsp; Comparo la extracción de importes con una referencia independiente y cuento las coincidencias falsas.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-n8n-d.svg"><img alt="n8n" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-n8n.svg" height="28" align="absmiddle"></picture> &nbsp; Integré WhatsApp Cloud API con el CRM y Google Sheets en KE.AI.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-rails-d.svg"><img alt="Ruby on Rails" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-rails.svg" height="28" align="absmiddle"></picture> &nbsp; Desarrollé módulos para cargar, consultar y actualizar registros.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-javascript-d.svg"><img alt="JavaScript" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-javascript.svg" height="28" align="absmiddle"></picture> &nbsp; El [nodo de ejemplo](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) distingue un importe ausente de uno inválido.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-googleappsscript-d.svg"><img alt="Apps Script" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-googleappsscript.svg" height="28" align="absmiddle"></picture> &nbsp; Automaticé reportes de telefonía y CRM para el seguimiento del servicio en Emergia.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-docker-d.svg"><img alt="Docker" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-docker.svg" height="28" align="absmiddle"></picture> &nbsp; Configuré servicios en contenedores sobre Ubuntu Server en laboratorios universitarios.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-git-d.svg"><img alt="Git" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-git.svg" height="28" align="absmiddle"></picture> &nbsp; En Senderos de Saberes trabajamos en ramas separadas y revisamos las versiones de prueba en Vercel.

<details>
<summary><strong>Sigue el recorrido de un mensaje en n8n</strong></summary>

Este ejemplo ilustra cómo un webhook de WhatsApp puede dirigir datos a un CRM o a Google Sheets. El nodo de JavaScript del laboratorio clasifica importes simulados antes del enrutamiento.

![WhatsApp → n8n → CRM / Google Sheets](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/flow.svg)

[Examinar el nodo](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) · [Ver las seis pruebas](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

</details>

<a name="experience"></a>

## Experiencia y liderazgo

<details>
<summary><strong>PASIMÉTRICA</strong> · Líder de Operaciones · 2026 – Actualidad</summary>

Priorizo incidentes, investigo su causa y vuelvo a probar el caso que falló tras cada corrección. Automatizo la programación de citas y el seguimiento de solicitudes con n8n, Apps Script y API REST.

</details>

<details>
<summary><strong>Emergia</strong> · Analista de Workforce Management · 2026</summary>

Elaboré pronósticos de demanda, programé turnos y configuré alertas de nivel de servicio a partir de datos de telefonía y CRM.

</details>

<details>
<summary><strong>KE.AI · Evolución Inteligente</strong> · AI Product Engineer · 2025</summary>

Coordiné a tres desarrolladores y diseñé agentes de IA para ventas, cobranza y logística. Participé en la automatización de la validación de pagos de Rocasol. La pasarela procesaba más de 50 millones de COP al mes.

En la preventa de 100% Huevos, la aplicación identificaba clientes a menos de 5 km. En logística, el asistente proponía rutas y prioridades para las entregas del día.

</details>

<details>
<summary><strong>Konecta</strong> · Supervisor de Operaciones · 2021 – 2025</summary>

Supervisé equipos de 20 a 30 agentes para Simyo España y coordiné el escalamiento de incidencias técnicas. Usé la resolución en el primer contacto y el tiempo medio de atención para definir planes de mejora individuales.

</details>

## Universidad y formación

**Senderos de Saberes** · Desarrollo en equipo una aplicación educativa para zonas con conectividad limitada. El prototipo organiza 26 fichas de plantas en dos niveles. Utilizamos almacenamiento local para conservar el progreso y un servicio de caché para acceder a los recursos sin conexión.

Curso Ingeniería de Sistemas y Telecomunicaciones en la Universidad de Manizales. He completado siete semestres con un promedio de 4,16 sobre 5. En la universidad he practicado con servicios emulados de AWS (S3 y DynamoDB), Zabbix y Wazuh.

---

[![Portfolio labs](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml/badge.svg?branch=main)](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml)

[7 · Extracción](https://github.com/iamjuradx/iamjuradx/blob/main/eval/test_check.py)　·　[8 · Replay](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)　·　[6 · n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

GitHub Actions [comprueba los gráficos](https://github.com/iamjuradx/iamjuradx/blob/main/evidence.py) con las mismas entradas de prueba que usan los laboratorios.

---

© 2026 Juan Sebastián Jurado García · [Créditos y derechos de autor](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
