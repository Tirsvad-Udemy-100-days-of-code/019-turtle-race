# Stakeholder Analysis: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | SA-001 |
| CrossReference | [BC-001], [MIL-004] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Added concern IDs CN-001 to CN-008 (QC-SA-001 criterion 9), the baseline concern, the baseline milestone in the communication table, a conflict about the stand-in reviewer and the traceability; set the domain to education; reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose

This analysis names the people and groups who have a stake in the Turtle Race
project, a solution to two lectures of Udemy's *100 Days of Code: The Complete
Python Pro Bootcamp* (day 19), and classifies each one on a power/interest
grid so the project knows how closely to involve them. The stakeholder IDs
(`S01` to `S03`) are the IDs every other artifact uses for owners, reviewers and
RACI (Responsible, Accountable, Consulted, Informed) assignments. The method is the power/interest grid: the quadrant decides how often and
with what deliverable a stakeholder is addressed.

The Product Owner stated S01, S02 and S03 and the deliverables of S02 and S03.
The Power and Interest levels of S02 and S03 were not stated; they are proposed
here and are open for confirmation by the reviewer.

## Stakeholder Summary Table

| ID | Name | Role/Title | Organization | Power Level | Interest Level | Quadrant | Primary Concern (Business Language) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S01 | Jens Tirsvad Nielsen | Course participant; Product Owner, developer and reviewer | Tirsvad (personal learning project) | HIGH | HIGH | Manage Closely | A correct, tested and documented solution of the assignment that is worth keeping and showing |
| S02 | Udemy coursists | Fellow course participants who share code and compare solutions | Udemy course community (external) | LOW | HIGH | Keep Informed | Readable, runnable code that uses the assignment's function names, with README instructions to run it |
| S03 | GitHub viewers | Visitors who browse the repository for ideas | Public (external) | LOW | LOW | Monitor | A clear repository description, topics and README, and no runtime dependencies to install |

## Power/Interest Classification Rationale

- **Manage Closely (S01):** S01 decides scope, writes the code, and reviews every
  artifact, so power and interest are both high. S01 is author and reviewer of
  the same documents; no independent reviewer exists in this project (see the
  conflict table).
- **Keep Informed (S02):** S02 cannot change the scope or accept a deliverable, so
  power is low. They compare solutions with their own, so interest in
  the code's readability and in the way to run it is high. They need the code
  and the README, not a say in the plan.
- **Monitor (S03):** S03 arrive by chance, do not take part and cannot influence
  the project, so power and interest are low. Their first impression is only the
  repository page, which is why description, topics and README are checked once.

## Primary Concerns and FURPS+ Mapping

FURPS+ stands for Functionality, Usability, Reliability, Performance, Supportability and the added constraints (design, implementation, interface, physical).

| Concern ID | Stakeholder | Concern | FURPS+ attribute |
| --- | --- | --- | --- |
| CN-001 | S01 | The game behaves as the two lectures describe: bet, six turtles, random race, winner compared with the bet | Functionality |
| CN-002 | S01 | Behaviour is proven by tests that run without a display | Reliability |
| CN-003 | S01 | Every step is a branch and a pull request, reviewed before the next | Supportability |
| CN-004 | S02 | The code is readable and keeps the assignment's names (`screen`, `user_bet`, `is_race_on`, `all_turtles`, `colors`, `y_positions`) | Usability |
| CN-005 | S02 | The README tells how to create the `.venv`, run the game and run the tests on their operating system | Usability |
| CN-006 | S03 | The repository page says what the project is, with description, topics and README | Usability |
| CN-007 | S03 | Nothing must be installed to run the game apart from Python itself | Implementation (constraint) |
| CN-008 | S01 | The project follows the common baseline of the framework, with a wiki in English, Danish and Malay | Supportability |

## Communication Requirements

| ID | Channel | Frequency | Deliverable | Phase / Milestone |
| --- | --- | --- | --- | --- |
| S01 | Pull request review in the git host | Once per milestone | Pull request with `Closes #N` lines and the review record | Every milestone ([PP-001]) |
| S02 | README in the repository | Once, updated when the game changes | Set-up, run and test instructions per operating system | [MIL-001], updated in [MIL-003] |
| S03 | Repository description, topics and README | Once, updated when the game changes | Description, topics and README overview | [MIL-001], checked in [MIL-003] |
| S01 | Pull request on the git host and end-of-run summary in chat | Once, for the baseline milestone | Documents, wiki and review records to read, and the stand-in decisions | [MIL-004] |
| S02, S03 | Wiki in English, Danish and Malay | Once, updated on change | Wiki pages | [MIL-004] |

## Conflicting Interests and Mitigations

| Conflict | Stakeholders | Mitigation |
| --- | --- | --- |
| S02 wants plain code in the style of the lecture; S01 wants constants, tests, Doxygen comments and packaging, which add structure | S01, S02 | Keep the lecture's identifiers and flow in the game loop; put the extra structure in separate modules (`constants.py`, pure functions) so the main flow stays readable |
| S03 wants nothing to install; S01 needs pytest and Doxygen | S01, S03 | The project has no runtime dependencies; pytest is an optional `dev` extra and Doxygen is a documentation tool that the README lists as optional |
| S01 is author and reviewer, so a review is not independent | S01 | Use the Quality Criteria (QC) checklists as the objective measure, record every review as an `RC-*`, and treat the pull request as the second look; recorded as a plan risk in [PP-001] |
| The documents of the baseline milestone are accepted by an AI stand-in for S01, so that review is not independent either | S01 | S01 authorised the stand-in for the baseline milestone only; every review record says `Mode: autonomous, not independent`, and the end-of-run summary lists each stand-in decision so that S01 can challenge it |

## Traceability Analysis

### Business Goal Alignment

| Stakeholder | Concern | Business Case objective |
| --- | --- | --- |
| S01 | Game behaves as the lectures describe (CN-001) | [BC-001] objective 1 |
| S01 | Tests run without a display (CN-002) | [BC-001] objective 3 |
| S01 | Every step is a branch and a pull request (CN-003) | [BC-001] objective 5 |
| S02 | Readable code with the assignment's names (CN-004) | [BC-001] objective 1 |
| S02 | README with run and test instructions (CN-005) | [BC-001] objectives 2 and 4 |
| S03 | Description, topics and README on the repository page (CN-006) | [BC-001] objective 6 |
| S03 | No runtime dependencies (CN-007) | [BC-001] objective 2 |
| S01 | The project follows the common baseline of the framework (CN-008) | [BC-001] objective 7 |

## Sign-Off

| Stakeholder | Decision | Date |
| --- | --- | --- |
| S01 | Pending review | |

---

[BC-001]: ./business-case.md
[PP-001]: ./project-plan.md
[MIL-001]: ./milestones/mil-001-project-foundation.md
[MIL-003]: ./milestones/mil-003-the-race.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[MIL-004]: ./milestones/mil-004-framework-baseline.md
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
