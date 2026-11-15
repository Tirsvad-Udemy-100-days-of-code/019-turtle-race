# RC-005: Review of the MIL-001 code

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-005 |
| CrossReference | [MIL-001], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Proposed | Jens Tirsvad Nielsen | S01 | Initial version | [397dec9] |

---

## Artifact Under Review

- Instance reviewed: `src/turtle_race/` and `tests/`, the Python source delivered by [MIL-001] (task 3, issue #3); `PY` has no ID of its own
- Checklist used: [QC-PY-001]
- Scope: full review
- Language and domain: n/a (technical type)
- Language reviewer: none

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Packages, modules, functions, variables, classes and constants follow PEP 8 casing (`snake_case`, `PascalCase`, `UPPER_SNAKE`) | Pass | `ruff` rule set `N` (pep8-naming) passes; modules, functions and variables are `snake_case`, constants `UPPER_SNAKE` (`SCREEN_WIDTH`, `TURTLE_COLORS`, ...), package `turtle_race`. |
| 2 | Names state purpose in the domain's language; no unexplained abbreviations, no single-letter names outside tiny scopes | Pass | Names are the domain terms of DICT-001 (`START_X`, `FINISH_X`, `MIN_DISTANCE`, `TURTLE_COLORS`); the only short names are the comprehension variables `index`, `y`, `lower`, `upper`. |
| 3 | Code is produced by the project's formatter and passes its linter with no unexplained suppressions | Pass | `ruff check .` and `ruff format --check .` pass on 3 files, configured in `pyproject.toml`; `grep` finds no `noqa` or `type: ignore`. |
| 4 | Every function and method signature is type-annotated, including `-> None` | Pass | Every function in `src` and `tests` has parameter and return annotations (`-> None`, `-> list[int]`); `mypy --strict` passes. |
| 5 | No bare `except:`, no swallowed exceptions; specific exceptions are raised and the cause is kept (`raise ... from`) | N-A | No exception handling in the code; `grep` finds no `except`. |
| 6 | No mutable default arguments and no shadowed builtins | Pass | No function has a default argument and no builtin is shadowed (`ruff` rule set `B` passes). |
| 7 | Files, locks and connections are managed with context managers | N-A | The code opens no file, lock or connection. |
| 8 | Public modules, classes and functions have docstrings that say what, not how | Pass | Both modules and the helper `starting_y_values` have docstrings; every constant has a Doxygen `##` comment, and Doxygen fails the build on an undocumented item (tested). Test functions have no docstrings: their names state the behaviour. |
| 9 | Logging uses `logging`, not `print`; no secrets or personal data in log output | N-A | The code neither logs nor prints (`grep` finds no `print(`); no secret or personal data is in the code (checked against the values in `.env` on 2026-10-08). |
| 10 | Classes and operations trace to the Design Class Diagram they implement; deviations are recorded | N-A | The code has no classes or operations, so there is no Design Class Diagram to trace to; `constants.py` implements MIL-001 task 3 (issue #3). |
| 11 | Tests exist for new behaviour, are named for the behaviour, and do not depend on order or the network | Pass | `tests/test_constants.py` has 9 tests named for the behaviour (`test_start_is_left_of_finish`, ...); they use no files, no network and no shared state, and `pytest` passes. |
| 12 | Type checker runs in strict mode without errors; `Any` is justified in a comment | Pass | `mypy` runs with `strict = true` and reports no issues; `Any` is not used. |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Fail | `dependencies = []`, so no runtime dependency can be unused. The `dev` extra declares pytest, ruff and mypy with minimum versions only, not exact pins, and has no lock file. Optional criterion. |

## Overall Verdict

Go — all Mandatory criteria pass or are not applicable (5, 7, 9 and 10 have nothing to check in a constants-only module); the one Fail is an Optional criterion and has an action item. S01's verdict `Go` was given in chat on 2026-10-08, after the self-check results were presented. The checklist rows above were transcribed and assessed by the assistant that wrote the code at S01's direction, and the author and reviewer are the same person (S01), so the review is not independent (risk in [BC-001]). Checks re-run for this record: `ruff check`, `ruff format --check`, `mypy`, `pytest` (9 passed) and `doxygen Doxyfile` (0 warnings).

Deviations from the accepted milestone text, recorded here because no Design Class Diagram exists to hold them:

- The `dev` extra holds ruff and mypy besides pytest, to meet criteria 3 and 12 of this checklist.
- Doxygen cannot create a nested output folder, so `Doxyfile` sets `OUTPUT_DIRECTORY = build` and `HTML_OUTPUT = doxygen`; the result is still `build/doxygen/index.html`.
- ruff is limited to the Python sources, because ruff 0.16 also formats Markdown.
- The licence field is `AGPL-3.0-only`, taken from the `LICENSE` file; `-or-later` is not claimed.

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Decide whether to pin the dev tools exactly (for example with a constraints file) and close criterion 13 | S01 | 2026-10-15 |
| Confirm `AGPL-3.0-only` against `AGPL-3.0-or-later` for the `license` field in `pyproject.toml` | S01 | 2026-10-09 |

---

[MIL-001]: ../../milestones/mil-001-project-foundation.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[BC-001]: ../../business-case.md
[397dec9]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/397dec98ffd3bd834417e22cecdf5f380183143a
