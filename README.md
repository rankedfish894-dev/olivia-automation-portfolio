# Olivia Olalere — Workflow Automation Portfolio

I built this portfolio to showcase sanitized demonstrations of workflow automation and AI-assisted integrations for interviews and professional opportunities.

## Portfolio projects

### 1. Community Operations Automation Stack

I reconstructed an n8n workflow that receives a messaging event, validates and normalizes the payload, classifies the request, routes approved routine FAQs to an automated-response path, escalates unsupported questions to a guild leader, and records a structured outcome.

**Core technologies:** n8n, Twilio-style webhook events, Google Sheets-compatible records, JSON, JavaScript, and an optional Gemini API classification step.

**Demonstrated capabilities:** webhook handling, data transformation, conditional routing, human-in-the-loop escalation, validation, error paths, documentation, and test design.

### 2. Reliable Customer Data Sync Automation

I built a privacy-safe scheduled synchronization workflow that fetches paginated source records, validates and normalizes them, performs idempotent CRM-style upserts, handles a simulated transient retry, and generates an execution summary.

**Core technologies:** n8n, scheduled triggers, JSON fixtures, JavaScript, Python, schema validation, idempotency, and synthetic CRM records.

**Demonstrated capabilities:** scheduled execution, pagination, data transformation, record reconciliation, create/update/unchanged classification, rejection handling, retry design, offline regression testing, and operational reporting.

[Open the synchronization project](projects/reliable-customer-data-sync/README.md)

## Workflow preview

The screenshot below was captured from the recreated workflow in the Tissuepaper n8n workspace. It shows the visual, drag-and-drop workflow structure. The demo remains inactive and uses fictional data only.

![Community Operations Automation Demo in n8n](screenshots/community-operations-n8n-final.png)

## Start here

For the fastest recruiter review, open these files in order:

1. [Community Operations case study](docs/community-operations-case-study.md) — the business problem, architecture, workflow stages, and interview explanation.
2. [n8n workflow export](workflows/community-operations-demo.json) — the importable sanitized workflow.
3. [Debugging case study](docs/debugging-case-study.md) — the failure, root cause, fix, and verified retest evidence.
4. [Testing and limitations](docs/testing-and-limitations.md) — the test plan, verified test session, limitations, and production-hardening considerations.
5. [Mock message fixtures](data/mock-messages.json) — the fictional inputs and expected routes.
6. [Architecture diagram](diagrams/community-operations-architecture.png) — the original system overview.
7. [Reliable Customer Data Sync project](projects/reliable-customer-data-sync/README.md) — the scheduled API-to-CRM synchronization case study.

## Verify safely offline

This repository is intentionally disconnected from real messaging, spreadsheet, AI, and community accounts. It can be checked using only fictional local fixtures:

```bash
python3 scripts/test_workflow.py
```

The offline harness covers routine FAQ routing, onboarding, unsupported requests, malformed payloads, missing message content, and duplicate event IDs. It does not contact Twilio, WhatsApp, Google Sheets, Gemini, n8n Cloud, or any other external service.

## Implemented versus simulated

| Capability | Status |
|---|---|
| Webhook structure | Implemented in the n8n export |
| Payload validation and normalization | Implemented |
| FAQ and escalation routing | Implemented with deterministic mock logic |
| Duplicate-event guard | Implemented as a demo-only n8n static-data check and covered by offline tests |
| Twilio/WhatsApp message delivery | Simulated; not connected |
| Google Sheets persistence | Proposed integration; not connected |
| Gemini classification | Optional design path; not connected |
| Production credentials and member data | Intentionally excluded |

## Before production

A real deployment would require webhook signature verification, managed credentials, durable idempotency storage, retries and dead-letter handling, rate limiting, structured logging, monitoring, access controls, retention rules, privacy review, and an explicit human-approval policy for sensitive requests. These are intentionally documented as production-hardening requirements rather than connected to this portfolio repository.

## Repository contents

| Path | Description |
|---|---|
| `workflows/community-operations-demo.json` | Sanitized n8n workflow export using a deterministic mock classifier |
| `data/mock-messages.json` | Fictional test fixtures and expected routing outcomes, including edge cases |
| `docs/community-operations-case-study.md` | Business context, architecture, workflow stages, and interview explanation |
| `docs/testing-and-limitations.md` | Test plan, expected results, limitations, and production-hardening checklist |
| [`diagrams/community-operations-architecture.png`](diagrams/community-operations-architecture.png) | Original architecture diagram |
| [`screenshots/community-operations-n8n-final.png`](screenshots/community-operations-n8n-final.png) | Clean screenshot captured from the final single-workflow n8n canvas |
| [`docs/debugging-case-study.md`](docs/debugging-case-study.md) | Debugging incident, root cause, fix, and retest evidence |
| `scripts/test_workflow.py` | Self-contained offline regression harness; no credentials required |

## How to review the project

Read the case study first, then use the direct links in the **Start here** section to inspect the screenshot, workflow export, mock fixtures, and testing evidence. The workflow can be imported into a test n8n instance and exercised with the sample payloads. The testing document explains what is implemented, what is simulated, and what would be required before production use.

## Data and safety statement

This is a **sanitized portfolio reconstruction**. It contains no real member records, private conversations, production credentials, or confidential organization-specific information. All phone numbers, messages, event identifiers, and examples are fictional.

## Author

**Olivia Olalere**  
Workflow Automation & Integration Specialist  
Owerri, Nigeria (GMT+1) · Available for remote work
