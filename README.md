![Sebastián Jurado García · AI Automation Engineer · Manizales, Colombia](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/manizales-real.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-mail.svg" alt="Email"></a>
  <a href="https://github.com/iamjuradx?tab=repositories"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-github.svg" alt="GitHub"></a>
</p>

[English version](https://github.com/iamjuradx/iamjuradx/blob/main/EN.md)　·　[Probar Replay](https://github.com/iamjuradx/iamjuradx/tree/main/lab)　·　[▶ Turno de noche](https://github.com/iamjuradx/iamjuradx/blob/main/turno/inicio.md)

Lidero operaciones en **PASIMÉTRICA**. Desarrollo automatizaciones con Python y n8n e integro WhatsApp con el CRM. Combino la extracción de datos con IA y la revisión humana para detectar diferencias entre documentos.

**Mi siguiente paso es la ingeniería de IA en la nube.** Me interesa desplegar agentes en Azure, evaluar sus respuestas y monitorear su funcionamiento en producción.

| Automatización de pagos | Desarrollo de producto | Liderazgo operativo |
| :--- | :--- | :--- |
| **Más de 50 millones de COP al mes** procesados por la pasarela que desarrollé para Rocasol. | **3 desarrolladores** coordinados en Evolución Inteligente para construir un producto de IA. | **20 a 30 agentes** a mi cargo por equipo en Konecta, en la operación de Simyo España. |

## ¿Puede la IA equivocarse y aun así coincidir con el CRM?

Construí una demo en Python que compara los importes extraídos de seis facturas ficticias con una referencia independiente. Puedes evaluar una respuesta de ChatGPT o usar el ejemplo precargado. El código incluye una integración opcional con la API de OpenAI.

[**Probar sin clave ↗**](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb) · [ChatGPT prompt](https://github.com/iamjuradx/iamjuradx/blob/main/eval/prompt.txt) · [Código y pruebas](https://github.com/iamjuradx/iamjuradx/tree/main/eval)

## KeAI · Ruby on Rails, n8n y automatización con código

En **KeAI** desarrollé módulos en **Ruby on Rails** para cargar, consultar y actualizar datos. Con **n8n** coordiné flujos entre WhatsApp Cloud API, el CRM y Google Sheets. También diseñé agentes de IA para ventas, cobranza y logística.

*Ejemplo de automatización · n8n recibe un evento de WhatsApp y lo dirige al CRM o a Google Sheets.*

![WhatsApp Cloud API, webhook, n8n, CRM, Google Sheets · Ruby on Rails, AI Agents, Python, JavaScript, REST APIs, Google Apps Script](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-routing.svg)

**Ejemplo con datos ficticios** · [JavaScript para n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) · [6 pruebas](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

## Cinco mensajes. ¿Cuántos eventos guardarías?

[![Replay · Cinco entregas simuladas. W-42 se repite y W-41 vuelve con otro importe.](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-replay-console.svg)](https://github.com/iamjuradx/iamjuradx/tree/main/lab)

**Replay** es un experimento en Python. Cambia los importes y el número de reintentos para ver qué se guarda, qué se ignora y qué requiere revisión. Usa datos ficticios.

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

En **PASIMÉTRICA** participo en el levantamiento de requerimientos, el desarrollo y las pruebas de un CRM para devoluciones de IVA. Cada orden reúne la conversación de WhatsApp, los documentos y el estado de los pagos.

<details>
<summary><strong>Otros proyectos, liderazgo y formación</strong></summary>

- **100% Huevos** · Desarrollé un flujo de preventa que identifica clientes a menos de 5 km y activa el contacto comercial.
- **Distribución** · Participé en un asistente de IA que organiza rutas y prioridades de entrega.
- **Emergia** · Automaticé informes con Google Apps Script, integrando datos de telefonía, CRM y asistencia.
- **Konecta** · Coordiné formación, seguimiento individual y planes de mejora a partir de indicadores de calidad y servicio.

Estudio Ingeniería de Sistemas y Telecomunicaciones en la Universidad de Manizales.

</details>

---

© 2026 Juan Sebastián Jurado García · Foto de Manizales, fuente indicada — [Festival de la Montaña](https://festivaldelamontana.com/) · [Créditos y derechos](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
