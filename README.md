# Olivia Olalere — Community Moderation Portfolio

**Community Moderator · Part-time · Anonymous gaming guild · Discord**

**December 2023–March 2026 · Four-person moderation team**

I supported moderation in a gaming guild’s Discord community and used n8n to assist my moderation work. My experience included following the team’s written escalation procedures for serious reports, keeping sensitive cases out of public chat, and handing final decisions to guild leadership.

## Past employment

The team’s moderation scope included harmful content and real-world threats, scams and account-compromise attempts, targeted harassment and guild conflicts, staff-misconduct complaints, cheating or exploit accusations, and major disputes or ban appeals.

For serious reports, the team procedure focused on limiting further harm, moving discussion to a private staff channel, preserving relevant evidence, recording a concise incident summary, and notifying the appropriate leader. Temporary timeouts were used within the written procedure when needed. Guild leadership retained final authority on major sanctions and appeals.

[Read the anonymized experience and escalation workflow](docs/community-moderation-practice.md)

## Supporting technical portfolio

### Community operations workflow

A separate, sanitized n8n demo that validates and routes fictional support messages. It demonstrates workflow concepts and is not presented as a production system used by the guild.

[Read the workflow case study](docs/community-operations-case-study.md) · [View the workflow evidence](screenshots/community-operations-before-after.png) · [Inspect the n8n export](workflows/community-operations-demo.json)

### Reliable customer-data sync

An offline automation project demonstrating validation, duplicate handling, retry behavior, and operational summaries.

[Read the project](projects/reliable-customer-data-sync/README.md)

## Relevant strengths

- Worked as part of a four-person moderation team in a gaming community.
- Followed written procedures for escalation, evidence handling, and leadership handoff.
- Used n8n to assist moderation work.
- Kept high-impact reports and staff complaints out of public discussion.
- Supported consistent handling of scams, harassment, harmful content, disputes, and appeals.

## Project evidence and tests

The automation projects use synthetic data and are separate from the moderation role. They do not connect to a live community or member accounts.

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

Portfolio focus: **community moderation and online community support**, supported by workflow automation experience.
