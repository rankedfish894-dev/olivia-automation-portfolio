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
| Duplicate event | A previously processed `event_id` is received again | `duplicate_log` route and `duplicate_ignored` status; no second response |

## Reliability behaviors demonstrated

The workflow uses a stable event identifier, required-field validation, explicit status values, a human escalation route, and a separate validation-error path. Google Sheets/member-activity logging is represented as a proposed output contract; no live sheet or member record is written by the exported workflow. These behaviors make the result easier to inspect and maintain than a single unvalidated AI prompt followed by an automatic reply.

## Current limitations

The current export uses a deterministic mock classifier and a demo-only duplicate-event guard so that the repository can be tested without credentials or paid API calls. It does not send real WhatsApp messages, write to a live Google Sheet, or call Gemini. Those integrations can be added later in a sandbox using restricted credentials.

The mock classifier is intentionally narrow and keyword-based. In a live implementation, the classification step would use a structured Gemini response or another approved model, followed by schema validation, confidence thresholds, approved-answer retrieval, and human escalation for uncertain cases.

The test data uses fictional phone numbers and event identifiers. No production member information should be added to this repository.

## Offline regression test

Run the self-contained test harness from the repository root:

```bash
python3 scripts/test_workflow.py
```

The harness reads only `data/mock-messages.json`, uses synthetic payloads, and verifies the expected route and status for each fixture plus a repeated event ID. It does not contact n8n Cloud or any external integration.

## Manual n8n test procedure

1. Import `workflows/community-operations-demo.json` into a test n8n instance.
2. Open the **Twilio Webhook (Demo)** node and copy the test webhook URL.
3. Execute the workflow in test mode.
4. Send one fixture payload from `data/mock-messages.json` with an HTTP POST request.
5. Inspect the output of **Classify Request (Mock AI)** and the final routing node.
6. Repeat the procedure for all four fixtures.
7. Confirm that each observed route and status matches the expected result in the fixture file.
8. To test idempotency, submit the same event ID twice and confirm that the second event follows the duplicate-log path without sending a second response.

## Production hardening checklist

Before using a similar design with real data, add webhook signature verification, credential storage through n8n credentials, duplicate-event handling, rate-limit protection, retry and dead-letter behavior, structured logging, access controls, retention rules, privacy review, and an explicit human approval policy for sensitive requests.


## Verified n8n test session

I imported the sanitized workflow into my Tissuepaper n8n Cloud workspace and tested it with fictional webhook requests. The first FAQ test exposed a field-mapping issue: the classifier assumed a normalized `message` field, while the simulated Twilio-style payload used `Body` and `From`. The workflow was hardened to accept common Twilio casing and to guard against missing message text before classification.

| Test case | Input | Expected route | Observed result |
|---|---|---|---|
| Routine FAQ | `Body: How do I join the community?` | Automated FAQ response | After the fix, I reran the workflow and confirmed an HTTP 200 response; it completed and produced one item on the FAQ branch. |
| Unknown question | `Body: Can you help me with a question outside the FAQ?` | Guild-leader escalation | After I reran the workflow, it returned HTTP 200 without the previous classifier error and routed the request through the escalation branch. |
| Invalid payload | No `Body` field | Validation error | After I reran the workflow, it returned HTTP 200 without crashing and followed the validation path. |

The workflow remains inactive. The test listener was used only for one-call webhook tests, and the payloads contained fictional phone numbers and message IDs. The current demo uses deterministic mock classification rather than a live LLM, Twilio account, or Google Sheets credential. Those integrations should be added only in a separate test environment.
