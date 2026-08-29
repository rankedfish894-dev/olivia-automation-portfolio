#!/usr/bin/env python3
"""Offline regression test for the reliable customer-data sync demo."""
from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
API_PATH = ROOT / "data" / "mock-api-pages.json"


def fetch_pages(api: dict[str, Any], fail_once_page: int | None = None) -> tuple[list[dict[str, Any]], int]:
    records: list[dict[str, Any]] = []
    retries = 0
    failed = False
    for page in api["pages"]:
        if fail_once_page == page["page"] and not failed:
            failed = True
            retries += 1
        records.extend(page["records"])
    return records, retries


def normalize(record: dict[str, Any]) -> dict[str, Any] | None:
    required = ("id", "email", "name", "company", "status", "updated_at")
    if any(not str(record.get(field, "")).strip() for field in required):
        return None
    return {
        "external_id": record["id"],
        "email": record["email"].strip().lower(),
        "full_name": record["name"].strip(),
        "company_name": record["company"].strip(),
        "lifecycle_status": record["status"].strip().lower(),
        "source_updated_at": record["updated_at"],
    }


def sync(api: dict[str, Any], crm: dict[str, dict[str, Any]], fail_once_page: int | None = None) -> tuple[dict[str, dict[str, Any]], dict[str, int]]:
    source_records, retries = fetch_pages(api, fail_once_page)
    summary = {"fetched": len(source_records), "created": 0, "updated": 0, "unchanged": 0, "rejected": 0, "retries": retries, "final_failures": 0}
    next_crm = deepcopy(crm)
    seen: set[str] = set()
    for source in source_records:
        normalized = normalize(source)
        if normalized is None or normalized["external_id"] in seen:
            summary["rejected"] += 1
            continue
        seen.add(normalized["external_id"])
        existing = next_crm.get(normalized["external_id"])
        if existing is None:
            next_crm[normalized["external_id"]] = normalized
            summary["created"] += 1
        elif existing == normalized:
            summary["unchanged"] += 1
        else:
            next_crm[normalized["external_id"]] = normalized
            summary["updated"] += 1
    return next_crm, summary


def main() -> int:
    api = json.loads(API_PATH.read_text())
    initial_crm = {
        "lead_001": {"external_id": "lead_001", "email": "amara.okafor@example.test", "full_name": "Amara Okafor", "company_name": "Riverstone Labs", "lifecycle_status": "new", "source_updated_at": "2026-08-27T09:00:00Z"},
        "lead_003": {"external_id": "lead_003", "email": "chioma.eze@example.test", "full_name": "Chioma Eze", "company_name": "Brightpath Studio", "lifecycle_status": "contacted", "source_updated_at": "2026-08-28T09:10:00Z"},
        "lead_999": {"external_id": "lead_999", "email": "legacy@example.test", "full_name": "Legacy Contact", "company_name": "Archive Co", "lifecycle_status": "inactive", "source_updated_at": "2026-01-01T00:00:00Z"},
    }
    first_crm, first = sync(api, initial_crm, fail_once_page=2)
    expected_first = {"fetched": 10, "created": 8, "updated": 1, "unchanged": 1, "rejected": 0, "retries": 1, "final_failures": 0}
    ok_first = first == expected_first and len(first_crm) == 11
    print(f"{'PASS' if ok_first else 'FAIL'}  initial_sync: {first}")

    second_crm, second = sync(api, first_crm)
    expected_second = {"fetched": 10, "created": 0, "updated": 0, "unchanged": 10, "rejected": 0, "retries": 0, "final_failures": 0}
    ok_second = second == expected_second and second_crm == first_crm
    print(f"{'PASS' if ok_second else 'FAIL'}  idempotent_rerun: {second}")

    bad_api = deepcopy(api)
    bad_api["pages"][1]["records"].append({"id": "lead_bad", "email": "", "name": "Invalid", "company": "Broken Co", "status": "new", "updated_at": "2026-08-28T10:00:00Z"})
    _, invalid = sync(bad_api, first_crm)
    ok_invalid = invalid["rejected"] == 1 and invalid["final_failures"] == 0
    print(f"{'PASS' if ok_invalid else 'FAIL'}  invalid_record: {invalid}")

    return 0 if ok_first and ok_second and ok_invalid else 1


if __name__ == "__main__":
    raise SystemExit(main())
