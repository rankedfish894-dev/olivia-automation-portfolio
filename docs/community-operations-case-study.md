# Community Operations Automation Stack

## Portfolio status

This is a **sanitized portfolio reconstruction** based on a community-operations workflow. It uses fictional records and simulated message events. No real member data, private conversations, production credentials, or organization-specific information is included.

## Business problem

Community leaders were receiving onboarding questions, routine FAQs, and operational requests through messaging channels. Manual copying of information into shared records created inconsistent data, missed updates, and unnecessary administrative work.

## Proposed solution

The workflow uses n8n as the orchestration layer. A Twilio-style inbound message event enters through a webhook, is normalized into a predictable structure, and is classified into a small set of operational categories. Routine FAQ requests receive an automated first-line response. Unknown, sensitive, or low-confidence requests are routed to a guild leader for human follow-up. Structured records are written to a Google Sheets-style data store and execution details are logged for review.

```mermaid
flowchart LR
    A[Twilio inbound message] --> B[n8n Webhook]
    B --> C[Normalize and validate payload]
    C --> D[Classify request and extract JSON]
    D --> E{Known routine FAQ?}
    E -->|Yes| F[Send approved FAQ response]
    E -->|No| G[Escalate to guild leader]
    F --> H[Update member activity record]
    G --> H
    H --> I[Write execution log]
    C --> J[Invalid payload / error route]
    D --> J
```

## Workflow stages

| Stage | Purpose | Portfolio implementation |
|---|---|---|
| Inbound event | Receive a new message | Mock Twilio webhook payload |
| Validation | Confirm required fields exist | n8n Code node logic and test fixtures |
| Normalization | Convert provider-specific data into a stable shape | JavaScript transformation |
| Classification | Identify request type and extract fields | Mock AI classifier with an optional Gemini-compatible branch |
| Decision | Choose an automated reply or escalation | Conditional routing based on intent and confidence |
| Record update | Preserve member and request information | Google Sheets-compatible record structure |
| Escalation | Prevent unsupported AI answers from being sent | Guild-leader notification payload |
| Logging | Support troubleshooting and handover | Structured execution log |

## Example input

```json
{
  "event_id": "evt_demo_001",
  "source": "twilio-sandbox",
  "from": "+234000000001",
  "message": "How do I join the next competition?",
  "received_at": "2026-08-27T10:00:00Z"
}
```

## Example normalized output

```json
{
  "event_id": "evt_demo_001",
  "member_id": "member_demo_001",
  "request_type": "competition_info",
  "confidence": 0.96,
  "needs_human": false,
  "response": "The next competition schedule will be shared by the guild leadership team. Please check the latest community announcement.",
  "status": "automated_response"
}
```

## Human escalation behavior

The AI assistant is not treated as authoritative. If it cannot identify the request, has insufficient confidence, or encounters a question outside the approved FAQ set, the workflow does not invent an answer. It creates an escalation record containing the sanitized message, category, timestamp, and reason for escalation, then routes the request to an acting guild leader.

## Reliability and data-quality controls

The reconstructed design includes required-field validation, a stable event identifier for duplicate detection, explicit automated-versus-human status values, an error route for malformed payloads, and a manual fallback. These controls are included because a workflow that produces a reply but loses the corresponding operational record is not reliable enough for real use. The Google Sheets/member-activity record and execution-log structures described in this case study are proposed output-contract behavior in the portfolio reconstruction; the current n8n export does not connect to Google Sheets or write live member records.

## Tools used

The primary tools are **n8n, Twilio-style webhook events, Google Sheets-style records, JavaScript transformations, JSON, and optional Gemini API classification**. The portfolio version uses mock data and simulated external responses so that it can be demonstrated without exposing credentials or personal information.

## Interview explanation

> I used n8n as the orchestration layer. Incoming messaging events were normalized and validated before classification. Routine requests followed an approved response path, while unknown or unsupported questions were escalated to a human guild leader. I kept the operational record separate from the response logic and added error handling, structured statuses, and a fallback path so that an AI failure would not silently lose a member request.

## Honest scope statement

This repository demonstrates the workflow architecture, data model, routing logic, tests, and documentation. It is not presented as a live production connection to Twilio or Google Sheets unless those integrations are explicitly configured and tested in a separate sandbox.


## Verified demo execution

I imported the workflow into my Tissuepaper n8n Cloud workspace and tested it using fictional Twilio-style webhook payloads. The first execution exposed a realistic integration issue: provider payload field names did not match the classifier’s expected normalized field. The workflow was then corrected to map `Body`, `Message`, and `text` into a stable `message` field, map `From` into `sender`, and safely handle missing message content.

After the fix, I reran the workflow and confirmed HTTP 200 responses for a routine FAQ request, an unsupported question, and an invalid payload. The FAQ request reached the automated-response branch, the unsupported question reached the guild-leader escalation branch, and the invalid request reached the validation-error branch without crashing. This test session is evidence of a working sanitized demonstration, not a claim of a live production Twilio or Google Sheets deployment.
