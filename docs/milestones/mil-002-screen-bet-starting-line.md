# MIL-002: Screen, bet and starting line

## Metadata
| Key | Value |
| --- | --- |
| ID | MIL-002 |
| CrossReference | [BC-001] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Reworded for the review: `game.py` layout, "prompt" for "dialog", new Go/No-Go row 7 (importing opens no window) | [15a8fcf] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Set the domain to education (metadata only; content unchanged); reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose

This gate decides whether the first lecture, "Understanding the Turtle Coordinate System", is implemented: the game sets up a 500 by 400 screen, asks the player for a bet, and places six coloured turtles on the starting line. The work is delivered on the branch `mil-002-screen-bet-starting-line` and one pull request.

## Deliverable

The game start in `src/turtle_race/` (`python -m turtle_race` opens the window, asks for the bet and shows the six turtles waiting on the starting line, then waits for a click) with the functions for screen set-up, bet input, starting positions and turtle creation, and their tests in `tests/`. The lecture's names are kept: `screen`, `user_bet`, `colors`, `y_positions`, `all_turtles`.

## Go / No-Go Criteria

| # | Criterion (objectively checkable) | Go | No-Go |
| --- | --- | --- | --- |
| 1 | `python -m turtle_race` opens the window | Width 500 and height 400, set with `screen.setup(width=..., height=...)` from `constants.py` | Other size, or literals instead of constants |
| 2 | A prompt asks for the bet | The prompt is shown after the screen is set up and the answer is stored in `user_bet` | No prompt, or another variable name |
| 3 | The answer is normalised | Leading and trailing blanks and letter case are ignored; a cancelled prompt, an empty answer and a colour that is not in the list give "no bet" | Any of these raises an exception |
| 4 | Six turtles stand on the starting line | One turtle per colour of the list, shape `turtle`, all at x = -230, six distinct y values, evenly spaced, inside -200 to 200 | Fewer or more turtles, equal y values, or uneven spacing |
| 5 | The turtles are kept in `all_turtles` | A list of six turtle objects in the order of the colour list | Turtles are not kept, so they cannot move later |
| 6 | The functions are tested without a window | `pytest` exits 0; tests use fakes for screen and turtle; no test opens a window | A test opens a window, or a public function has no test |
| 7 | Importing the package opens no window | A test imports every module of `turtle_race` in a fresh interpreter and `turtle` is not among the imported modules | `turtle` is imported, or the test is missing |
| 8 | The source is documented | Every new public item has a Doxygen comment and `doxygen Doxyfile` ends with 0 warnings | Missing comment, or any warning |
| 9 | The code is reviewed | `RC-*` against `QC-PY-001` has the verdict `Go` | Verdict `No-Go` or `Go-with-conditions` |

## Dependencies

| Depends on | Reason |
| --- | --- |
| [MIL-001] | `pyproject.toml`, `constants.py`, the package and the test set-up are created there |

## Traceability

| Business Case objective / KPI / user story | Reference |
| --- | --- |
| Objective 1: game follows the lectures (window, bet, six turtles on a starting line) | [BC-001], criterion 1 in Success Criteria |
| Objective 3: tests without a display | [BC-001], criterion 2 in Success Criteria |
| Objective 5: one branch and one pull request per milestone | [BC-001], criterion 6 in Success Criteria |

## Ownership

| Role | Stakeholder ID (SA) |
| --- | --- |
| Owner | S01 |
| Approving reviewer | S01 |

## Target Date

2026-10-11 — second gateway, two days after [MIL-001] and inside the plan that ends 2026-10-15.

## Tasks

| # | Task | Summary | Needs its own Use Case/User Story? | Reference |
| --- | --- | --- | --- | --- |
| 1 | Add the game entry point and screen set-up | Create `src/turtle_race/game.py` with a `main()` that creates the `Screen`, calls `screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)` with keyword arguments, and ends with `screen.exitonclick()` as the starter file in `turtle-race-start.zip` does, and `src/turtle_race/__main__.py` that calls it, so `python -m turtle_race` starts the game. `main()` accepts a screen and a turtle class so that tests run without a window; without them it imports `turtle` itself. Importing the package must not open a window. | No | |
| 2 | Add the bet prompt | Add `ask_bet` that calls `screen.textinput(title=..., prompt=...)` and returns the normalised colour or no bet, plus a pure `normalize_bet` for trimming, letter case and the check against the colour list. The answer is kept in `user_bet`. Tests use a fake screen. | No | |
| 3 | Calculate the starting positions | Add a pure function that returns the y values of the starting line, evenly spaced and inside the vertical range -200 to 200 (the lecture's `y_positions`), and uses the starting x from `constants.py`. Tested for count, uniqueness and spacing. | No | |
| 4 | Create the turtles at the starting line | Add `create_turtles` that makes one `Turtle(shape="turtle")` per colour, lifts the pen, sets the colour, moves it with `goto(x=..., y=...)` to its starting position and returns the list kept as `all_turtles`. The turtle class is passed in, so tests use a fake and no window opens. | No | |

---

[BC-001]: ../business-case.md
[MIL-001]: ./mil-001-project-foundation.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[15a8fcf]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/15a8fcf906bc9dcfb8a157b38a557f945d36e772
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
