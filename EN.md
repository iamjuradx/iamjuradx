![Sebastián Jurado García · AI Automation Engineer · Manizales, Colombia](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cable.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/mail.svg" alt="Email"></a>
  <a href="https://github.com/iamjuradx?tab=repositories"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/github.svg" alt="GitHub"></a>
  <a href="https://www.youtube.com/@SebastianJurado98"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/youtube.svg" alt="YouTube"></a>
</p>

[Español](https://github.com/iamjuradx)　·　[Try Replay](lab/README.md)　·　[▶ Turno de noche](turno/inicio.md)

I lead operations at **PASIMÉTRICA**. I build automations in Python, JavaScript and n8n and connect WhatsApp to CRM systems. A practical question behind my work is how to keep a webhook retry from creating a second order.

| Payments | Product engineering | Operations |
| :--- | :--- | :--- |
| **COP 50M+ per month** processed by the payment gateway I built for Rocasol. | **3 developers** coordinated on an AI product at Evolución Inteligente. | **20–30 agents** per team under my supervision at Konecta for Simyo Spain. |

## Tools I work with

![n8n, RPA, Google Apps Script, AI Agents, REST APIs, Python, JavaScript, Ruby on Rails, SQL, Node.js, WhatsApp Cloud API, Webhooks, React, Google Cloud, Heroku, Salesforce, Zendesk, Google Sheets, Power BI](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/stack.svg)

## Five messages. How many events would you store?

[![Replay · Five simulated deliveries, including a duplicate and a conflicting retry](assets/replay.svg)](lab/README.md)

**Replay** is a small Python and SQLite experiment. Change the invoice amount or retry count to see which events are stored, flagged or ignored. All data is synthetic.

**[Run in Colab ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Source](lab/replay.py) · [8 tests](lab/test_replay.py)

<details>
<summary><strong>Reveal the edge case</strong></summary>

Three distinct events are stored. The third delivery repeats an earlier message exactly. The last one reuses an ID but changes the amount. Ignoring both as duplicates would hide a discrepancy. The demo keeps the original record and flags the conflict.

</details>

**[Play Turno de noche](turno/inicio.md)** · A three-decision incident simulation in Spanish, playable on GitHub.

## From a message to a case

At **PASIMÉTRICA** I help define requirements, develop and test a CRM for VAT refund requests. It brings WhatsApp conversations, documents and payment status together in one place. I combine AI-assisted extraction with human review to catch discrepancies between invoices and certificates.

At **Evolución Inteligente** I designed AI agents for sales, collections and logistics. I built Ruby on Rails modules for querying and updating records and connected WhatsApp Cloud API to a CRM and Google Sheets.

<details>
<summary><strong>Other projects, leadership and education</strong></summary>

- **100% Huevos** · Built a presales workflow that identifies customers within 5 km and initiates outreach.
- **Logistics** · Helped build an AI assistant for daily route planning and delivery prioritization.
- **Emergia** · Automated workforce reports with SQL and Google Apps Script, combining CRM, attendance and telephony data.
- **Konecta** · Coordinated training, individual coaching and improvement plans based on service quality metrics.

I study Systems and Telecommunications Engineering at Universidad de Manizales.

</details>
