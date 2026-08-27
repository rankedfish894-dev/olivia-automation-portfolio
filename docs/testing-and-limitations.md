# Testing and Limitations

## Test objective

The demo verifies that the workflow can validate inbound messages, classify supported request types, route routine FAQs to an automated-response path, escalate unsupported questions to a guild leader, and identify malformed payloads.

## Test cases

| Test | Input | Expected result |
|---|---|---|
| Routine competition question | Message contains “join” or “competition” | `approved_faq` route and `automated_response` status |
| Onboarding question | Message contains “new” or “started” | `approved_faq` route and `automated_response` status |
| Unknown question | Message does not match an approved routine category | `guild_leader` route and `human_escalation` status |
| Invalid payload | Required message field is empty | `error_log` route and `validation_failed` status |

## Reliability behaviors demonstrated

The workflow uses a stable event identifier, required-field validation, explicit status values, a human escalation route, and a separate validation-error path. These behaviors make the result easier to inspect and maintain than a single unvalidated AI prompt followed by an automatic reply.

## Current limitations

The current export uses a deterministic mock classifier so that the repository can be tested without credentials or paid API calls. It does not send real WhatsApp messages, write to a live Google Sheet, or call Gemini. Those integrations can be added later in a sandbox using restricted credentials.

The mock classifier is intentionally narrow and keyword-based. In a live implementation, the classification step would use a structured Gemini response or another approved model, followed by schema validation, confidence thresholds, approved-answer retrieval, and human escalation for uncertain cases.

The test data uses fictional phone numbers and event identifiers. No production member information should be added to this repository.

## Manual n8n test procedure

1. Import `workflows/community-operations-demo.json` into a test n8n instance.
2. Open the **Twilio Webhook (Demo)** node and copy the test webhook URL.
3. Execute the workflow in test mode.
4. Send one fixture payload from `data/mock-messages.json` with an HTTP POST request.
5. Inspect the output of **Classify Request (Mock AI)** and the final routing node.
6. Repeat the procedure for all four fixtures.
7. Confirm that each observed route and status matches the expected result in the fixture file.

## Production hardening checklist

Before using a similar design with real data, add webhook signature verification, credential storage through n8n credentials, duplicate-event handling, rate-limit protection, retry and dead-letter behavior, structured logging, access controls, retention rules, privacy review, and an explicit human approval policy for sensitive requests.
