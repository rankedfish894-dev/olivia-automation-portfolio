#!/usr/bin/env python3
"""Offline regression tests for the sanitized community-operations demo.

This deliberately mirrors the portfolio workflow's contract without calling n8n,
Twilio, WhatsApp, Google Sheets, Gemini, or any other external service.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
FIXTURES_PATH = ROOT / "data" / "mock-messages.json"


def normalize(payload: dict[str, Any]) -> dict[str, Any]:
    body = payload.get("body", payload)
    message = str(
        body.get("message")
        or body.get("Message")
        or body.get("Body")
        or body.get("text")
        or ""
    ).strip()
    event_id = str(
        body.get("event_id")
        or body.get("EventSid")
        or body.get("MessageSid")
        or "demo_generated_id"
    )
    if not message:
        return {
            "valid": False,
            "event_id": event_id,
            "error": "Message is required",
            "status": "validation_failed",
            "route": "error_log",
        }
    return {
        "valid": True,
        "event_id": event_id,
        "source": body.get("source") or body.get("Source") or "twilio-sandbox",
        "sender": body.get("from") or body.get("From") or "+234000000000",
        "message": message,
        "received_at": body.get("received_at") or "demo_timestamp",
    }


def classify(record: dict[str, Any]) -> dict[str, Any]:
    text = str(record.get("message") or "").strip().lower()
    request_type = "unknown"
    confidence = 0.42
    response = None
    if any(word in text for word in ("join", "competition", "schedule")):
        request_type = "competition_info"
        confidence = 0.96
        response = "The next competition schedule will be shared by the guild leadership team. Please check the latest community announcement."
    elif any(word in text for word in ("welcome", "onboard", "onboarding", "start", "new")):
        request_type = "onboarding"
        confidence = 0.94
        response = "Welcome. A guild leader will share the onboarding steps and community guidelines with you."
    elif any(word in text for word in ("rule", "moderation")):
        request_type = "moderation"
        confidence = 0.91
    known = confidence >= 0.9 and request_type in {"competition_info", "onboarding"}
    return {
        **record,
        "request_type": request_type,
        "confidence": confidence,
        "known_routine_faq": known,
        "needs_human": not known,
        "response": response if known else None,
        "status": "automated_response" if known else "human_escalation",
        "route": "approved_faq" if known else "guild_leader",
    }


def process(payload: dict[str, Any], seen: set[str]) -> dict[str, Any]:
    record = normalize(payload)
    if not record["valid"]:
        return record
    if record["event_id"] in seen:
        return {
            **record,
            "duplicate": True,
            "status": "duplicate_ignored",
            "route": "duplicate_log",
        }
    seen.add(record["event_id"])
    return {**classify(record), "duplicate": False}


def main() -> int:
    fixtures = json.loads(FIXTURES_PATH.read_text())
    seen: set[str] = set()
    failures: list[str] = []
    for fixture in fixtures:
        result = process(fixture["payload"], seen)
        expected_route = fixture["expected_route"]
        expected_status = fixture["expected_status"]
        ok = result.get("route") == expected_route and result.get("status") == expected_status
        print(f"{'PASS' if ok else 'FAIL'}  {fixture['name']}: {result.get('route')} / {result.get('status')}")
        if not ok:
            failures.append(fixture["name"])

    duplicate_payload = fixtures[0]["payload"]
    duplicate = process(duplicate_payload, seen)
    ok = duplicate.get("route") == "duplicate_log" and duplicate.get("status") == "duplicate_ignored"
    print(f"{'PASS' if ok else 'FAIL'}  duplicate_event: {duplicate.get('route')} / {duplicate.get('status')}")
    if not ok:
        failures.append("duplicate_event")

    if failures:
        print(f"\n{len(failures)} test(s) failed: {', '.join(failures)}")
        return 1
    print(f"\nAll {len(fixtures) + 1} offline tests passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
