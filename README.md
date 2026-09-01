# Olivia Olalere — Workflow Automation Portfolio

This repository contains **sanitized portfolio projects** demonstrating workflow automation, CRM-style data integration, AI-assisted routing, reliability controls, and technical debugging. The projects use fictional data and are designed for recruiter review and technical interviews.

## Portfolio projects

### 1. Community Operations Automation Stack

An event-driven n8n workflow that receives a messaging event, validates and normalizes the payload, classifies the request, routes approved routine FAQs to an automated-response path, escalates unsupported questions to a guild leader, detects duplicate events, and records a structured outcome.

**Tools and concepts:** n8n, Twilio-style webhook events, Google Sheets-compatible records, JSON, JavaScript, webhooks, conditional routing, human-in-the-loop escalation, validation, and testing.

[Read the case study](docs/community-operations-case-study.md) · [View the before-and-after evidence](screenshots/community-operations-before-after.png) · [Inspect the n8n export](workflows/community-operations-demo.json)

### 2. Reliable Customer Data Sync Automation

A scheduled API-to-CRM synchronization design demonstrating pagination, schema validation, provider-field normalization, idempotent upserts, retry behavior, rejected-record handling, and offline regression testing.

**Tools and concepts:** n8n workflow structure, JSON fixtures, Python testing, API-to-CRM data contracts, idempotency, retries, validation, and operational summaries.

[Read the project README](projects/reliable-customer-data-sync/README.md) · [View the architecture](projects/reliable-customer-data-sync/docs/architecture.png) · [View offline test results](projects/reliable-customer-data-sync/docs/offline-test-results.png)

## Workflow preview

The image below shows the original/debugging state beside the clean final state of the community-operations workflow. This is a **before-and-after debugging progression**, not two separate production systems. The final workflow remains inactive and uses fictional data only.

![n8n workflow debugging progression](screenshots/community-operations-before-after.png)

## Start here

For the fastest recruiter review, open the two project summaries first, then inspect the supporting evidence:

1. [Community Operations case study](docs/community-operations-case-study.md)
2. [Reliable Customer Data Sync project](projects/reliable-customer-data-sync/README.md)
3. [Debugging case study](docs/debugging-case-study.md)
4. [Testing and limitations](docs/testing-and-limitations.md)
5. [Community Operations n8n export](workflows/community-operations-demo.json)
6. [Customer Data Sync n8n export](projects/reliable-customer-data-sync/workflows/reliable-customer-data-sync-demo.json)
7. [Mock message fixtures](data/mock-messages.json)
8. [Architecture diagram](diagrams/community-operations-architecture.png)

## Technical strengths demonstrated

The projects demonstrate visual workflow design, webhook intake, scheduled automation, API and CRM integration concepts, data normalization, schema validation, conditional routing, human escalation, duplicate-event handling, idempotent synchronization, retry design, offline regression testing, debugging, documentation, and production-hardening awareness.

## How to review safely

The workflow exports can be imported into a test n8n instance. The sample fixtures and offline harnesses require no credentials. The repository does not connect to real Twilio, Gemini, Google Sheets, CRM, customer, or member systems.

For the community-operations demo, run:

```bash
python3 scripts/test_workflow.py
```

For the customer-data-sync demo, run:

```bash
cd projects/reliable-customer-data-sync
python3 scripts/test_sync.py
```

## Data and safety statement

This is a **sanitized portfolio reconstruction**. It contains no real member records, private conversations, production credentials, or confidential organization-specific information. All names, phone numbers, messages, event identifiers, records, and examples are fictional.

## Author

**Olivia Olalere**  
Workflow Automation & CRM Integration Specialist  
Owerri, Nigeria (GMT+1) · Available for remote work
