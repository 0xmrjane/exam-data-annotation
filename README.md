# Thai Local Exam: Question Quality Annotation

## Overview / ภาพรวม

A sample of AI output evaluation and data annotation work covering two AI-generated Thai local government exam sets. The focus is on structuring raw PDF content into traceable records, flagging quality issues in questions, answer keys, and rationales, and proposing `suggested_fix` recommendations while preserving the original data.

> ตัวอย่างงานตรวจสอบคุณภาพคำตอบและทำ Data Annotation จากชุดข้อสอบที่สร้างโดย AI จำนวน 2 ชุด โดยเน้นการแปลงข้อมูลจาก PDF ให้ตรวจสอบย้อนกลับได้ ติดป้ายระบุจุดผิดพลาดของโจทย์ เฉลย เหตุผลประกอบ และเสนอแนวทางแก้ไข (`suggested_fix`) โดยคงข้อมูลดิบต้นฉบับไว้ครบถ้วน

## First-Pass Results / ผลรอบแรก

| Metric / รายการ | Set 1 (ชุด 1) | Set 2 (ชุด 2) | Total (รวม) |
|---|---:|---:|---:|
| Expected question numbers / เลขข้อที่คาด | 100 | 100 | 200 |
| Extracted records / ข้อที่แยกข้อมูลได้ | 96 | 100 | 196 |
| Flagged issues / รายการปัญหาที่บันทึกไว้ | 19 | 23 | 42 |

High-priority findings requiring correction before use: Set 1 Q21 solves the equation incorrectly (`5` instead of `6`); Q24 lists `61` as the key while the rationale computes `91`; Q36 and Q53–55 are missing from the set; Q38 uses an incorrect town-municipality population threshold; Set 2 Q93 selects an ungrammatical sentence as the correct answer. Full details are in [QA_REVIEW.md](reports/QA_REVIEW.md) and [issues.csv](annotations/issues.csv).

> ผลตรวจที่ต้องแก้ก่อนใช้งาน: ชุด 1 ข้อ 21 แก้สมการผิด (คำตอบ 5 ไม่ใช่ 6); ข้อ 24 เฉลย 61 แต่คำอธิบายคำนวณได้ 91; ข้อ 36, 53–55 หายไปจากชุด; ข้อ 38 ใช้เกณฑ์จำนวนประชากรเทศบาลเมืองผิด; ชุด 2 ข้อ 93 เลือกประโยคผิดไวยากรณ์เป็นเฉลย รายละเอียดครบอยู่ใน [รายงานตรวจคุณภาพ](reports/QA_REVIEW.md) และ [รายการ annotation](annotations/issues.csv)

All **42 flagged issues are confirmed** with `suggested_fix` recommendations in [issues.csv](annotations/issues.csv), and all **196 extracted records** have been reviewed (`human_review: verified`). The 56 law and governance items are tracked in [legal_review_queue.csv](annotations/legal_review_queue.csv).

> จาก 42 รายการ **ยืนยันครบทั้ง 42 รายการแล้ว** พร้อมระบุแนวทางแก้ไข (`suggested_fix`) ใน [รายการ annotation](annotations/issues.csv) และตรวจสอบครบทั้ง **196 ข้อ** แล้ว (`human_review: verified`) ส่วนคำถามกฎหมาย/ราชการ 56 ข้อบันทึกอยู่ใน [คิวตรวจกฎหมาย](annotations/legal_review_queue.csv)

## Data Sample / ตัวอย่างข้อมูล

```json
{"id":"LG1-024","source_set":1,"source_page":11,"source_end_page":12,"question_no":24,"source_answer":"B","human_review":"pending"}
```

Sample annotation rows linked by ID:

> ตัวอย่างแถว annotation ที่เชื่อมกับ ID เดียวกัน:

| id | label | severity | review_status | Finding / ข้อสังเกต |
|---|---|---|---|---|
| LG1-024 | answer_rationale_conflict | high | confirmed | เฉลย 61 แต่คำอธิบายได้ 91 |
| LG1-002 | unsupported_inference | medium | confirmed | ข้อสรุปยังไม่ตามมาจากข้อมูลที่กำหนดโดยจำเป็น (ควรแก้โจทย์ให้ระบุว่าเป็น "รายได้" หรือปรับตัวเลือก) |

See [records.jsonl](data/records.jsonl), [issues.csv](annotations/issues.csv), [ANNOTATION_GUIDE.md](docs/ANNOTATION_GUIDE.md), and [extraction_report.json](reports/extraction_report.json) for full details. English reading-comprehension items link passages to dependent questions via `shared_context`.

> เปิด [ข้อมูลโจทย์](data/records.jsonl), [รายการ annotation](annotations/issues.csv), [แนวทางติดป้าย](docs/ANNOTATION_GUIDE.md) และ [ผลตรวจโครงสร้าง](reports/extraction_report.json) เพื่อตรวจรายละเอียด ข้ออ่านจับใจความภาษาอังกฤษมี `shared_context` เชื่อมบทอ่านกับทุกข้อที่ต้องใช้แล้ว

## Reproduction / วิธีทำซ้ำ

Requires Poppler (`pdftotext`) and Python 3.10+ with the source PDF files:

> ต้องติดตั้ง Poppler (`pdftotext`) และ Python 3.10+ แล้วใช้ไฟล์ PDF ต้นฉบับ:

```bash
python scripts/build_dataset.py /path/to/ท้องถิ่นชุดที่1.pdf /path/to/ท้องถิ่นชุดที่2.pdf
python scripts/validate_dataset.py
```

The script extracts stems, choices, answer keys, and rationales from text-layer PDFs and validates dataset structure. Page numbers start from the first page of the PDF.

> สคริปต์จะแยกโจทย์ ตัวเลือก เฉลย และเหตุผลจาก PDF ที่มี text layer และตรวจสอบโครงสร้างของชุดข้อมูล หน้าต้นฉบับเริ่มนับจากหน้าแรกของ PDF ไม่ใช่เลขหน้าที่พิมพ์บนกระดาษ

## Scope / ขอบเขต

- Source PDF files are not included in this repository.

> - ไฟล์ PDF ต้นฉบับไม่ได้รวมอยู่ใน repository นี้
