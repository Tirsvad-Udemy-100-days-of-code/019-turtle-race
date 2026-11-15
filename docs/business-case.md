# Business Case: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | BC-001 |
| CrossReference | [SA-001], [PP-001], [MIL-004] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Added objective 7, success criterion 8, a scope item, a constraint exception, an assumption and a risk for the baseline milestone MIL-004; set the domain to education; reviewed in autonomous mode, not independent | [acd540c] |

---

## Executive Summary

Turtle Race is the day-19 assignment of Udemy's *100 Days of Code: The
Complete Python Pro Bootcamp*: a game in which the player bets on the colour of
one of six turtles and watches them race across a Python `turtle` window. The
course delivers only a three-line starter file and two lectures. This project
turns them into a small, finished repository: a game that follows the lectures,
tests that run without a display, source documentation, and a README that lets
another course participant create a virtual environment and run everything. It
has no runtime dependencies and is planned in three milestones, each delivered
by one branch and one pull request; a fourth milestone later brought it to the baseline of the framework.

## Methodological and Standards Foundation

- **Process:** the Software Quality Assurance (SQA) and Quality Criteria (QC) framework mounted at `framework/`: Business Case,
  Stakeholder Analysis, Project Plan, milestones, tasks synced as issues, then
  code, each step reviewed before the next. Analysis follows Larman, *Applying
  UML and Patterns*.
- **Quality model:** ISO/IEC 25010:2023; every QC criterion is tagged with a
  characteristic of it.
- **Code:** PEP 8, PEP 257 and PEP 484, reviewed against `QC-PY-001`; comments
  in Doxygen style; tests with pytest.
- **Domain terms:** the lecture's own terms are used (turtle, screen, bet,
  starting line, finish line, race).

## Problem Statement

- The course provides a starter file (`main.py`, three statements) and two
  video lectures. The finished solution lives in the participant's head and in
  one loose script.
- A loose script cannot be run by someone else without guessing the Python
  version, the environment and the way to start it.
- A turtle program opens a window, so it is normally not tested, and
  mistakes in the race rules are found only by watching.
- A repository without description, topics or README is hard to find and hard to
  judge for the people who browse for ideas.

## Business Opportunity

A single finished, reproducible repository shows the whole path from
assignment to documented, tested code. It can be compared with solutions of
other participants, shared, and reused as the pattern for the following days of
the course.

## Objectives

| # | Objective |
| --- | --- |
| 1 | Deliver a runnable game that follows the two lectures: a 500 by 400 screen, a text input for the bet, six coloured turtles on a starting line, random moves of 0 to 10 steps, a finish line at x = 230, and a message that says whether the bet won |
| 2 | Provide a reproducible environment: Python 3.13 or newer, a local `.venv`, a `pyproject.toml`, and zero runtime dependencies |
| 3 | Prove the behaviour with pytest tests that need no display |
| 4 | Document the project: Doxygen comments in the source with a `Doxyfile`, and a README with set-up instructions for Windows PowerShell, Linux Debian and macOS |
| 5 | Keep every step traceable: one branch and one pull request per milestone, each pull request closing the issues it completes |
| 6 | Publish the repository with a description and topics |
| 7 | Bring the finished project to the common baseline of the framework: the adopted framework release, a wiki in English, Danish and Malay, the README in the framework template, complete licence metadata, a traceability matrix and review records ([MIL-004]) |

## Scope

### In Scope

- The game of the two lectures: screen set-up, bet input, six turtles at the
  starting line, race loop, winner, win/lose message.
- Constants in `constants.py`; source in `src/`, tests in `tests/`, documents in
  `docs/`.
- `pyproject.toml`, Python `.gitignore`, `Doxyfile`, `README.md` following the
  Product Owner's template, a continuous integration (CI) workflow.
- Repository description and topics on the git host.
- The baseline milestone [MIL-004]: framework release, wiki in English, Danish and Malay, README in the framework template, licence metadata, traceability matrix and review records. It changes no behaviour of the game.

### Out of Scope

- Anything the lectures do not cover: stakes or money, several rounds, scores,
  sound, a graphical menu, other numbers of turtles chosen by the player.
- Packaging for or publishing to PyPI.
- A mirror of the repository on GitHub (the repository lives on the Tirsvad git
  host; see Open Issues of [PP-001]).
- Runtime dependencies of any kind.
- Using or testing the tokens in `.env`; the file is for personal use only and
  is never imported by the project.
- Any change to `src/` or `tests/` in the baseline milestone.

## Expected Benefits

### Tangible Benefits

- A finished game that runs with one command after the README steps.
- A test suite that can run in continuous integration without a display.
- Generated source documentation.
- A repository page with description, topics and README.

### Intangible Benefits

- Practice with the `turtle` coordinate system, `random` and lists of
  objects, which is the aim of the lectures.
- A pattern for the following days of the course.
- Confidence from a step-by-step, reviewed delivery.

## Strategic Alignment

The project supports the participant's goal of finishing the bootcamp with
repositories that other people can read, run and learn from, and it exercises
the framework's rule that planning, review and code stay in step.

## Success Criteria

| # | Criterion | Target | Measure |
| --- | --- | --- | --- |
| 1 | The game follows the lectures | Screen 500 by 400; six turtles at x = -230 with distinct y values; every move is 0 to 10 steps; the race ends when a turtle passes x = 230; the message names the winner colour and says win or lose | Manual run by S01 against the Go/No-Go list of [MIL-003], plus the matching tests |
| 2 | Tests are green and need no display | 100% of tests pass; 0 tests open a window; at least one test per public function of the logic modules | `pytest` exit code 0 locally and in CI |
| 3 | The set-up steps work | A fresh clone reaches a green `pytest` by following the README alone, on Windows PowerShell (by S01) and on Linux (by CI) | One run per operating system, recorded in the pull request |
| 4 | Source documentation builds | `doxygen Doxyfile` ends with 0 warnings | Doxygen output |
| 5 | No runtime dependencies | 0 entries in `[project].dependencies` | `pyproject.toml` |
| 6 | Steps are traceable | Every milestone merged by pull request (3 of 3 at the start, 4 of 4 with [MIL-004]), each description with one `Closes #N` line per completed issue | Pull request list and issue states |
| 7 | The repository page is complete | Non-empty description and at least 5 topics | Git host (met on 2026-10-08: description set, 10 topics) |
| 8 | The baseline milestone is done (objective 7) | Wiki pages in 3 languages, `framework/scripts/check-readme.sh` exits with code 0, 100 % of the continuous integration (CI) checks of the pull request of [MIL-004] pass | Files in `docs/wiki/`, the script exit code and the pull request status on the git host |

## Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| `tkinter` is missing from the Python installation (typical on Debian) | The game cannot start | README lists `python3-tk` for Debian; the logic modules do not import `turtle` at module level |
| Debian 12 ships Python 3.11, below the required 3.13 | Linux set-up fails | README states Debian 13 or newer, or a separately installed Python 3.13 |
| A turtle window cannot be opened in continuous integration | The tests cannot cover the game | Keep game rules in pure functions and test them with fakes and a seeded random generator; only `main` opens a window |
| The git host has no Actions runner | The continuous integration workflow is never executed | Provide the workflow file and run the same commands locally; recorded as an open issue |
| Author and reviewer are the same person (S01) | A defect can pass review unnoticed | Review against the QC checklists, record each review as an `RC-*`, and let the pull request be the second look |
| The lecture's names conflict with PEP 8 or testability | Code is either unreadable to S02 or not testable | Keep the lecture's identifiers (they are already `snake_case`) and move only the rules into functions |
| Tokens in `.env` leak into the repository | Credentials exposed | `.env` is in `.gitignore`, is never imported, and is not part of any task |
| The documents of the baseline milestone [MIL-004] are reviewed by an AI stand-in for S01 | Medium: a defect is missed because the review is not independent | Every review record of the baseline says `Mode: autonomous, not independent`, and the end-of-run summary lists it for challenge |

## Assumptions

- Python 3.13 or newer with `tkinter` is available on the machines that run
  the game.
- S01 is the only person who reviews and accepts artifacts.
- The git host is the Tirsvad Gitea instance, and its issues and milestones
  are used for tracking.
- The starter file in `turtle-race-start.zip` is the only code provided by the
  course; the lecture text is the only specification of the game.
- The baseline milestone [MIL-004] is finished within one week of its own start, 2026-11-15, by 2026-11-22. For that milestone only, an AI stand-in for S01 reviews and accepts the changed documents.

## Constraints

- Python 3.13 or newer, in a virtual environment (`venv`).
- pytest for tests; `constants.py` for constants; `pyproject.toml` for
  project configuration; a Python `.gitignore`; Doxygen comments in the source
  and a `Doxyfile`.
- Folder structure `src/`, `tests/`, `docs/`.
- No runtime dependencies unless needed.
- Effort budget of about one week; the plan ends on 2026-10-15 (proposed, see [PP-001]). The exception is the baseline milestone [MIL-004], which ends by 2026-11-22.
- Nothing is committed, pushed or merged without the Product Owner's request;
  changes are reviewed in the working tree first. The exception is the baseline milestone: there S01 has authorised the assistant to commit, push, open the pull request and merge it in autonomous mode.
- The plan gate holds: no file under `src/` or `tests/` before an accepted,
  reviewed milestone that lists the task.

## Cost–Benefit Assessment

The assessment is qualitative on purpose: this is an unpaid learning project
with one participant, so money does not measure either side.

| Costs | Benefits |
| --- | --- |
| About one week of S01's spare time, including reviews | A finished and shareable repository (objectives 1 to 6) |
| Review effort for the planning documents, which is large compared with the size of the game | A traceable, repeatable way of working that later days of the course can reuse |
| Doxygen and pytest as development tools (not runtime) | Source documentation and automatic checks |

## Stakeholders

| Stakeholder ID (SA) | Interest in this project |
| --- | --- |
| S01 | Owns the scope, writes the code and reviews every artifact; wants objectives 1 to 7 |
| S02 | Needs readable, runnable code with the assignment's names and README instructions (objectives 1, 2 and 4) |
| S03 | Needs a clear repository page and nothing to install (objectives 2, 4 and 6) |

## Recommendation

Proceed — the scope is small and fully specified by the lectures, the cost is a
week of the Product Owner's time, and the result is a reusable, documented
repository.

---

[SA-001]: ./stakeholder-analysis.md
[PP-001]: ./project-plan.md
[MIL-003]: ./milestones/mil-003-the-race.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[MIL-004]: ./milestones/mil-004-framework-baseline.md
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
