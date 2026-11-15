# Traceability Matrix: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | TM-001 |
| CrossReference | [BC-001], [SA-001], [PP-001], [DICT-001], [MIL-001], [MIL-002], [MIL-003], [MIL-004] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Initial version; created with the review records of the baseline (autonomous, not independent) | [acd540c] |

---

## Purpose

Tracks backward and forward links between the artifact instances of Turtle Race so that the traceability of the documents is measurable. A row is added or updated whenever an instance is created or reviewed.

## Traceability Table

| Artifact Instance | Type | Language | Domain | Upstream (Backward Link) | Downstream (Forward Link) | Last Reviewed (RC-ID) |
| --- | --- | --- | --- | --- | --- | --- |
| [BC-001] | Business Case | en | education | - | [SA-001], [PP-001], [DICT-001], [MIL-001], [MIL-002], [MIL-003], [MIL-004] | [RC-011] (Go, re-review of the whole document), [RC-001] (Go, the first review) |
| [SA-001] | Stakeholder Analysis | en | education | [BC-001] | [PP-001], [DICT-001] | [RC-012] (Go, re-review of the whole document), [RC-002] (Go, the first review) |
| [PP-001] | Project Plan | en | education | [BC-001], [SA-001] | [MIL-001], [MIL-002], [MIL-003], [MIL-004] | [RC-013] (Go, review of the whole document; the plan had no review record before) |
| [DICT-001] | Domain Dictionary | en | education | [BC-001], [SA-001] | - | [RC-014] (Go, re-review after the change of domain and order), [RC-003] (Go, the first review) |
| [MIL-001] | Milestone / Gateway | en | education | [BC-001], [PP-001] | [MIL-002] | [RC-015] (Go, re-review after the metadata change), [RC-004] (Go, the first review) |
| [MIL-002] | Milestone / Gateway | en | education | [BC-001], [MIL-001] | [MIL-003] | [RC-016] (Go, re-review after the metadata change), [RC-006] (Go, the first review) |
| [MIL-003] | Milestone / Gateway | en | education | [BC-001], [MIL-002] | [MIL-004] | [RC-017] (Go, re-review after the metadata change), [RC-008] (Go, the first review) |
| [MIL-004] | Milestone / Gateway | en | education | [BC-001], [PP-001], [MIL-003] | - | [RC-018] (Go) |
| Wiki | Wiki | en, da, ms | education | [BC-001] | - | [RC-019] (Go-with-conditions) |
| Python code of MIL-001 (`src/turtle_race/constants.py`, `tests/test_constants.py`) | Python Source Code (PY) | - | - | [MIL-001] | - | [RC-005] |
| Python code of MIL-002 (`src/turtle_race/`, `tests/`) | Python Source Code (PY) | - | - | [MIL-002] | - | [RC-007] |
| Python code of MIL-003 (`src/turtle_race/`, `tests/`) | Python Source Code (PY) | - | - | [MIL-003] | - | [RC-009] |
| Dependency pins of the code (`pyproject.toml`) | Python Source Code (PY) | - | - | [MIL-001] | - | [RC-010] (delta review of criterion 13) |

## Concern Coverage

| Concern (CN-ID) | Views that answer it | Decisions (ADR) | Quality check (TP) | Status |
| --- | --- | --- | --- | --- |
| CN-001 | [MIL-003] (criteria 1 to 5) | - | - | Covered |
| CN-002 | [MIL-002] and [MIL-003] (the criteria on tests without a window), [MIL-001] (criterion 2) | - | - | Covered |
| CN-003 | [PP-001] (one branch and one pull request per gateway), [MIL-001] (criterion 9), [MIL-004] (criteria 1 and 7) | - | - | Covered |
| CN-004 | [MIL-001] (criterion 5), [MIL-003] (criterion 9) | - | - | Covered |
| CN-005 | [MIL-001] (criteria 1 and 7), [MIL-003] (criterion 8), [MIL-004] (criterion 3) | - | - | Covered |
| CN-006 | [MIL-003] (criterion 10), [MIL-004] (criterion 3) | - | - | Covered |
| CN-007 | [MIL-001] (criterion 3) | - | - | Covered |
| CN-008 | [MIL-004] (criteria 1, 3, 4 and 5) | - | - | Covered |

## Open Inconsistencies

| # | Views | Inconsistency | Found in (RC-ID) | Status | Resolved in |
| --- | --- | --- | --- | --- | --- |
| - | - | none found | - | Closed | - |

## Coverage Notes

- No view, design or test-plan artifact exists (the scope excludes them), so the concerns are covered by the Go/No-Go criteria of the milestones. In Upstream, `-` means foundational; in Downstream, `-` means nothing is built on it yet.
- The source code is reviewed in [RC-005], [RC-007], [RC-009] and [RC-010] and not again in [MIL-004]. These records and this matrix have no QC checklist for themselves and are not reviewed.
- The domain of every artifact is `education` since [MIL-004]; the earlier review records [RC-001] to [RC-004], [RC-006] and [RC-008] state the former domain `it` as it was at the time, and [MIL-001] criterion 7 still describes the README layout of the Product Owner's earlier template as it was then.

---

[BC-001]: ../business-case.md
[SA-001]: ../stakeholder-analysis.md
[PP-001]: ../project-plan.md
[DICT-001]: ../dictionary.md
[MIL-001]: ../milestones/mil-001-project-foundation.md
[MIL-002]: ../milestones/mil-002-screen-bet-starting-line.md
[MIL-003]: ../milestones/mil-003-the-race.md
[MIL-004]: ../milestones/mil-004-framework-baseline.md
[RC-001]: ./reviews/rc-001-business-case.md
[RC-002]: ./reviews/rc-002-stakeholder-analysis.md
[RC-003]: ./reviews/rc-003-dictionary.md
[RC-004]: ./reviews/rc-004-mil-001.md
[RC-005]: ./reviews/rc-005-mil-001-code.md
[RC-006]: ./reviews/rc-006-mil-002.md
[RC-007]: ./reviews/rc-007-mil-002-code.md
[RC-008]: ./reviews/rc-008-mil-003.md
[RC-009]: ./reviews/rc-009-mil-003-code.md
[RC-010]: ./reviews/rc-010-dev-tools-pinned.md
[RC-011]: ./reviews/rc-011-business-case-baseline.md
[RC-012]: ./reviews/rc-012-stakeholder-analysis-baseline.md
[RC-013]: ./reviews/rc-013-project-plan-baseline.md
[RC-014]: ./reviews/rc-014-dictionary-baseline.md
[RC-015]: ./reviews/rc-015-milestone-001-baseline.md
[RC-016]: ./reviews/rc-016-milestone-002-baseline.md
[RC-017]: ./reviews/rc-017-milestone-003-baseline.md
[RC-018]: ./reviews/rc-018-milestone-004.md
[RC-019]: ./reviews/rc-019-wiki.md
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
