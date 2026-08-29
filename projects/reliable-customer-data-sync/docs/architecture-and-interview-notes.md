# Architecture and Interview Notes

## System contract

The source API owns the external record identifier and update timestamp. The synchronization workflow converts provider fields into the following internal contract:

| Field | Meaning | Validation |
|---|---|---|
| `external_id` | Stable source-system identifier | Required and unique per run |
| `email` | Normalized contact email | Required and lowercased |
| `full_name` | Display name | Required and trimmed |
| `company_name` | Organization name | Required and trimmed |
| `lifecycle_status` | CRM lifecycle state | Required and lowercased |
| `source_updated_at` | Last source modification time | Required |

## Reliability decisions

The workflow is designed to be safe when executed repeatedly. The external ID is the upsert key, so rerunning the same source pages should produce unchanged records rather than duplicates. Invalid records are rejected individually instead of causing the entire batch to be written blindly. A transient fetch failure is retried, while a permanent failure should be surfaced in the execution summary and alert path in a production implementation.

Pagination is treated as part of the API contract rather than as an assumption. The mock source contains two pages, allowing the test to verify that all records are fetched and that the workflow does not stop after the first response.

## Operational summary

A useful sync summary should answer five questions: how many records were fetched, how many were created, how many changed, how many were unchanged, and whether any records were rejected or permanently failed. These counts allow an operator to detect abnormal runs without opening every record.

## Privacy and deployment boundary

The repository intentionally uses `.example.test` email addresses and fictional names. No real customer data, API keys, CRM credentials, or account connections are required. The n8n export is inactive and uses a local mock source in its demonstration path.

## Interview questions to prepare for

**How do you prevent duplicate records?** Use the stable source-system ID as the idempotency key and perform an upsert rather than an unconditional insert. Store processed keys durably in production.

**What happens when page two fails?** Retry transient failures with bounded exponential backoff. If the page still fails, stop or quarantine the run according to business policy, emit a failure summary, and avoid reporting a false successful reconciliation.

**How do you handle deletions?** The current demo does not delete records. In production, use a source-side archive/deleted flag or a full-reconciliation process with a clearly defined retention policy. Never infer deletion from a partial paginated response.

**Why is the CRM not connected here?** The project is intentionally a privacy-safe portfolio demonstration. The data contract, transformation rules, reliability behavior, and tests are demonstrated offline; credentials and real records belong in a separately consented environment.
