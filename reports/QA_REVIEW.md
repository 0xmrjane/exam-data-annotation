# QA review — 11 Dec 2026

This is a quality review of the two author-supplied practice tests, not a certified answer key or an exhaustive legal opinion. Original answers are preserved in `data/records.jsonl`. All 196 items retain `human_review: pending`.

## Scope and count

- 200 question numbers intended; 196 extracted (set 1: 96; set 2: 100).
- 196 extracted records passed structural checks for unique IDs, four choices, and a source answer.
- 33 issue annotations: 22 directly confirmed; 11 require a second reviewer.
- 56 governance/law items queued for primary-source checking; a found issue does not clear its legal review.
- Reading passages have been linked to all dependent questions in sets 1 and 2 through `shared_context`.

## Highest-priority corrections

| Item | Problem | Action |
|---|---|---|
| LG1-021 | 5x−7=18 yields x=5, but the PDF key selects 6 | Correct key to B and explanation |
| LG1-024 | Key says 61; calculation says 91, absent from choices | Repair formula, choices and key |
| LG1-038 | Town municipality threshold claimed as 20,000 | Correct statutory conditions and key |
| LG1-050 | Uses repealed local property-tax names as current | Rewrite against current tax law |
| LG2-036, LG2-055 | Claims a universal 30-day limit and a section 20 sanction | Replace with actual section 10 requirements |
| LG2-077 | Source PDF has broken idiom and incorrect meaning | Rewrite whole item |
| LG2-093 | Picks an ungrammatical sentence as correct | Fix choices and key |

## All annotations

| ID | PDF page | Label | Severity | Status | Finding |
|---|---:|---|---|---|---|
| LG1-002 | 1 | unsupported_inference | medium | needs_second_review | Profit growth attributed to market expansion does not by itself prove foreign revenue grew; costs or margins could change. |
| LG1-024 | 11 | answer_rationale_conflict | high | confirmed | The key points to B/61 while the explanation calculates 4 cubed plus 3 cubed as 91; none of the four choices is 91. Formula text also appears corrupted. |
| LG1-036 | — | missing_question | medium | confirmed | Number 36 is absent between 35 and 37 in the PDF text and section order. |
| LG1-053 | — | missing_question | medium | confirmed | Number 53 is absent after 52. |
| LG1-054 | — | missing_question | medium | confirmed | Number 54 is absent between 52 and 56. |
| LG1-055 | — | missing_question | medium | confirmed | Number 55 is absent before 56. |
| LG1-021 | 10 | wrong_answer | high | confirmed | 5x-7=18 gives x=5 (option B); source key C/6 and the rationale miscalculate 25/5. |
| LG1-031 | 15 | wrong_legal_citation | medium | confirmed | The conclusion is correct but the rationale cites Constitution section 5; the monarchy as head of state is in section 2. |
| LG1-033 | 16 | misattributed_legal_principle | high | needs_second_review | The royal decree describes seven administrative goals, whereas the rationale counts six other governance principles. The instrument and count may be conflated. |
| LG1-038 | 17 | wrong_answer | high | confirmed | The source key says 20,000; the Election Commission identifies a 10,000 population route or provincial-hall route, plus revenue and official designation. |
| LG1-045 | 21 | ambiguous_authority | medium | needs_second_review | The choices Ministry of Interior and Department of Local Administration overlap; oversight powers are not specified. |
| LG1-050 | 23 | outdated_law | high | confirmed | The key treats house-and-land and local development taxes as current; Land and Building Tax Act 2019 repealed both earlier Acts. |
| LG1-056 | 24 | misattributed_legal_principle | medium | needs_second_review | Six good-governance principles may be taught elsewhere, but the cited administrative decree has seven goals; identify source before making legal claim. |
| LG1-066 | 30 | multiple_valid_options | high | confirmed | Option D is also a correctly spelled sentence; the rationale even acknowledges the spelling of the disputed word. |
| LG1-068 | 30 | multiple_valid_options | high | confirmed | Options B and D are also natural grammatical Thai sentences; explanations reject them on subjective style grounds. |
| LG1-069 | 31 | multiple_valid_options | high | confirmed | Several choices including เศร้าโศก are compounds of related words, not reduplication as the rationale asserts. |
| LG1-070 | 31 | question_label_mismatch | medium | confirmed | The stem asks about homographs/homophones, but the key tests misspelling of สั่งสอน. |
| LG1-076 | 35 | unsupported_answer | medium | needs_second_review | The key uses น้ำขึ้นให้รีบตัก for studying hard and graduating, which does not establish seizing a timely opportunity. |
| LG1-077 | 35 | multiple_valid_options | medium | needs_second_review | Both renovating a house and improving land can be expressed with ปรับปรุง; the question lacks a unique answer. |
| LG2-015 | 6 | ambiguous_trend | medium | confirmed | Series 500, 525, 546 rises by 25 then 21; extrapolating +21 is not a stated constant trend. |
| LG2-024 | 10 | multiple_plausible_answers | medium | confirmed | With few workers and early completion, machinery, easy work, or unusually capable workers are all plausible; no evidence singles out C. |
| LG2-028 | 11 | multiple_valid_options | medium | needs_second_review | Principal:school and manager:shop can both match leader:organization as framed. |
| LG2-036 | 15 | wrong_legal_citation | high | confirmed | Section 10 requires the deadline in the citizen guide, not a general 30-day default. |
| LG2-043 | 18 | wrong_legal_citation | high | confirmed | Reduced population does not automatically change municipal status; a Ministry of Interior announcement is required under Municipal Act section 13. |
| LG2-044 | 18 | wrong_answer | high | needs_second_review | The explanation says an ordinance needs council approval, which does not mean the local authority cannot enact an ordinance; no listed option clearly fits cannot. |
| LG2-055 | 23 | fabricated_legal_rule | high | confirmed | The cited 2015 Act section 20 and automatic serious-discipline penalty for delay beyond 30 days do not appear in the Act. Section 10 uses citizen-guide deadlines and seven-day delay notices. |
| LG2-077 | 32 | corrupted_stem_and_wrong_answer | high | confirmed | The PDF itself prints a broken idiom ending in Lux. The intended idiom means much talk with little substance, not exaggeration of a small problem. |
| LG2-078 | 33 | part_of_speech_mismatch | medium | needs_second_review | The verb เร่งรัด is replaced by adjective เร่งด่วน, which does not substitute cleanly in the given sentence. |
| LG2-079 | 33 | wrong_idiom_meaning | high | needs_second_review | The idiom concerns work done for benefits that go to someone else; the given key says helping an undeserving person. |
| LG2-089 | 37 | multiple_plausible_answers | low | needs_second_review | Without further context the government can plan to implement or cancel a policy. |
| LG2-093 | 39 | wrong_answer | high | confirmed | Choice C uses since two years and is ungrammatical; choice B with collective noun staff is acceptable in singular usage. The rationale admits C needs for. |
| LG2-095 | 39 | multiple_valid_options | high | confirmed | B gives a standard present hypothetical; C can give a mixed conditional. The rationale incorrectly describes a third conditional with would have. |
| LG2-097 | 40 | multiple_valid_options | medium | confirmed | Staff are working and staff have been working both fit the blank; is working can also be valid with a singular collective noun. |

## Primary references checked

- [Constitution of Thailand 2017, section 2](https://www.nesdc.go.th/wordpress/wp-content/uploads/2025/12/constitution2560.pdf) — head of state; section 5 is different.
- [Election Commission explanation of town/city municipalities](https://www.ect.go.th/ect_th/th/db_119_ect_th_6/2973) — town: provincial-hall locality or 10,000+ route with additional conditions; city: 50,000+.
- [Municipal Act 1953, sections 10–13](https://www.uthaicity.go.th/downloads/%E0%B8%9E%E0%B8%A3%E0%B8%B0%E0%B8%A3%E0%B8%B2%E0%B8%8A%E0%B8%9A%E0%B8%B1%E0%B8%8D%E0%B8%8D%E0%B8%B1%E0%B8%95%E0%B8%B4%E0%B9%80%E0%B8%97%E0%B8%A8%E0%B8%9A%E0%B8%B2%E0%B8%A5-%E0%B8%9E-%E0%B8%A8-2496-1-2357) — official designation and status changes.
- [Land and Building Tax Act 2019](https://www.uthaicity.go.th/downloads/%E0%B8%9E-%E0%B8%A3-%E0%B8%9A-%E0%B8%A0%E0%B8%B2%E0%B8%A9%E0%B8%B5%E0%B8%97%E0%B8%B5%E0%B9%88%E0%B8%94%E0%B8%B4%E0%B8%99%E0%B9%81%E0%B8%A5%E0%B8%B0%E0%B8%AA%E0%B8%B4%E0%B9%88%E0%B8%87%E0%B8%9B%E0%B8%A5%E0%B8%B9%E0%B8%81%E0%B8%AA%E0%B8%A3%E0%B9%89%E0%B8%B2%E0%B8%87-%E0%B8%9E-%E0%B8%A8-2562-44-22674) — repeals prior property-tax Acts.
- [Licensing Facilitation Act 2015, section 10](https://www.opdc.go.th/wp-content/uploads/2024/03/23012015.pdf) — citizen-guide deadline and seven-day delay notice.
- [Office of Basic Education Commission teaching material](https://academic.obec.go.th/images/document/1649041534_d_1.pdf) — idiom meaning for LG2-077.

## Remaining limitation

The review identifies problems, but does not certify all remaining answers. In particular, the 56 listed law/governance items require current statute-by-statute verification, and ambiguous language questions require independent adjudication before the records could become a gold dataset. No GitHub upload has taken place.
