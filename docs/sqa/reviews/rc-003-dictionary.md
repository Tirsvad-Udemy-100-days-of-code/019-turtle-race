# RC-003: Review of DICT-001

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-003 |
| CrossReference | [DICT-001], [QC-DICT-001], [QC-LANG-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Proposed | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |

---

## Artifact Under Review

- Instance reviewed: [DICT-001]
- Checklist used: [QC-DICT-001] and, for the language and domain, [QC-LANG-001]
- Scope: full review
- Language and domain: en / it
- Language reviewer: none (S01 reads English and knows the IT domain)

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Every row has a PO term, its language, an IT term and a definition | Pass | All 12 rows have PO term, language, IT term and definition. |
| 2 | Each PO term maps to exactly one IT term and the reverse (no synonyms) | Pass | 12 PO terms map to 12 distinct IT terms; `window` (Tk window) and `screen` (`Screen`) are two concepts, defined as such. |
| 3 | Every Domain Model concept has a row, and the Domain Model uses its PO term | N-A | No Domain Model exists in this project. |
| 4 | The Operation Contracts, Sequence Diagrams, Design Class Diagrams and ERD use the IT term, not the PO term | N-A | No Operation Contract, Sequence Diagram, Design Class Diagram or ERD exists in this project. |
| 5 | Definitions are written in the PO language and are one sentence | Pass | Definitions are English and one sentence each. |
| 6 | "Used as PO term in" and "Used as IT term in" name artifact types that exist in the project | Fail | `PY` (source code) is named but does not exist yet; MIL-001 creates it. Optional criterion. |
| 7 | The dictionary's `Language` and `Domain` rows, and the language of every row, match the PO language and domain in the project registry | Pass | `Language | en`, `Domain | it`; every row is English. |

## Language and Domain Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | The Metadata table has a `Language` row and a `Domain` row, and neither is a placeholder | Pass | `Language | en` and `Domain | it` in Metadata. |
| 2 | `Language` is a BCP 47 code and `Domain` is a value from the registry's domain list | Pass | `en` is a BCP 47 code; `it` is in the registry's domain list. |
| 3 | The content (prose and table cells) is written in the stated language | Pass | All prose and table cells are English. |
| 4 | The register matches the one the registry gives for the artifact type | Pass | Register is IT Professional English: one-sentence definitions with code identifiers as IT terms. |
| 5 | Domain terms are the PO terms of the domain's dictionary, with no synonyms | Pass | The dictionary is the source of the PO terms; it has no synonyms (12 PO terms, 12 distinct IT terms). |
| 6 | Metadata keys, section headings, IDs and statuses are in English | Pass | Keys, headings, IDs and statuses are English. |
| 7 | No translated twin (`<name>.<language>.md`) exists beside the document | Pass | `docs/` holds one file per artifact; no `<name>.<language>.md`. |
| 8 | A change of language or domain since the previous accepted version has a Version History row and was reviewed again | N-A | First version; there is no earlier accepted version. |
| 9 | A reviewer competent in the domain, and in the language, has confirmed that the domain terms are used correctly | Pass | S01 is the Product Owner and developer: reads English and knows the IT domain. Confirmed by S01's own `Go`; no reviewer training record exists yet. |
| 10 | Abbreviations are spelled out on first use, in the stated language | Pass | Abbreviations are spelled out on first use (SQA, QC, CI, PO, RACI, FURPS+). |

## Overall Verdict

Go — all Mandatory criteria pass; the one Fail is an Optional criterion and has an action item. S01's verdict `Go` was given in chat on 2026-10-08 after reading the documents. The checklist rows above were transcribed and assessed by the assistant that drafted the documents at S01's direction. Author (named in the Version History) and reviewer are both S01: this is a single-person project, so the review is not independent (risk recorded in [BC-001] and [PP-001]).

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Check that `PY` exists once the MIL-001 code is in place, then close criterion 6 | S01 | 2026-10-09 |

---

[DICT-001]: ../../dictionary.md
[QC-DICT-001]: ../../../framework/qc/artifacts/qc-dictionary.md
[QC-LANG-001]: ../../../framework/qc/artifacts/qc-language-domain.md
[BC-001]: ../../business-case.md
[PP-001]: ../../project-plan.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
