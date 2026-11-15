# MIL-003: The race

## Metadata
| Key | Value |
| --- | --- |
| ID | MIL-003 |
| CrossReference | [BC-001] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Reworded for the review: "result" instead of "verdict" for the outcome of a race | [230a224] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Set the domain to education (metadata only; content unchanged); reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose

This gate decides whether the second lecture, "Aaaand, we're off to the races!", is implemented and the repository is finished: the turtles race with random moves, the race ends at the finish line, the winner is announced and compared with the bet, and the README describes the finished game. The work is delivered on the branch `mil-003-the-race` and one pull request.

## Deliverable

The race in `src/turtle_race/` (`is_race_on`, the movement loop over `all_turtles`, finish detection, the result message) with tests in `tests/`, the README completed (Run, Project layout), and a source documentation build without warnings.

## Go / No-Go Criteria

| # | Criterion (objectively checkable) | Go | No-Go |
| --- | --- | --- | --- |
| 1 | The race starts only after a bet | `is_race_on` is False at the start and True only when `user_bet` is a colour of the list; with no bet the window stays open until a click and no turtle moves | A turtle moves without a bet |
| 2 | Each turtle moves a random distance every round | Every move is `random.randint(0, 10)` steps; a test with a seeded generator shows all distances in 0 to 10 | A distance outside 0 to 10, or all turtles move the same distance |
| 3 | The race ends at the finish line | The first turtle whose x is greater than 230 ends the race in the same round and no turtle moves after it | The race continues, or two turtles are named winner |
| 4 | The winner is announced | The colour of the winning turtle is in the message | No winner colour |
| 5 | The bet is compared with the winner | The message says the player won when the colour equals the bet, and lost otherwise | Wrong result in either case |
| 6 | The game rules are tested without a window | Tests with fake turtles cover moves, finish detection, winner and result; `pytest` exits 0 and no test opens a window | A test opens a window, or a rule is untested |
| 7 | S01 has played the game | One manual run against the lecture's video: bet, race, message | The game differs from the lecture |
| 8 | The README is finished | Run, Run the tests and Project layout describe the real commands and files; the instructions work on Windows PowerShell (S01) and the continuous integration (CI) run is green for Linux | A command in the README fails |
| 9 | The source is documented | Every public item has a Doxygen comment and `doxygen Doxyfile` ends with 0 warnings | Missing comment, or any warning |
| 10 | The repository page is complete | Description set and at least 5 topics on the git host | Empty description, or fewer topics |
| 11 | The code is reviewed | `RC-*` against `QC-PY-001` has the verdict `Go` | Verdict `No-Go` or `Go-with-conditions` |

## Dependencies

| Depends on | Reason |
| --- | --- |
| [MIL-002] | The screen, the bet and the list `all_turtles` of six turtles on the starting line are created there |

## Traceability

| Business Case objective / KPI / user story | Reference |
| --- | --- |
| Objective 1: game follows the lectures (random moves, finish, winner, message) | [BC-001], criterion 1 in Success Criteria |
| Objective 3: tests without a display | [BC-001], criterion 2 in Success Criteria |
| Objective 4: Doxygen and README | [BC-001], criteria 3, 4 in Success Criteria |
| Objective 5: one branch and one pull request per milestone | [BC-001], criterion 6 in Success Criteria |
| Objective 6: repository page | [BC-001], criterion 7 in Success Criteria |

## Ownership

| Role | Stakeholder ID (SA) |
| --- | --- |
| Owner | S01 |
| Approving reviewer | S01 |

## Target Date

2026-10-13 — last gateway, two days before the end of the plan on 2026-10-15; the two days are the buffer.

## Tasks

| # | Task | Summary | Needs its own Use Case/User Story? | Reference |
| --- | --- | --- | --- | --- |
| 1 | Add the race state and the start rule | Add `is_race_on`, False at the start and set to True only when the player has made a valid bet, as in the lecture (`if user_bet:`). Without a bet the window stays open until a click and nobody moves. Tested with a fake screen. | No | |
| 2 | Move the turtles at random | In the race loop, move every turtle in `all_turtles` by `random.randint(0, 10)` steps with `forward`. Put the distance in a small function that takes the random generator, so a test can seed it. | No | |
| 3 | Detect the finish and the winner | After each move, check whether the turtle's `xcor()` is greater than 230 (the lecture allows for the turtle's size). The first turtle that passes ends the race at once, so only one turtle can win; its colour is the winner. Tested with fake turtles. | No | |
| 4 | Announce the result | Add a pure function that builds the message from `user_bet` and the winning colour ("You've won! ..." or "You've lost! ...") and print it from `main()`. Tested for both results. | No | |
| 5 | Finish the README and the source documentation | Complete the README Run, Run the tests and Project layout sections for the finished game, check that `doxygen Doxyfile` ends with 0 warnings, and check the repository description and topics on the git host. Serves S02 and S03. | No | |

---

[BC-001]: ../business-case.md
[MIL-002]: ./mil-002-screen-bet-starting-line.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[230a224]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/230a2246ac937b3a74c3cdc03ba86220dcd25e65
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
