![Sebastián Jurado · AI Automation Engineer](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cover.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998/"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/connect.svg" width="150" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contact.svg" width="150" alt="Email"></a>
</p>

I lead operations at **PASIMÉTRICA**. I help build a VAT refund workflow that brings WhatsApp conversations, documents and payment status together for each case.

I work with **AI agents, REST APIs and webhooks**. I’m especially interested in how systems decide when a result needs human review.

**[Try six cases in Spanish →](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)**　·　[Experience](#experience)　·　[Español](https://github.com/iamjuradx)

## Tools and experience

| Tools | How I’ve used them |
| --- | --- |
| ![Python](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-python.svg) ![AI Agents](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-ai.svg) | I designed sales and collections agents. In my Python lab, I evaluate totals extracted from synthetic invoices. |
| ![n8n](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-n8n.svg) ![WhatsApp API](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-whatsapp.svg) | At KeAI, I connected WhatsApp to the CRM and Google Sheets to update records. |
| ![Ruby on Rails](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-rails.svg) ![REST APIs](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-rest.svg) | I built modules for reading and updating records and integrated applications through APIs. |
| ![JavaScript](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-javascript.svg) ![Apps Script](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-googleappsscript.svg) | At Emergia, I automated operations reporting using telephony and CRM data. |
| ![RPA](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-code.svg) | I automated repetitive steps in appointment scheduling and request tracking. |
| ![Docker](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-docker.svg) ![Ubuntu](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-ubuntu.svg) | In university labs, I configured Linux services and ran applications in containers. |
| ![Git](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-git.svg) ![Vercel](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-vercel.svg) | I worked with development branches and preview deployments for the Senderos de Saberes mobile web app. |
| ![Team Lead](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/tag-team.svg) | I coached agents at Konecta and coordinated product development at KeAI. |

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-en-dark.svg">
  <img width="100%" alt="Up to 30 agents at Konecta, three developers at KeAI, 180+ orders in the CRM and 26 learning cards in Senderos." src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-en-light.svg">
</picture>

## Automation labs

### 01 · What if the AI and the CRM make the same mistake?

I check extracted totals against independent labels on six synthetic invoices. In the first case, two transposed digits hide a **COP 720,000** discrepancy.

[![Simulated invoice, AI extraction and CRM comparison](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/invoice-en.svg)](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)

**[Run without a key ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb)** · [Test a ChatGPT response](https://github.com/iamjuradx/iamjuradx/blob/main/eval/README.md) · [Python](https://github.com/iamjuradx/iamjuradx/blob/main/eval/check.py)

### 02 · Would you store the same message twice?

Replay processes five deliveries in memory. One is an identical retry. Another reuses an ID with a different amount. That change needs review.

[![Replay · Python · MATCH, REVIEW, DUPLICATE, MISSING, CONFLICT](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/green-replay-console.svg)](https://github.com/iamjuradx/iamjuradx/tree/main/lab)

**[Change the amounts ↗](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Python](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py) · [Tests](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)

<details>
<summary><strong>03 · Follow a message through n8n</strong></summary>

This diagram shows how a WhatsApp webhook can route data to a CRM or Google Sheets. The lab’s JavaScript node classifies simulated amounts before routing.

![WhatsApp → n8n → CRM / Google Sheets](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/flow.svg)

[Inspect the node](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) · [See all six tests](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

</details>

<a name="experience"></a>

## Experience and leadership

<details>
<summary><strong>PASIMÉTRICA</strong> · Operations Lead · 2026 – Present</summary>

I gather requirements, contribute to CRM development and testing, and coordinate document reviews and incident follow-up.

</details>

<details>
<summary><strong>Emergia</strong> · Workforce Management Analyst · 2026</summary>

I automated Google Sheets reports with Apps Script and combined telephony and CRM data for scheduling and operational monitoring.

</details>

<details>
<summary><strong>KeAI · Evolución Inteligente</strong> · AI Product Engineer · 2025</summary>

I coordinated three developers and designed agents for sales, collections and logistics. I built Ruby on Rails modules and integrated WhatsApp Cloud API with the CRM and Google Sheets using n8n.

</details>

<details>
<summary><strong>Konecta</strong> · Operations Supervisor · 2021 – 2025</summary>

I supervised teams of 20–30 agents for Simyo Spain and used first-contact resolution, handling time and customer satisfaction to guide individual coaching.

</details>

## Education and learning

**Senderos de Saberes** · I work with a teammate on a learning app for areas with limited connectivity. The prototype organizes 26 plant cards across two levels. Local storage preserves progress and a service worker caches resources for offline use.

I study Systems and Telecommunications Engineering at Universidad de Manizales. My infrastructure labs use Ubuntu and Docker. My next goal is to deploy and monitor AI applications on Microsoft Azure.

## Automated tests

[![Portfolio labs](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml/badge.svg?branch=main)](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml)

[7 · Extraction](https://github.com/iamjuradx/iamjuradx/blob/main/eval/test_check.py)　·　[8 · Replay](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)　·　[6 · n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

The tests use synthetic inputs and simulated responses. You can run them without credentials.

---

© 2026 Juan Sebastián Jurado García · [Credits and rights](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
