"""Extract local-government practice questions from the author's two PDFs.

Usage: python scripts/build_dataset.py /path/to/vol1.pdf /path/to/vol2.pdf
Requires pdftotext (Poppler). Outputs data/records.jsonl and reports/extraction_report.json.
The extracted text is a draft and MUST be manually reviewed before training use.
"""
from __future__ import annotations

import json
import re
import subprocess
import sys
import csv
from collections import Counter
from pathlib import Path

HEADING = re.compile(r"(?m)^\s*ข้อ\s+(\d{1,3})\s*:\s*")
ANSWER = re.compile(r"(?:เฉลย|Answer)\s*:\s*([A-D])\s*\)")
OPTION = re.compile(r"(?m)^\s*([A-D])\s*\)\s*")


def normalize(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def extract(pdf: Path, volume: int) -> list[dict]:
    text = subprocess.check_output(["pdftotext", "-layout", str(pdf), "-"], text=True)
    markers = list(HEADING.finditer(text))
    pages = [p.start() for p in re.finditer("\f", text)]
    rows = []
    for i, match in enumerate(markers):
        number = int(match.group(1))
        if not 1 <= number <= 100:
            continue
        end = markers[i + 1].start() if i + 1 < len(markers) else len(text)
        chunk = text[match.end():end].replace("\f", " ")
        answer_match = ANSWER.search(chunk)
        body = chunk[:answer_match.start()] if answer_match else chunk
        options = list(OPTION.finditer(body))
        question = normalize(body[:options[0].start()] if options else body)
        choices = {}
        for j, opt in enumerate(options):
            stop = options[j + 1].start() if j + 1 < len(options) else len(body)
            choices[opt.group(1)] = normalize(body[opt.end():stop])
        rationale = ""
        if answer_match:
            remainder = chunk[answer_match.end():]
            rationale_match = re.search(r"วิธีคิด\s*:", remainder)
            rationale = normalize(remainder[rationale_match.end():] if rationale_match else remainder)
        page = 1 + sum(p < match.start() for p in pages)
        end_page = 1 + sum(p < end - 1 for p in pages)
        flags = []
        if not question:
            flags.append("empty_question")
        if set(choices) != set("ABCD"):
            flags.append("incomplete_options")
        if not answer_match:
            flags.append("missing_answer")
        if not rationale:
            flags.append("missing_rationale")
        rows.append({"id": f"LG{volume}-{number:03d}", "source_set": volume,
                     "source_page": page, "source_end_page": end_page,
                     "question_no": number, "question": question,
                     "shared_context": None,
                     "options": choices, "source_answer": answer_match.group(1) if answer_match else None,
                     "rationale": rationale, "extraction_flags": flags,
                     "human_review": "pending"})
    # Reading-comprehension questions are linked to one passage. The passage
    # precedes Q81 in set 2, and is embedded in Q81's stem in set 1.
    if volume == 1:
        q81 = next(row for row in rows if row["question_no"] == 81)
        passage = re.search(r'"(John is a teacher\..*?watch TV\.)"', q81["question"])
        if not passage:
            raise ValueError("Could not find the set 1 reading passage")
        for row in rows:
            if 81 <= row["question_no"] <= 85:
                row["shared_context"] = passage.group(1)
    else:
        passage = re.search(r'ข้อความ\s*:\s*"(The local government started.*?traffic problems in the city\.)"\s*ข้อ\s+81\s*:', text, re.S)
        if not passage:
            raise ValueError("Could not find the set 2 reading passage")
        for row in rows:
            if 81 <= row["question_no"] <= 86:
                row["shared_context"] = normalize(passage.group(1))
    return rows


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit("Expected two PDF paths (set 1 and set 2)")
    rows = extract(Path(sys.argv[1]), 1) + extract(Path(sys.argv[2]), 2)
    output = Path(__file__).resolve().parent.parent
    with (output / "annotations" / "issues.csv").open(encoding="utf-8", newline="") as stream:
        issue_ids = {row["id"] for row in csv.DictReader(stream)}
    for row in rows:
        row["issue_flag"] = row["id"] in issue_ids
        row["primary_source_review_required"] = 31 <= row["question_no"] <= 60
    with (output / "data" / "records.jsonl").open("w", encoding="utf-8") as stream:
        for row in rows:
            stream.write(json.dumps(row, ensure_ascii=False) + "\n")
    with (output / "annotations" / "legal_review_queue.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.writer(stream)
        writer.writerow(["id", "source_set", "source_page", "question_no", "review_status"])
        for row in rows:
            if row["primary_source_review_required"]:
                writer.writerow([row["id"], row["source_set"], row["source_page"], row["question_no"], "requires_primary_source_check"])
    report = {}
    for set_no in (1, 2):
        subset = [r for r in rows if r["source_set"] == set_no]
        counts = Counter(r["question_no"] for r in subset)
        report[f"set_{set_no}"] = {
            "extracted": len(subset),
            "missing_question_numbers": [n for n in range(1, 101) if n not in counts],
            "duplicate_question_numbers": [n for n, count in counts.items() if count > 1],
            "flag_counts": dict(Counter(f for r in subset for f in r["extraction_flags"])),
        }
    (output / "reports" / "extraction_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
