# Project Plan: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | PP-001 |
| CrossReference | [BC-001], [SA-001], [MIL-001], [MIL-002], [MIL-003] |
| Language | en |
| Domain | it |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Accepted | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |

---

## Purpose

This plan schedules the three milestones that deliver the Turtle Race
repository of [BC-001] within one week. Each milestone is one gateway
document, one branch and one pull request, so that every step is kept track of
and reviewed before the next one starts.

## Planning Assumptions

- Week 1 starts 2026-10-08; the plan ends by 2026-10-15, which leaves two days
  of buffer after the last gateway. All dates are proposed and need the Product
  Owner's confirmation (see Open Issues).
- Phase length: one to two days, sized for the spare time of S01, who owns
  every phase ([SA-001]).
- Gateway order follows the course: first the repository foundation, then the
  first lecture (screen, bet, starting line), then the second lecture (the race).
- One branch per milestone, named after it (`mil-001-project-foundation`,
  `mil-002-screen-bet-starting-line`, `mil-003-the-race`), and one pull request
  that closes the issues of that milestone with one `Closes #N` line each.
- Nothing is committed, pushed or merged until S01 asks; S01 reviews the working
  tree first.

## Gateway Schedule

| Gateway | Document | Window | Decision date | Owner | Stories | Main deliverable | Milestone |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Project foundation | [MIL-001] | 2026-10-08 to 2026-10-09 | 2026-10-09 | S01 | None (see Open Issues) | `pyproject.toml`, `.gitignore`, `constants.py`, README, `Doxyfile`, continuous integration (CI) workflow | [milestone-79] |
| Screen, bet and starting line | [MIL-002] | 2026-10-10 to 2026-10-11 | 2026-10-11 | S01 | None (see Open Issues) | Window, bet prompt and six turtles on the starting line, with tests | [milestone-80] |
| The race | [MIL-003] | 2026-10-12 to 2026-10-13 | 2026-10-13 | S01 | None (see Open Issues) | Random race, winner, win/lose message, finished README | [milestone-81] |

```plantuml
@startgantt
Project starts 2026-10-08
[MIL-001 Project foundation] starts 2026-10-08 and ends 2026-10-09
[MIL-002 Screen bet and starting line] starts 2026-10-10 and ends 2026-10-11
[MIL-003 The race] starts 2026-10-12 and ends 2026-10-13
[MIL-001 Go/No-Go] happens 2026-10-09
[MIL-002 Go/No-Go] happens 2026-10-11
[MIL-003 Go/No-Go] happens 2026-10-13
[Buffer] starts 2026-10-14 and ends 2026-10-15
@endgantt
```

## Scope Coverage

| Business Case scope item | Gateway |
| --- | --- |
| Screen set-up, bet input, six turtles at the starting line | [MIL-002] |
| Race loop, winner, win/lose message | [MIL-003] |
| Constants in `constants.py`; `src/`, `tests/`, `docs/` layout | [MIL-001] |
| `pyproject.toml`, Python `.gitignore`, `Doxyfile`, README, continuous integration workflow | [MIL-001], README finished in [MIL-003] |
| Repository description and topics | Done on 2026-10-08 on the git host; checked again in [MIL-003] |

## Dependencies

```
MIL-001 → MIL-002 → MIL-003
```

A No-Go on a gateway returns it to S01 for rework and moves every later date by
the same number of days; the two buffer days absorb up to two days of slip
before the end date of 2026-10-15 moves.

## Plan Risks

| Risk | Impact | Mitigation |
| --- | --- | --- |
| The planning documents take longer to review than the game takes to write | The first gateway slips | Review [BC-001], [SA-001] and this plan together in one sitting; keep the milestones small |
| Author and reviewer are the same person (S01) | A review can miss a defect | Use the QC checklists and the pull request as the second look; recorded in [BC-001] |
| The git host has no Actions runner | The CI workflow is never executed | Run the same commands locally before each pull request; decide later whether a runner is needed |
| Lecture details are only available as the summaries in the request | The game differs from the video | S01 compares the finished game with the video at the [MIL-003] Go/No-Go |

## Open Issues

- **Dates:** the start date, phase lengths and the end date 2026-10-15 are
  proposed and not given by the Product Owner; confirm or replace them.
- **Product Owner (PO) language:** the request is written in English, so `en` is recorded in
  `docs/artifact-registry.md`; the sections of every PO-language document follow
  it. Confirm, because a later change needs a new review of each document.
- **Stakeholder levels:** the Power and Interest levels of S02 and S03 in
  [SA-001] are proposals.
- **No user story or use case:** the tasks are written as build steps, so they
  are plain technical tasks. The player's goal (bet on a colour and watch the
  race) is covered by [BC-001] objective 1. If the goal should be modelled, add
  a Use Case Diagram, a user story and a use case and reference them from the
  task rows.
- **Governance and traceability matrix:** `GOV` and `TM` do not exist yet. The
  review process asks for both (sign-off route and the "Last Reviewed" column).
  Decide whether to create them before the first review record is written.
- **"Python greater than 3.13":** read as Python 3.13 or newer
  (`requires-python = ">=3.13"`); the machine of S01 has Python 3.13.14.
- **README template:** the Product Owner's README template is used. It differs
  from `framework/templates/README-template.md`, whose headings
  `framework/scripts/check-readme.sh` expects; that check is opt-in and stays
  off.
- **GitHub viewers:** [SA-001] names S03 as GitHub viewers, but the repository is
  on the Tirsvad git host. Confirm whether a GitHub mirror is wanted; none is
  planned.
- **Diagram check:** the Gantt chart above was not rendered because no PlantUML
  server is configured (`PLANTUML_URL`); render it before the review.
- **Sync:** the Milestones and Issues are not on the git host yet; the dry run
  of `sync-project.sh` is the next step, and `--apply` is S01's decision.

---

[BC-001]: ./business-case.md
[SA-001]: ./stakeholder-analysis.md
[MIL-001]: ./milestones/mil-001-project-foundation.md
[MIL-002]: ./milestones/mil-002-screen-bet-starting-line.md
[MIL-003]: ./milestones/mil-003-the-race.md
[milestone-79]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/79
[milestone-80]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/80
[milestone-81]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/81
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
