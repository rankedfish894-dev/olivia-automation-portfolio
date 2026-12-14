# Olivia Olalere — Community Moderation Portfolio

**Portfolio focus:** entry-level community moderation and online community support, with workflow automation as a supporting skill.

This portfolio brings together fictional moderation practice scenarios and a tested community-operations workflow. It is intended to show clear written communication, consistent rule application, careful escalation, documentation, and interest in reliable community support. It does not claim paid moderation experience or represent fictional scenarios as client work.

## Start with the moderation samples

### Community moderation practice case study

A set of fictional situations showing how I would assess reports, apply written rules, respond calmly, protect privacy, document decisions, and escalate safety concerns. These are practice exercises, not real incidents or prior employment.

[Read the moderation practice case study](docs/community-moderation-practice.md)

### Community operations workflow

A sanitized n8n demo that validates and routes incoming community messages. It sends only a routine, approved FAQ response in the demo logic and routes unsupported requests to a human. It demonstrates support operations, not automated moderation or real-time community enforcement.

[Read the workflow case study](docs/community-operations-case-study.md) · [View the workflow evidence](screenshots/community-operations-before-after.png) · [Inspect the n8n export](workflows/community-operations-demo.json)

### Reliable customer-data sync

An offline automation project that demonstrates validation, duplicate handling, retry behavior, and operational summaries. It supports the portfolio’s focus on careful records and dependable handovers.

[Read the project](projects/reliable-customer-data-sync/README.md)

## Relevant skills shown

- Apply a written rule to a specific behavior and explain the action without escalating conflict.
- Use neutral, respectful language in public replies.
- Refer uncertain, sensitive, or safety-related cases to a human lead.
- Keep case notes factual and limited to information needed for follow-up.
- Test workflows against ordinary, unsupported, invalid, and duplicate inputs.
- Distinguish a demo, a proposed integration, and a live system.

The moderation examples are fictional exercises. The automation demos use synthetic data and do not connect to live communities, member accounts, or production moderation systems.

## Technical project evidence

- [Community operations case study](docs/community-operations-case-study.md)
- [Debugging case study](docs/debugging-case-study.md)
- [Testing and limitations](docs/testing-and-limitations.md)
- [Community operations workflow export](workflows/community-operations-demo.json)
- [Mock message fixtures](data/mock-messages.json)
- [Community operations architecture](diagrams/community-operations-architecture.png)

Run the offline community-operations tests from the repository root:

```bash
python3 scripts/test_workflow.py
```

Run the offline customer-data-sync tests:

```bash
cd projects/reliable-customer-data-sync
python3 scripts/test_sync.py
```

## About

**Olivia Olalere** · Owerri, Nigeria (GMT+1) · Available for remote work

Portfolio positioning: **Community moderation and online community support candidate**. Workflow automation and CRM integration are supporting technical interests.
