# MIL-001: Project foundation

## Metadata
| Key | Value |
| --- | --- |
| ID | MIL-001 |
| CrossReference | [BC-001] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Set the domain to education (metadata only; content unchanged); reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose

This gate decides whether the repository is ready to hold the game: a fresh clone can be set up from the README, the tests and the documentation build run, and every constant of the game lives in one module. The work is delivered on the branch `mil-001-project-foundation` and one pull request.

## Deliverable

The repository files that carry no game logic yet: `pyproject.toml`, the Python `.gitignore`, the package `src/turtle_race/` with `constants.py`, `tests/test_constants.py`, `README.md` following the Product Owner's template, `Doxyfile`, and the continuous integration workflow `.github/workflows/ci.yml`.

## Go / No-Go Criteria

| # | Criterion (objectively checkable) | Go | No-Go |
| --- | --- | --- | --- |
| 1 | In a fresh clone, `python -m venv .venv`, `python -m pip install --upgrade pip` and `python -m pip install -e ".[dev]"` succeed in Windows PowerShell | All three commands exit 0 | Any command fails |
| 2 | `pytest` runs | Exit code 0, at least one test of `constants.py`, no window opened | Failing test, or no test of `constants.py` |
| 3 | `pyproject.toml` states the Python version and the dependencies | `requires-python = ">=3.13"`, `dependencies = []`, a `dev` extra with pytest | Any of the three is missing or different |
| 4 | The `.gitignore` protects local files | `git check-ignore .venv .env __pycache__` lists all three | One of them is not ignored |
| 5 | `constants.py` holds the lecture's values | Screen width and height, colour list, starting x, finish x, y spacing, step range and turtle shape are constants with Doxygen comments, and no other module defines them | A value of the list is a literal in another module |
| 6 | `doxygen Doxyfile` builds the source documentation | Ends with 0 warnings and writes HTML for `src/` | Any warning, or no output |
| 7 | The README follows the Product Owner's template | Every heading of the template in the given order, with commands for Windows PowerShell, Linux Debian and macOS | A heading is missing, out of order, or a section has no commands |
| 8 | The continuous integration (CI) workflow exists | The workflow installs `.[dev]` and runs `pytest` on Python 3.13 | No workflow, or it does not run the tests |
| 9 | The code is reviewed | `RC-*` against `QC-PY-001` has the verdict `Go` | Verdict `No-Go` or `Go-with-conditions` |
| 10 | No secret is in the change | `.env` is not tracked and no token appears in any changed file | A token is found in the diff |

## Dependencies

| Depends on | Reason |
| --- | --- |
| [PP-001] accepted | The plan schedules this gateway; the plan-first gate needs it before any code |
| This milestone accepted with a `Go` review | The plan-first gate allows no file under `src/` or `tests/` before that |

## Traceability

| Business Case objective / KPI / user story | Reference |
| --- | --- |
| Objective 2: reproducible environment, no runtime dependencies | [BC-001], criteria 3, 5 in Success Criteria |
| Objective 3: tests without a display | [BC-001], criterion 2 in Success Criteria |
| Objective 4: Doxygen and README | [BC-001], criteria 3, 4 in Success Criteria |
| Objective 6: repository page | [BC-001], criterion 7 in Success Criteria |

## Ownership

| Role | Stakeholder ID (SA) |
| --- | --- |
| Owner | S01 |
| Approving reviewer | S01 |

## Target Date

2026-10-09 — first of three gateways, inside the one-week plan of [PP-001] that ends 2026-10-15.

## Tasks

| # | Task | Summary | Needs its own Use Case/User Story? | Reference |
| --- | --- | --- | --- | --- |
| 1 | Add pyproject.toml | Create `pyproject.toml` for the `turtle-race` project with `requires-python = ">=3.13"`, an empty `dependencies` list, an optional `dev` extra with pytest, the `src` layout for the package `turtle_race`, and the pytest settings (`testpaths = ["tests"]`). Serves objective 2 of the Business Case: a reproducible environment without runtime dependencies. | No | |
| 2 | Add the Python .gitignore | Add a `.gitignore` for Python: bytecode, `.venv/`, build and packaging output, pytest and Doxygen output. Also ignore `.env`, so the personal tokens can never be committed or become part of the project. | No | |
| 3 | Create the package skeleton with constants.py | Create `src/turtle_race/__init__.py` and `src/turtle_race/constants.py` with the values of the two lectures as `UPPER_SNAKE` constants with Doxygen comments: screen width 500 and height 400, the colours red, orange, yellow, green, blue and purple, starting x -230, finish x 230, vertical spacing, step range 0 to 10 and the turtle shape. Add `tests/test_constants.py` that checks them (six distinct colours, start left of finish, positions inside the screen). | No | |
| 4 | Add the README | Write `README.md` with the Product Owner's template (Requirements, Set up for Windows PowerShell, Linux Debian and macOS, Run, Run the tests, Continuous integration, Build the source documentation, Project layout, License). Document creating a local `.venv`, `python -m pip install --upgrade pip` and `python -m pip install -e ".[dev]"`; name `python3-tk` and Debian 13 for Linux. The Run section is completed in MIL-003. Serves S02 and S03. | No | |
| 5 | Add the Doxyfile | Add a `Doxyfile` that reads `src/`, writes to `build/doxygen`, extracts documentation for Python (Doxygen comment style, `OPTIMIZE_OUTPUT_JAVA`) and treats warnings as failures, and document the command `doxygen Doxyfile` in the README. | No | |
| 6 | Add the continuous integration workflow | Add `.github/workflows/ci.yml` (read by GitHub and by Gitea Actions): check out, set up Python 3.13, `python -m pip install --upgrade pip`, `python -m pip install -e ".[dev]"`, run `pytest`. The tests need no display. | No | |

---

[BC-001]: ../business-case.md
[PP-001]: ../project-plan.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
