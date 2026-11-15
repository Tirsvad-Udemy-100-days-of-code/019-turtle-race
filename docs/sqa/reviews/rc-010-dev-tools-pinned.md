# RC-010: Delta review of the code after pinning the dev tools

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-010 |
| CrossReference | [RC-009], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Proposed | Jens Tirsvad Nielsen | S01 | Initial version | [b26b54a] |

---

## Artifact Under Review

- Instance reviewed: `src/turtle_race/` and `tests/` with the dependency file `pyproject.toml`, delivered by [MIL-001] to [MIL-003]; `PY` has no ID of its own
- Checklist used: [QC-PY-001]
- Scope: delta re-review of criterion 13. Reason: the criterion failed in RC-005, RC-007 and the latest record [RC-009], and only the dependency file `pyproject.toml` changed since (the dev tools are pinned). `src/` and `tests/` are identical to what [RC-009] reviewed (`git diff` against the review commit of RC-009 is empty). The other twelve rows of [RC-009] therefore still hold and are not transcribed again.
- Language and domain: n/a (technical type)
- Language reviewer: none

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Pass | `pyproject.toml` declares `dependencies = []` and pins the three direct dev tools exactly: `pytest==9.1.1`, `ruff==0.16.10`, `mypy==2.4.0` (before: `>=8`, `>=0.6`, `>=1.11`). None is unused: pytest runs the tests, ruff the lint and format checks, mypy the type check. In a brand-new virtual environment built with the README steps, `python -m pip install -e ".[dev]"` installed exactly these versions and `pip check` found no broken requirements; wheels for these versions exist for Linux and Python 3.13 (the continuous integration platform). Limits: the indirect dependencies (pluggy, packaging, pygments, ...) are not pinned and there is no lock or constraints file, and the build requirement `setuptools>=77` is a minimum. |

## Overall Verdict

Go — criterion 13 now passes, so no criterion of the code review fails any more. Because the other rows of [RC-009] still hold, this verdict covers the whole code: ten criteria pass, three are not applicable (7, 9 and 10, for the reasons given in RC-009), and none fails. S01's verdict `Go` was given in chat on 2026-10-08 ("Go, commit it, open the PR and write RC-010"), after the pins and their checks were presented. The assessment was made by the assistant that made the change at S01's direction, and the author and reviewer are the same person (S01), so the review is not independent (risk in [BC-001]). Checks run for this record: in a fresh environment with the pinned versions, `ruff check`, `ruff format --check`, `mypy` (strict) and `pytest` (72 passed) all pass.

This record closes the open action items about criterion 13 in RC-005, RC-007 and RC-009.

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Decide whether to also pin the indirect dependencies (a constraints file) and the build requirement `setuptools`; the criterion does not require it | S01 | 2026-10-15 |
| Update the Open Issues of the project plan: "Dev tools not pinned" is closed (the plan is in the open pull request 19) | S01 | 2026-10-15 |

---

[RC-009]: ./rc-009-mil-003-code.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[MIL-001]: ../../milestones/mil-001-project-foundation.md
[MIL-003]: ../../milestones/mil-003-the-race.md
[BC-001]: ../../business-case.md
[b26b54a]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/b26b54a63724a5b5089b5f36425041f9f9b8bfa2
