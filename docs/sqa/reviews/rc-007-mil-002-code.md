# RC-007: Review of the MIL-002 code

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-007 |
| CrossReference | [MIL-002], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Proposed | Jens Tirsvad Nielsen | S01 | Initial version | [817b627] |

---

## Artifact Under Review

- Instance reviewed: `src/turtle_race/` and `tests/` as changed by [MIL-002] (tasks 1 to 4, issues #7 to #10); `PY` has no ID of its own
- Checklist used: [QC-PY-001]
- Scope: full review
- Language and domain: n/a (technical type)
- Language reviewer: none

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Packages, modules, functions, variables, classes and constants follow PEP 8 casing (`snake_case`, `PascalCase`, `UPPER_SNAKE`) | Pass | `ruff` rule set `N` passes. Modules are `snake_case` (`starting_line`, `protocols`), classes `PascalCase` (`ScreenLike`, `TurtleLike`, `FakeScreen`), functions `snake_case`, constants `UPPER_SNAKE` (`BET_TITLE`, `BET_PROMPT`). |
| 2 | Names state purpose in the domain's language; no unexplained abbreviations, no single-letter names outside tiny scopes | Pass | Names are the domain terms of DICT-001 and the lecture's own (`set_up_race`, `ask_bet`, `user_bet`, `all_turtles`, `new_turtle`, `starting_positions`). Short names are limited to `x`, `y` (coordinates) and `lower`, `upper` in comprehensions. |
| 3 | Code is produced by the project's formatter and passes its linter with no unexplained suppressions | Pass | `ruff check .` and `ruff format --check .` pass on 13 files; `grep` finds no `noqa` or `type: ignore` in `src` or `tests`. |
| 4 | Every function and method signature is type-annotated, including `-> None` | Pass | Every function and method in `src` and `tests` is annotated, including `-> None`; `mypy --strict` passes on 13 files. |
| 5 | No bare `except:`, no swallowed exceptions; specific exceptions are raised and the cause is kept (`raise ... from`) | Pass | `starting_y_positions` raises the specific `ValueError` for a negative count (tested with `pytest.raises`). There is no `except` anywhere, so nothing is swallowed and no cause needs chaining. |
| 6 | No mutable default arguments and no shadowed builtins | Pass | The only default arguments are the immutable tuple `TURTLE_COLORS` and `None`; no builtin is shadowed (`ruff` rule set `B` passes). |
| 7 | Files, locks and connections are managed with context managers | N-A | The code opens no file, lock or connection. `subprocess.run` in `tests/test_imports.py` waits for the child process and needs no context manager. |
| 8 | Public modules, classes and functions have docstrings that say what, not how | Pass | Every module and class has a docstring; every public function has a docstring with Doxygen commands (`@brief`, `@param`, `@return`, `@throws`); `doxygen Doxyfile` ends with 0 warnings and fails on an undocumented item or a misspelled `@param` (both tested). Test functions and the methods of the test fakes have no docstring: their names state the behaviour. |
| 9 | Logging uses `logging`, not `print`; no secrets or personal data in log output | N-A | The code neither logs nor prints (`grep` finds no `print(`); the result message is MIL-003. No secret or personal data is in the code. |
| 10 | Classes and operations trace to the Design Class Diagram they implement; deviations are recorded | N-A | No Design Class Diagram exists, by the decision recorded in PP-001 (Open Issues: no use case or user story). The classes (`ScreenLike`, `TurtleLike`, the test fakes) and functions trace to MIL-002 tasks 1 to 4 (issues #7 to #10) instead. |
| 11 | Tests exist for new behaviour, are named for the behaviour, and do not depend on order or the network | Pass | 48 tests pass; the 39 new ones are named for the behaviour and cover every new public function (`normalize_bet`, `ask_bet`, `starting_y_positions`, `starting_positions`, `create_turtles`, `set_up_race`, `main`) and the import rule. They use fakes, no file, no network and no shared state, and none opens a window. Not covered by a test: the `if __name__ == "__main__"` line, checked by launching `python -m turtle_race`. |
| 12 | Type checker runs in strict mode without errors; `Any` is justified in a comment | Pass | `mypy` runs with `strict = true`; `Any` is not used. The real `turtle.Screen` and `turtle.Turtle` are checked against the protocols in `game.main`. `TurtleFactory = Callable[..., TurtleLike]` does not check the `shape=` keyword. |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Fail | Unchanged since RC-005: `dependencies = []`, and the `dev` extra has minimum versions only, no exact pins and no lock file. No dependency was added. Optional criterion. |

## Overall Verdict

Go — all Mandatory criteria pass or are not applicable (7, 9 and 10 have nothing to check, or no diagram to trace to); the one Fail is an Optional criterion, carried from RC-005, and has an action item. S01's verdict `Go` was given in chat on 2026-10-08, after the self-check results were presented. The checklist rows above were transcribed and assessed by the assistant that wrote the code at S01's direction, and the author and reviewer are the same person (S01), so the review is not independent (risk in [BC-001]). Checks re-run for this record: `ruff check`, `ruff format --check`, `mypy`, `pytest` (48 passed) and `doxygen Doxyfile` (0 warnings). `turtle` was also run for real: the stubbed-prompt smoke test gave a 500 by 400 screen, the bet `red` and six turtles at x = -230 with y = -70 to 80, and `python -m turtle_race` stayed at the prompt until it was stopped.

Deviations and decisions, recorded because no Design Class Diagram exists to hold them:

- `main()` imports `turtle` inside the function, against the convention of imports at the top. This is deliberate: importing the package must open no window and must not need `tkinter` (Go/No-Go row 7 of [MIL-002], tested in `tests/test_imports.py`).
- `Doxyfile` sets `PYTHON_DOCSTRING = NO` so that Doxygen reads its commands in docstrings, and `WARN_NO_PARAMDOC = NO` because Doxygen asks for an `@return` even for `-> None`. An undocumented item and a wrong `@param` name still fail the build.
- A colour that is not in the list counts as "no bet", so no race starts for it; the lecture would race and the player would always lose.
- Task 3 is split into `starting_y_positions` (the lecture's `y_positions`) and `starting_positions` (adds the starting x).
- Narrow protocols (`ScreenLike`, `TurtleLike`) stand between the game and `turtle`, so rules are tested with fakes in `tests/fakes.py`.
- The constants `BET_TITLE` and `BET_PROMPT` were added to `constants.py` (the lecture's wording).
- The README Run section, status and layout were updated for what exists now; completing the README stays with MIL-003 task 5 (issue #15).

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Close criterion 13 together with the open RC-005 action item: pin the dev tools exactly, or accept minimum versions | S01 | 2026-10-15 |

---

[MIL-002]: ../../milestones/mil-002-screen-bet-starting-line.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[BC-001]: ../../business-case.md
[817b627]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/817b62717e152c4f6e90b158f6876f661f22b7f4
