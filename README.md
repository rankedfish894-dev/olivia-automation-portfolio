# Olivia Olalere — Workflow Automation Portfolio

This repository contains sanitized demonstrations of workflow automation and AI-assisted integrations built for portfolio and interview purposes.

## Featured project

### Community Operations Automation Stack

A reconstructed n8n workflow that receives a messaging event, validates and normalizes the payload, classifies the request, routes approved routine FAQs to an automated-response path, escalates unsupported questions to a guild leader, and records a structured outcome.

**Core technologies:** n8n, Twilio-style webhook events, Google Sheets-compatible records, JSON, JavaScript, and an optional Gemini API classification step.

**Demonstrated capabilities:** webhook handling, data transformation, conditional routing, human-in-the-loop escalation, validation, error paths, documentation, and test design.

## Repository contents

| Path | Description |
|---|---|
| `workflows/community-operations-demo.json` | Sanitized n8n workflow export using a deterministic mock classifier |
| `data/mock-messages.json` | Fictional test fixtures and expected routing outcomes |
| `docs/community-operations-case-study.md` | Business context, architecture, workflow stages, and interview explanation |
| `docs/testing-and-limitations.md` | Test plan, expected results, limitations, and production-hardening checklist |
| `diagrams/` | Original architecture diagrams will be added here |
| `screenshots/` | Screenshots from the recreated demo will be added here |

## How to review the project

Read the case study first, then inspect the workflow export and mock fixtures. The workflow can be imported into a test n8n instance and exercised with the sample payloads. The test and limitations document explains what is implemented, what is simulated, and what would be required before production use.

## Data and safety statement

This is a **sanitized portfolio reconstruction**. It contains no real member records, private conversations, production credentials, or confidential organization-specific information. All phone numbers, messages, event identifiers, and examples are fictional.

## Author

**Olivia Olalere**  
Workflow Automation & Integration Specialist  
Owerri, Nigeria (GMT+1) · Available for remote work
