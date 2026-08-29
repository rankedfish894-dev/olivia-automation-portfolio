# Reliable Customer Data Sync Automation

## Portfolio status

I built this as a **sanitized, offline portfolio project** demonstrating a scheduled API-to-CRM synchronization workflow. I use fictional records, local JSON fixtures, and deterministic logic so the project does not connect to a real API, CRM, n8n Cloud workspace, customer account, or production dataset.

## Business problem

Teams often need to keep a CRM aligned with records from an external lead or customer system. A reliable sync must fetch every page, validate the response, normalize provider-specific fields, avoid duplicate records, distinguish new from changed records, and produce an execution summary that an operator can review.

## My solution

I designed the workflow to run once per day, fetch paginated source records, validate required fields, normalize them into a stable CRM schema, perform idempotent upserts, and report created, updated, unchanged, rejected, retried, and failed records.

```mermaid
flowchart LR
    A[Daily schedule] --> B[Fetch paginated API]
    B --> C[Validate and normalize]
    C --> D{Valid record?}
    D -->|Yes| E[Idempotent CRM upsert]
    D -->|No| F[Reject and log reason]
    E --> G[Generate sync summary]
    F --> G
```

## Repository contents

| Path | Purpose |
|---|---|
| `workflows/reliable-customer-data-sync-demo.json` | Importable sanitized n8n workflow export |
| `data/mock-api-pages.json` | Two-page synthetic API response with ten fictional records |
| `scripts/test_sync.py` | Offline regression harness with no credentials required |
| `docs/architecture-and-interview-notes.md` | Design explanation and interview talking points |
| `docs/architecture.mmd` | Source for the architecture diagram |
| `docs/architecture.png` | Rendered architecture overview |
| `docs/offline-test-results.png` | Offline test-result screenshot |
| `docs/sync-run-summary.png` | Synthetic execution-summary screenshot |
| `docs/n8n-canvas-screenshot.webp` | Screenshot of the isolated n8n canvas using mock data only |

## Verify safely offline

From this directory, run:

```bash
python3 scripts/test_sync.py
```

My test harness verifies pagination, one simulated transient retry, creation of new records, updating a changed record, unchanged records on an idempotent rerun, rejection of an invalid record, and the absence of final failures. Retry behavior is intentionally test-harness-only because my exported workflow uses local mock pages rather than a live API request node.

Expected output includes:

```text
PASS  initial_sync
PASS  idempotent_rerun
PASS  invalid_record
```

## Implemented versus simulated

| Capability | Status |
|---|---|
| Daily schedule structure | Implemented in the n8n export |
| Paginated source retrieval | Demonstrated with local mock pages |
| Schema validation and normalization | Implemented |
| Idempotent upsert behavior | Implemented with demo static data / offline mock store |
| Retry behavior | Demonstrated in the offline harness only; the exported workflow documents the handoff but does not call a live API |
| CRM persistence | Simulated; no live CRM is connected |
| External API authentication | Intentionally excluded |
| Customer/member data | Fictional test data only |

## Production hardening

Before I would use a similar workflow with real data, I would add authenticated API requests, secret storage through the automation platform’s credential manager, durable idempotency storage, pagination limits, timeouts, exponential backoff, dead-letter handling, structured logs, alerting, access controls, retention rules, schema versioning, and a reconciliation process for records deleted or archived at the source.

## Interview explanation

> I designed a scheduled synchronization workflow that treats the source API and CRM as separate systems with an explicit internal contract. The workflow validates and normalizes every record before an idempotent upsert. It distinguishes created, updated, unchanged, and rejected records, handles a transient page-fetch failure through retry logic, and produces a summary for operational review. The repository is intentionally offline and synthetic so the design can be demonstrated without connecting to customer data or exposing credentials.

## Visual evidence

### Architecture overview

![Scheduled customer data synchronization architecture](docs/architecture.png)

### Offline test results

![Offline synchronization test results](docs/offline-test-results.png)

### Sample run summary

![Synthetic synchronization run summary](docs/sync-run-summary.png)

### n8n canvas

![Isolated n8n canvas for the customer data sync workflow](docs/n8n-canvas-screenshot.webp)

This screenshot was captured from the isolated `notfirstname` n8n workspace. The workflow uses mock data only and is not connected to a live API, CRM, or customer dataset.
