![Sebastián Jurado García · AI Automation Engineer · Manizales, Colombia](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/manizales-real.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-linkedin.svg" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-mail.svg" alt="Email"></a>
  <a href="https://github.com/iamjuradx?tab=repositories"><img width="21%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-github.svg" alt="GitHub"></a>
</p>

[Español](https://github.com/iamjuradx)　·　[Try Replay](lab/README.md)　·　[▶ Turno de noche](turno/inicio.md)

I lead operations at **PASIMÉTRICA**. I build automations with Python and n8n, integrate WhatsApp with a CRM and combine AI document extraction with human review.

**My next step is cloud AI engineering.** I want to deploy agents on Azure, evaluate their responses and monitor their behavior in production.

| Payments | Product engineering | Operations |
| :--- | :--- | :--- |
| **COP 50M+ per month** processed by the payment gateway I built for Rocasol. | **3 developers** coordinated on an AI product at Evolución Inteligente. | **20–30 agents** per team under my supervision at Konecta for Simyo Spain. |

## What if the AI and the CRM are both wrong?

This Python demo checks six synthetic invoices against independently labeled totals. Test a ChatGPT response or explore the built-in example. An optional OpenAI API integration is included.

[**Try without an API key ↗**](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb) · [ChatGPT prompt](https://github.com/iamjuradx/iamjuradx/blob/main/eval/prompt.txt) · [Code and tests](https://github.com/iamjuradx/iamjuradx/tree/main/eval)

## KeAI · Ruby on Rails, n8n and custom automation

At **KeAI** I built **Ruby on Rails** modules to import, query and update records. I used **n8n** to orchestrate workflows across WhatsApp Cloud API, the CRM and Google Sheets. I also designed AI agents for sales, collections and logistics.

*Example workflow · n8n routes a WhatsApp event to a CRM or Google Sheets.*

![WhatsApp Cloud API, webhook, n8n, CRM, Google Sheets · Ruby on Rails, AI Agents, Python, JavaScript, REST APIs, Google Apps Script](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-routing.svg)

**Synthetic example** · [JavaScript for n8n](lab/route-n8n.js) · [6 tests](lab/test-route.cjs)

## Five messages. How many events would you store?

[![Replay · Five simulated deliveries, including a duplicate and a conflicting retry](assets/green-replay-console.svg)](lab/README.md)

**Replay** is a small Python experiment. Change the invoice amount or retry count to see which events are stored, flagged or ignored. All data is synthetic.

**[Run in Colab ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Source](lab/replay.py) · [8 tests](lab/test_replay.py)

<details>
<summary><strong>Reveal the edge case</strong></summary>

Three distinct events are stored. The third delivery repeats an earlier message exactly. The last one reuses an ID but changes the amount. Ignoring both as duplicates would hide a discrepancy. The demo keeps the original record and flags the conflict.

</details>

**[Play Turno de noche](turno/inicio.md)** · A three-decision incident simulation in Spanish, playable on GitHub.

## From a message to a case

At **PASIMÉTRICA** I help define requirements, develop and test a CRM for VAT refund requests. It brings WhatsApp conversations, documents and payment status together in one place.

<details>
<summary><strong>Other projects, leadership and education</strong></summary>

- **100% Huevos** · Built a presales workflow that identifies customers within 5 km and initiates outreach.
- **Logistics** · Helped build an AI assistant for daily route planning and delivery prioritization.
- **Emergia** · Automated workforce reports with Google Apps Script, combining CRM, attendance and telephony data.
- **Konecta** · Coordinated training, individual coaching and improvement plans based on service quality metrics.

I study Systems and Telecommunications Engineering at Universidad de Manizales.

</details>

---

© 2026 Juan Sebastián Jurado García · Manizales photo, supplied source — [Festival de la Montaña](https://festivaldelamontana.com/) · [Credits and rights](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
