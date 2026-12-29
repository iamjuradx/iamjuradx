![Sebastián Jurado · AI Automation Engineer](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cover.svg?v=night1)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998/"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/connect.svg" width="150" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contact.svg" width="150" alt="Email"></a>
</p>

I lead operations at **PASIMÉTRICA**, where I define requirements and test the VAT refund CRM. I’ve audited **over 180 orders**. In a review of 48 UPME records, I found **8 discrepancies** against the original invoices.

That review inspired the first lab below. What happens when an AI extraction and the CRM agree on the wrong amount?

**[Try six cases in Spanish →](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)**　·　[Experience](#experience)　·　[Español](https://github.com/iamjuradx)

## Invoice extraction

I use the original invoice to check both systems. Both labs use fictional data and amounts in Colombian pesos.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-en-dark.svg">
  <img alt="F01 matches the CRM but is off by COP 720,000. F04 correctly reads 72 million." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-en-light.svg">
</picture>

**F01** · The extraction matches the CRM, but two transposed digits hide a **COP 720,000** error.

**F04** · The extraction is correct. The CRM records a 12 million installment as the invoice total. I would check that field before changing the model.

**[Run all six cases](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb)** · [Evaluate a ChatGPT response](https://github.com/iamjuradx/iamjuradx/blob/main/eval/README.md) · [View code](https://github.com/iamjuradx/iamjuradx/blob/main/eval/check.py)

## Webhook retries

Replay receives five deliveries and stores three unique events. A repeated ID alone doesn't tell us whether the content changed.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-en-dark.svg">
  <img alt="Five deliveries, three stored IDs, one duplicate and one conflict." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-en-light.svg">
</picture>

**W-42** is an exact retry. **W-41** returns with a lower amount, so I flag the conflict and keep the first value. [The retry test](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py#L14-L17) sends the same event 100 times and checks that only one entry remains. State lasts for one run.

**[Change an amount and replay](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Inspect the logic](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py)

## Tools in practice

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-python-d.svg"><img alt="Python" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-python.svg" height="28" align="absmiddle"></picture> &nbsp; I compare extracted amounts with independent labels and count false matches.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-n8n-d.svg"><img alt="n8n" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-n8n.svg" height="28" align="absmiddle"></picture> &nbsp; I connected WhatsApp Cloud API to the CRM and Google Sheets at KE.AI.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-rails-d.svg"><img alt="Ruby on Rails" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-rails.svg" height="28" align="absmiddle"></picture> &nbsp; I built modules to import, retrieve and update records.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-javascript-d.svg"><img alt="JavaScript" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-javascript.svg" height="28" align="absmiddle"></picture> &nbsp; My [sample node](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) distinguishes missing amounts from invalid ones.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-googleappsscript-d.svg"><img alt="Apps Script" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-googleappsscript.svg" height="28" align="absmiddle"></picture> &nbsp; I automated telephony and CRM reporting to track service levels at Emergia.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-docker-d.svg"><img alt="Docker" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-docker.svg" height="28" align="absmiddle"></picture> &nbsp; I ran containerized services on Ubuntu Server in university labs.

<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-git-d.svg"><img alt="Git" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/skill-git.svg" height="28" align="absmiddle"></picture> &nbsp; On Senderos de Saberes we worked on separate branches and reviewed previews on Vercel.

<details>
<summary><strong>Follow a message through n8n</strong></summary>

This diagram shows how a WhatsApp webhook can route data to a CRM or Google Sheets. The lab’s JavaScript node classifies simulated amounts before routing.

![WhatsApp → n8n → CRM / Google Sheets](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/flow.svg)

[Inspect the node](https://github.com/iamjuradx/iamjuradx/blob/main/lab/route-n8n.js) · [See all six tests](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

</details>

<a name="experience"></a>

## Experience and leadership

<details>
<summary><strong>PASIMÉTRICA</strong> · Operations Lead · 2026 – Present</summary>

I investigate recurring incidents and retest the failing case after each fix. I automate steps in appointment scheduling and request tracking with n8n, Apps Script and REST APIs.

</details>

<details>
<summary><strong>Emergia</strong> · Workforce Management Analyst · 2026</summary>

I forecast demand, scheduled shifts and configured service-level alerts using telephony and CRM data.

</details>

<details>
<summary><strong>KE.AI · Evolución Inteligente</strong> · AI Product Engineer · 2025</summary>

I coordinated three developers and designed AI agents for sales, collections and logistics. I helped automate payment validation for Rocasol, whose gateway processed over COP 50 million per month.

The 100% Huevos presales app identified customers within 5 km. Our logistics assistant suggested routes and prioritized daily deliveries.

</details>

<details>
<summary><strong>Konecta</strong> · Operations Supervisor · 2021 – 2025</summary>

I supervised teams of 20–30 agents supporting Simyo Spain and coordinated technical escalations. I used first-contact resolution and average handling time to guide individual coaching.

</details>

## Education and learning

**Senderos de Saberes** · I work with a teammate on a learning app for areas with limited connectivity. The prototype organizes 26 plant cards across two levels. Local storage preserves progress and a service worker caches resources for offline use.

I study Systems and Telecommunications Engineering at Universidad de Manizales. I’ve completed seven semesters with a 4.16 out of 5 average. My university labs included emulated AWS services (S3 and DynamoDB), Zabbix and Wazuh.

---

[![Portfolio labs](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml/badge.svg?branch=main)](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml)

[7 · Extraction](https://github.com/iamjuradx/iamjuradx/blob/main/eval/test_check.py)　·　[8 · Replay](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)　·　[6 · n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

GitHub Actions [checks the graphics](https://github.com/iamjuradx/iamjuradx/blob/main/evidence.py) against the same fixtures used by the labs.

---

© 2026 Juan Sebastián Jurado García · [Credits and rights](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
