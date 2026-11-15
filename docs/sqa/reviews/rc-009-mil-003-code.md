# RC-009: Review of the MIL-003 code

## Metadata
| Key | Value |
| --- | --- |
| ID | RC-009 |
| CrossReference | [MIL-003], [QC-PY-001] |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Proposed | Jens Tirsvad Nielsen | S01 | Initial version | [38d31c8] |

---

## Artifact Under Review

- Instance reviewed: `src/turtle_race/` and `tests/` as changed by [MIL-003] (tasks 1 to 5, issues #11 to #15); `PY` has no ID of its own
- Checklist used: [QC-PY-001]
- Scope: full review
- Language and domain: n/a (technical type)
- Language reviewer: none

## Checklist Results

| # | Criterion | Status | Evidence/Notes |
| --- | --- | --- | --- |
| 1 | Packages, modules, functions, variables, classes and constants follow PEP 8 casing (`snake_case`, `PascalCase`, `UPPER_SNAKE`) | Pass | `ruff` rule set `N` passes. New modules `race` and `result` are `snake_case`, the new protocol `RandomLike` is `PascalCase`, functions and variables are `snake_case`; the test constants `FINISHING_DISTANCE`, `TRACK_LENGTH` and `COLORS` are `UPPER_SNAKE`. |
| 2 | Names state purpose in the domain's language; no unexplained abbreviations, no single-letter names outside tiny scopes | Pass | Names are the domain terms of DICT-001 and the lecture's (`play`, `run_round`, `random_distance`, `describe_result`, `is_race_on`, `winning_color`, `user_bet`). The one-letter names are `a` and `b` (the parameters of `RandomLike.randint`, as in `random.randint`), `x`, `y`, `d`, `t` in tiny comprehensions. |
| 3 | Code is produced by the project's formatter and passes its linter with no unexplained suppressions | Pass | `ruff check .` and `ruff format --check .` pass on 17 files; `grep` finds no `noqa` or `type: ignore` in `src` or `tests`. |
| 4 | Every function and method signature is type-annotated, including `-> None` | Pass | Every function and method in `src` and `tests` is annotated, including `-> None`; `mypy --strict` passes on 17 files. |
| 5 | No bare `except:`, no swallowed exceptions; specific exceptions are raised and the cause is kept (`raise ... from`) | Pass | `run_round` raises the specific `ValueError` (from `zip(strict=True)`, documented with `@throws` and tested) when turtles and colours differ in number. The one `except` is in the test helper `ScriptedRandom`, which re-raises `AssertionError ... from err` so the cause is kept (changed from `from None` during this review). Nothing is swallowed. |
| 6 | No mutable default arguments and no shadowed builtins | Pass | No mutable default argument. The defaults `rng = random` (a module) and `show = print` (a builtin function) are never mutated; ruff rule set `B` passes. No builtin is shadowed. |
| 7 | Files, locks and connections are managed with context managers | N-A | The code opens no file, lock or connection. |
| 8 | Public modules, classes and functions have docstrings that say what, not how | Pass | Every module, class and public function has a docstring with Doxygen commands (`@brief`, `@param`, `@return`, `@throws`); `doxygen Doxyfile` ends with 0 warnings and fails on an undocumented item or a wrong `@param` name. |
| 9 | Logging uses `logging`, not `print`; no secrets or personal data in log output | N-A | The code does not log. `print` is the player-facing output of the lecture (the result message), reached through the parameter `show`, which defaults to `print` and which tests replace to collect messages; S01 accepted this reading with this review's Go. No secret or personal data is in the code or in any message. |
| 10 | Classes and operations trace to the Design Class Diagram they implement; deviations are recorded | N-A | No Design Class Diagram exists, by the decision recorded in PP-001 (Open Issues: no use case or user story). The new protocol and functions trace to MIL-003 tasks 1 to 4 (issues #11 to #14) instead. |
| 11 | Tests exist for new behaviour, are named for the behaviour, and do not depend on order or the network | Pass | 72 tests pass; the 24 new ones are named for the behaviour and cover every new public function (`random_distance`, `run_round`, `describe_result`, `describe_no_bet`, `play`, `main`), the boundary (a turtle exactly on x = 230 has not won), a seeded race, and the import rule for the two new modules. They use fakes, a scripted or seeded random source, no file, no network, and none opens a window; none uses the global `random` generator. Not covered by a test: the default arguments `random` and `print`, exercised by running the game. |
| 12 | Type checker runs in strict mode without errors; `Any` is justified in a comment | Pass | `mypy` runs with `strict = true`; `Any` is not used. The `random` module satisfies `RandomLike` and the real `turtle.Screen` and `turtle.Turtle` satisfy `ScreenLike` and `TurtleLike`, as `game.main` is checked against them. |
| 13 | Dependencies are declared and pinned in the project's dependency file, none unused | Fail | Unchanged since RC-005 and RC-007: `dependencies = []`, and the `dev` extra has minimum versions only, no exact pins and no lock file. No dependency was added. Optional criterion. |

## Overall Verdict

Go — all Mandatory criteria pass or are not applicable (7, 9 and 10 have nothing to check, or no diagram to trace to); the one Fail is an Optional criterion, carried from RC-005 and RC-007, and has an action item. S01's verdict `Go` was given in chat on 2026-10-08, after the self-check results and the decisions below were presented. The checklist rows above were transcribed and assessed by the assistant that wrote the code at S01's direction, and the author and reviewer are the same person (S01), so the review is not independent (risk in [BC-001]). Checks re-run for this record: `ruff check`, `ruff format --check`, `mypy`, `pytest` (72 passed) and `doxygen Doxyfile` (0 warnings). `turtle` was also run for real with a stubbed prompt and no animation: a winning bet, a losing bet and no bet gave the expected message, exactly one turtle past x = 230, the turtles after it unmoved, and no movement without a bet; `python -m turtle_race` stayed at the prompt until it was stopped.

This review covers the code (row 11 of [MIL-003]). It does not cover row 7, the manual run by S01 against the lecture video, which has not been reported yet.

Deviations and decisions, recorded because no Design Class Diagram exists to hold them:

- The message `describe_no_bet` is not in the task list. It is shown when there is no valid bet, so that a mistyped colour does not leave a silent screen.
- The winner's colour is taken from the turtle's place in the colour list, not from `pencolor()` as in the lecture, because the real `pencolor()` returns a string or a tuple and would not fit a narrow protocol.
- The first turtle past the finish line in move order wins and ends the round at once, as the milestone text says; the lecture lets the pass continue and the last crossing turtle in that pass is named.
- `game.play` is new and `game.main` gained the parameters `rng` and `show`, so that the whole game runs under test with fakes.
- `RandomLike` and the methods `forward` and `xcor` were added to the protocols; `FakeTurtle` and `ScriptedRandom` are in `tests/fakes.py`.
- The README is finished (issue #15): Run, the messages, layout and the lecture names.

## Action Items

| Action | Owner | Due |
| --- | --- | --- |
| Play the finished game once against the lecture video and say whether it matches (row 7 of [MIL-003]; also the open action of RC-008) | S01 | 2026-10-13 |
| Close criterion 13 together with the open RC-005 and RC-007 action: pin the dev tools exactly, or accept minimum versions | S01 | 2026-10-15 |

---

[MIL-003]: ../../milestones/mil-003-the-race.md
[QC-PY-001]: ../../../framework/qc/code/qc-programming-python.md
[BC-001]: ../../business-case.md
[38d31c8]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/38d31c8babac85e5df42e1e1b92f17dc4b0f57d8
