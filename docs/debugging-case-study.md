# Debugging Case Study: Provider Payload Mapping

## Context

The community-operations demo uses an n8n webhook to receive a Twilio-style inbound message, normalize the provider payload, classify the request, and route it either to an approved FAQ response or to a guild leader for human follow-up.

This case study documents a deliberate test failure and the corrective work. The workflow is a sanitized portfolio reconstruction using fictional data; it is not presented as a live production integration.

## Symptom

The first routine FAQ test returned an execution error in the `Classify Request (Mock AI)` node. The node attempted to call `toLowerCase()` on a missing value.

| Observation | Meaning |
|---|---|
| Webhook request returned HTTP 200 | The test listener accepted the inbound request. |
| Validation node completed | The workflow reached normalization successfully. |
| Classification node failed | The classifier did not receive the field name it expected. |
| Error referenced an undefined value | The normalized `message` field was absent for the provider-style payload. |

## Root cause

The test request used Twilio-style field names, including `Body`, `From`, and `MessageSid`. The classifier expected the earlier normalization step to provide a lowercase `message` field. The normalization logic only read `message`, so the provider payload and the internal workflow schema were inconsistent.

This is a common integration boundary problem: external services often use their own field names and casing, while downstream workflow nodes require a stable internal contract.

## Fix

The normalization node was updated to accept the provider-style aliases and convert them into a stable internal schema. It now checks `message`, `Message`, `Body`, and `text` for message content; maps `From` into `sender`; maps `MessageSid` into the event identifier; and returns a validation-failure record when no message content is present.

The classifier was also made defensive by converting the normalized message to a trimmed string before applying text matching. This prevents a missing field from causing an unhandled runtime exception.

## Retest evidence

After the correction, I imported the workflow into a clean n8n workflow and exercised it with fictional payloads.

| Test | Expected behavior | Result |
|---|---|---|
| Routine FAQ | Route to automated FAQ response | Completed successfully with HTTP 200. |
| Unsupported question | Route to guild-leader escalation | Completed successfully with HTTP 200. |
| Missing message field | Route to validation error | Completed successfully without a classifier crash. |

## Engineering lesson

The important lesson is that automation reliability depends on explicit contracts between nodes, not only on whether the happy path works. A maintainable workflow validates external input at the boundary, normalizes it into a stable internal shape, handles missing values defensively, and tests both successful and failure routes.

## Interview explanation

> The first webhook test failed in the classifier because the simulated Twilio payload used `Body` while the downstream node expected `message`. I traced the error to the boundary between the webhook and the classifier, expanded the normalization mapping to support the provider field names, added a missing-value guard, and retested the FAQ, escalation, and invalid-payload paths. The final workflow handled all three cases without crashing.

## Scope and limitations

The test uses a deterministic mock classifier and fictional records. No real Twilio credentials, member data, Gemini calls, or production systems are connected. In a production implementation, I would add webhook signature verification, schema validation, duplicate-event protection, credential management, structured logs, retries, rate-limit handling, and monitoring.
