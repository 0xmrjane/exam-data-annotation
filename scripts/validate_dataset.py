"""Check mechanical integrity only; this does not verify answer correctness."""
from __future__ import annotations

import csv
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
rows = [json.loads(line) for line in (ROOT / "data" / "records.jsonl").read_text(encoding="utf-8").splitlines()]
with (ROOT / "annotations" / "issues.csv").open(encoding="utf-8", newline="") as stream:
    issues = list(csv.DictReader(stream))

assert len(rows) == 196, f"Expected 196 extracted records; found {len(rows)}"
ids = [row["id"] for row in rows]
assert len(set(ids)) == len(ids), "Duplicate IDs"
for row in rows:
    assert row["source_page"] <= row["source_end_page"]
    assert set(row["options"]) == set("ABCD"), row["id"]
    assert row["source_answer"] in row["options"], row["id"]
    assert row["human_review"] in ("pending", "verified"), row["id"]
    assert row["question"] and row["rationale"], row["id"]
    assert row["issue_flag"] == any(issue["id"] == row["id"] for issue in issues)
counts = Counter(row["source_set"] for row in rows)
assert counts == {1: 96, 2: 100}, counts
assert len(issues) == 42
assert all(i["id"] in ids or i["label"] == "missing_question" for i in issues)
assert sum(r["primary_source_review_required"] for r in rows) == 56
assert all(next(r for r in rows if r["id"] == f"LG{n}-081")["shared_context"] for n in (1, 2))
print("Structure valid: 196 unique draft records, 33 issue annotations, 56 primary-source review items; answers not fully fact-checked.")
