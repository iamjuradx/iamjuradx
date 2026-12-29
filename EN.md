![Sebastián Jurado · AI Automation Engineer](https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/cover.svg)

<p align="center">
  <a href="https://www.linkedin.com/in/sebastianjuradx1998/"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/connect.svg" width="150" alt="LinkedIn"></a>
  <a href="mailto:juansebastianjuradogarcia@gmail.com"><img src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contact.svg" width="150" alt="Email"></a>
</p>

I lead operations at **PASIMÉTRICA**. When an incident recurs in our VAT refund CRM, I trace it with the team, agree on a fix and test it against the case that failed.

We found **8 discrepancies across 48 UPME records** when we checked them against their invoices. That’s why I choose an independent reference before automating a check.

**[Try six cases in Spanish →](https://github.com/iamjuradx/iamjuradx/blob/main/eval/reto.md)**　·　[Experience](#experience)　·　[Español](https://github.com/iamjuradx)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-en-dark.svg">
  <img width="100%" alt="Up to 30 agents at Konecta, three developers at KeAI, 180+ orders in the CRM and 26 learning cards in Senderos." src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/results-en-light.svg">
</picture>

## Two automation decisions

Reproducible examples using synthetic data. All amounts are in Colombian pesos.

### When to trust an extracted total

I score the extraction against the invoice total. Using the CRM alone would give the wrong verdict in both cases.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-en-dark.svg">
  <img alt="F01 matches the CRM but is off by COP 720,000. F04 correctly reads 72 million." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/contrast-en-light.svg">
</picture>

**F01** · The extraction matches the CRM, but two transposed digits hide a **COP 720,000** error.

**F04** · The extraction is correct. The CRM records a 12 million installment as the invoice total. I would check that field before changing the model.

**[Run all six cases](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/eval/demo.ipynb)** · [Evaluate a ChatGPT response](https://github.com/iamjuradx/iamjuradx/blob/main/eval/README.md) · [View code](https://github.com/iamjuradx/iamjuradx/blob/main/eval/check.py)

### When to ignore a retry

Replay keeps the first message for each ID and checks the payload before discarding a retry.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-en-dark.svg">
  <img alt="Five deliveries, three stored IDs, one duplicate and one conflict." width="100%" src="https://raw.githubusercontent.com/iamjuradx/iamjuradx/main/assets/events-en-light.svg">
</picture>

**W-42** arrives twice unchanged, so I store it once. **W-41** returns one million lower. I keep the original amount and flag the conflict. The in-memory record resets after each run.

**[Change an amount and replay](https://colab.research.google.com/github/iamjuradx/iamjuradx/blob/main/lab/replay.ipynb)** · [Inspect the logic](https://github.com/iamjuradx/iamjuradx/blob/main/lab/replay.py) · [View tests](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)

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

I oversee support, prioritize incidents and test forms and calculation rules for VAT refund requests. I automate steps in appointment scheduling and request tracking with n8n, Apps Script and REST APIs.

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

I study Systems and Telecommunications Engineering at Universidad de Manizales. I’ve completed seven semesters with a 4.16 out of 5 average. My university labs included emulated AWS services (S3 and DynamoDB), Zabbix and Wazuh. My next goal is deploying and monitoring AI applications on Azure.

## Automated tests

[![Portfolio labs](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml/badge.svg?branch=main)](https://github.com/iamjuradx/iamjuradx/actions/workflows/labs.yml)

[7 · Extraction](https://github.com/iamjuradx/iamjuradx/blob/main/eval/test_check.py)　·　[8 · Replay](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test_replay.py)　·　[6 · n8n](https://github.com/iamjuradx/iamjuradx/blob/main/lab/test-route.cjs)

GitHub Actions [checks the graphics](https://github.com/iamjuradx/iamjuradx/blob/main/evidence.py) against the same fixtures used by the labs.

---

© 2026 Juan Sebastián Jurado García · [Credits and rights](https://github.com/iamjuradx/iamjuradx/blob/main/CREDITS.md)
