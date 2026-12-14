# Debugging case study: provider payload mapping

## Problem

The community-operations demo accepts messages in several sample shapes. The downstream classifier expects a normalized `message` field. Provider-style payloads can instead use fields such as `Body`, `Message`, or `text`. If normalization misses the field, classification can receive an empty value.

This is a sanitized portfolio example using fictional payloads. It is not a claim of a live production integration.

## Cause and correction

The input format and the classifier’s internal data contract must agree. The workflow’s normalization logic maps supported message aliases into one stable field, maps sender and event identifiers when present, and routes missing message text to a validation-error path. The classifier also handles the normalized text defensively.

## Local verification

The offline test harness checks normal questions, unsupported questions, invalid or missing message text, and repeated event IDs. Run `python3 scripts/test_workflow.py` from the repository root. The harness uses synthetic fixtures and does not contact n8n Cloud or any external service.

## What I learned

Workflow inputs need validation at the boundary. Normalizing provider-specific fields makes later steps easier to reason about. Tests should cover both expected inputs and failure cases so missing data does not silently produce a misleading response.

## Interview explanation

> The workflow expects a stable `message` field, while inbound sources may use different field names. I mapped the supported aliases during normalization, added a guard for missing text, and used offline tests to check the FAQ, escalation, validation, and duplicate paths.

## Scope

The classifier is deterministic and mock-based. The export does not connect to Twilio, Gemini, Google Sheets, or a live community. The tests verify the local demo logic only.
