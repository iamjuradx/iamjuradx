![Sebastián Jurado · AI Automation Engineer · Manizales, Colombia](assets/manizales.svg)

**[Español](https://github.com/iamjuradx)** · [LinkedIn](https://www.linkedin.com/in/sebastianjuradx1998) · [Email](mailto:juansebastianjuradogarcia@gmail.com)

I’m **Sebastián Jurado García**, Operations Lead at **PASIMÉTRICA**. I build workflow automations with Python, JavaScript and n8n. One question I keep coming back to is what happens to the person on the other end when an AI system reads one digit wrong.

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

At **Evolución Inteligente** I coordinated **three developers** and designed AI agents for sales, collections and logistics. At **Konecta** I led teams of **20–30 people**. I design for the colleague who will have to investigate the next exception.

<details>
<summary><strong>Selected projects and education</strong></summary>

- **Rocasol** · Built a payment gateway that processes over COP 50 million per month.
- **100% Huevos** · Built a presales workflow that identifies customers within 5 km and initiates outreach.
- **Logistics** · Helped build an AI assistant for daily route planning and delivery prioritization.
- **Emergia** · Automated workforce reports with SQL and Google Apps Script, combining CRM, attendance and telephony data.

I study Systems and Telecommunications Engineering at Universidad de Manizales. I work with REST APIs, webhooks, WhatsApp Cloud API and Ruby on Rails.

</details>
