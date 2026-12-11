# Annotation guide (v0.1)

Unit of review: one numbered question. Record `source_set`, `question_no`, and one-based `source_page` so findings can be checked in the original PDF.

| Label | Use when | Evidence |
|---|---|---|
| `missing_question` | The intended number does not occur as a question heading in the source | Adjacent numbers/pages and extracted heading inventory |
| `answer_rationale_conflict` | The stated answer disagrees with a calculation or conclusion given in its own explanation | Compare the answer, choices, and explanation on the page |
| `unsupported_inference` | The explanation asserts something that is not forced by the stated facts | Quote the inference privately during review, then write an original short justification |
| `wrong_answer` | A directly checkable computation or fact points to a different choice | Show the computation or authoritative primary source |
| `multiple_valid_options` | More than one listed option satisfies the stated question | Identify each valid option and the needed constraint |
| `wrong_legal_citation` | The referenced statute or section does not support the explanation | Link the statute and section used for checking |
| `outdated_law` | The choice relies on a repealed provision | Link current law and its repeal or effective date |
| `corrupted_stem_and_wrong_answer` | The original PDF contains broken words or symbols and the answer is wrong | Inspect the rendered page and check the intended expression |

Other labels in the issue CSV use the same pattern to describe ambiguity, unsupported choices, inaccurate idiom meanings, and mismatched parts of speech. `review_status`: `confirmed` when directly checkable, `needs_second_review` for judgment calls, `resolved` once repaired in a future revision. `severity`: `high` when a learner could be taught the wrong answer; `medium` when a question or support is absent; `low` for cosmetic extraction issues.

Keep `source_answer` unchanged in raw records. Place suggested corrections in annotations. A missing question is not a blank answer: do not invent a question or key. The extraction report checks structure only; it cannot check truth, current law, or whether an explanation is sound. Questions about statutes and policy require a current authoritative source and date during manual review.

`shared_context` holds a passage needed by questions 81–85 in set 1 and 81–86 in set 2. Never train or test those questions without their passage. `primary_source_review_required` marks the 56 extracted governance and law questions (numbers 31–60 in each set), even if one issue has already been found. This flag denotes a review queue, not a verdict that each question is false.
