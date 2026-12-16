#!/usr/bin/env python3
"""
Persistent 30-Day Decision Calibration Log (scripts/decision_log.py)
Part of the `bias-correction` skill. Replaces volatile chat-only logs with append-only JSONL.
"""

from __future__ import annotations

import argparse
from datetime import date, timedelta
import json
from pathlib import Path
import sys
import tempfile
import uuid
from typing import Any, Dict, List

DEFAULT_LOG_PATH = Path("decisions.jsonl")
VALID_VERDICTS = {"calibrated", "overconfident", "underconfident", "premise_broken"}


def record_decision(
    log_path: Path,
    decision: str,
    premise_audit: str,
    falsification_signal: str,
    review_days: int = 30,
    today: date | None = None,
) -> Dict[str, Any]:
    if not decision.strip() or not falsification_signal.strip():
        raise ValueError("decision and falsification_signal must be non-empty")
    if review_days < 1:
        raise ValueError("review_days must be >= 1")

    base_day = today or date.today()
    entry = {
        "id": uuid.uuid4().hex[:8],
        "created_at": base_day.isoformat(),
        "due_date": (base_day + timedelta(days=review_days)).isoformat(),
        "decision": decision.strip(),
        "premise_audit": premise_audit.strip(),
        "falsification_signal": falsification_signal.strip(),
        "status": "open",
        "outcome": None,
        "calibration_verdict": None,
    }
    log_path.parent.mkdir(parents=True, exist_ok=True)
    with log_path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def load_entries(log_path: Path) -> List[Dict[str, Any]]:
    if not log_path.exists():
        return []
    return [json.loads(line) for line in log_path.read_text(encoding="utf-8").splitlines() if line.strip()]


def list_due(log_path: Path, as_of: date | None = None) -> List[Dict[str, Any]]:
    ref = (as_of or date.today()).isoformat()
    return [e for e in load_entries(log_path) if e.get("status") == "open" and e.get("due_date", "") <= ref]


def close_review(log_path: Path, entry_id: str, outcome: str, verdict: str) -> Dict[str, Any]:
    if verdict not in VALID_VERDICTS:
        raise ValueError(f"verdict must be one of {sorted(VALID_VERDICTS)}")
    entries = load_entries(log_path)
    updated = None
    for e in entries:
        if e["id"] == entry_id:
            e["status"] = "reviewed"
            e["outcome"] = outcome.strip()
            e["calibration_verdict"] = verdict
            updated = e
            break
    if updated is None:
        raise KeyError(f"Decision id '{entry_id}' not found")
    log_path.write_text("\n".join(json.dumps(e, ensure_ascii=False) for e in entries) + "\n", encoding="utf-8")
    return updated


def run_self_tests() -> None:
    with tempfile.TemporaryDirectory() as td:
        p = Path(td) / "decisions.jsonl"
        d0 = date(2026, 11, 1)
        e = record_decision(p, "暂停追加20万投放", "剥离沉没成本", "30天内自然续费率<50%即关停", review_days=30, today=d0)
        assert list_due(p, as_of=date(2026, 11, 15)) == []
        due = list_due(p, as_of=date(2026, 12, 1))
        assert len(due) == 1 and due[0]["id"] == e["id"]
        closed = close_review(p, e["id"], "自然续费率42%，按计划止损", "calibrated")
        assert closed["status"] == "reviewed"
        assert list_due(p, as_of=date(2026, 12, 5)) == []


def main() -> int:
    parser = argparse.ArgumentParser(description="Persistent 30-day decision calibration log")
    parser.add_argument("--file", type=Path, default=DEFAULT_LOG_PATH, help="Path to decisions.jsonl")
    parser.add_argument("--self-test", action="store_true", help="Run built-in log persistence tests")
    sub = parser.add_subparsers(dest="cmd")

    p_rec = sub.add_parser("record", help="Record a new decision")
    p_rec.add_argument("--decision", required=True)
    p_rec.add_argument("--premise", default="")
    p_rec.add_argument("--falsify", required=True)
    p_rec.add_argument("--days", type=int, default=30)

    sub.add_parser("due", help="List open decisions due for review")

    p_rev = sub.add_parser("review", help="Close and calibrate a decision")
    p_rev.add_argument("--id", required=True)
    p_rev.add_argument("--outcome", required=True)
    p_rev.add_argument("--verdict", required=True, choices=sorted(VALID_VERDICTS))

    args = parser.parse_args()
    if args.self_test:
        run_self_tests()
        print("SELF-TEST PASSED: Decision JSONL persistence & 30-day due scan verified.")
        return 0
    if args.cmd == "record":
        print(json.dumps(record_decision(args.file, args.decision, args.premise, args.falsify, args.days), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "due":
        print(json.dumps(list_due(args.file), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == "review":
        print(json.dumps(close_review(args.file, args.id, args.outcome, args.verdict), ensure_ascii=False, indent=2))
        return 0
    parser.print_help(sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
