# Project Plan: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | PP-001 |
| CrossReference | [BC-001], [SA-001], [MIL-001], [MIL-002], [MIL-003], [MIL-004] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Open Issues: the course starter item is closed (the zip is ignored, pull request 20) | [d7e8aef] |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Open Issues: the dev tools are pinned (pull request 21, RC-010); the indirect dependencies and setuptools stay an open decision | [bb1272a] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Added the baseline milestone MIL-004, its scope coverage, dependency, risk and Gantt entries; updated the open issues about the README template, the traceability matrix and the diagram check; set the domain to education; reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose

This plan schedules the three milestones that deliver the Turtle Race
repository of [BC-001] within one week. Each milestone is one gateway
document, one branch and one pull request, so that every step is kept track of
and reviewed before the next one starts.

All three milestones were delivered on 2026-10-08, the day the plan started and
ahead of its dates (see Delivery). This version records what happened and what is
still open.

A fourth gateway, [MIL-004], was added on 2026-11-15 to bring the finished project to the baseline of the framework; it runs from 2026-11-15 to 2026-11-22.

## Planning Assumptions

- Week 1 starts 2026-10-08; the plan ends by 2026-10-15, which leaves two days
  of buffer after the last gateway. All dates were proposals; the work was
  finished well inside them (see Delivery).
- Phase length: one to two days, sized for the spare time of S01, who owns
  every phase ([SA-001]).
- Gateway order follows the course: first the repository foundation, then the
  first lecture (screen, bet, starting line), then the second lecture (the race).
- One branch per milestone, named after it (`mil-001-project-foundation`,
  `mil-002-screen-bet-starting-line`, `mil-003-the-race`), and one pull request
  that closes the issues of that milestone with one `Closes #N` line each.
- Nothing is committed, pushed or merged until S01 asks; S01 reviews the working
  tree first.
- The baseline gateway [MIL-004] starts 2026-11-15 and ends by 2026-11-22, one week (source: [BC-001], Assumptions). The end date of the plan moves from 2026-10-15 to 2026-11-22 because of it; the reason is the agreed minimum quality baseline of the framework.
- For [MIL-004] S01 has authorised the assistant to commit, push, open the pull request and merge it, and the review is done by an AI stand-in for S01 (source: [BC-001], Constraints; [SA-001], Conflicting Interests and Mitigations).

## Gateway Schedule

| Gateway | Document | Window | Decision date | Owner | Stories | Main deliverable | Milestone |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Project foundation | [MIL-001] | 2026-10-08 to 2026-10-09 | 2026-10-09 | S01 | None (see Open Issues) | `pyproject.toml`, `.gitignore`, `constants.py`, README, `Doxyfile`, continuous integration (CI) workflow | [milestone-79] |
| Screen, bet and starting line | [MIL-002] | 2026-10-10 to 2026-10-11 | 2026-10-11 | S01 | None (see Open Issues) | Window, bet prompt and six turtles on the starting line, with tests | [milestone-80] |
| The race | [MIL-003] | 2026-10-12 to 2026-10-13 | 2026-10-13 | S01 | None (see Open Issues) | Random race, winner, win/lose message, finished README | [milestone-81] |
| Framework baseline | [MIL-004] | 2026-11-15 to 2026-11-22 | 2026-11-22 | S01 | None (see Open Issues) | The framework release, the wiki in three languages, the README in the framework template, the licence metadata, the traceability matrix and the review records | [milestone-526] |

The chart shows the plan as agreed on 2026-10-08; the actual delivery is under
Delivery below.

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
[MIL-004 Framework baseline] starts 2026-11-15 and ends 2026-11-22
[MIL-004 Go/No-Go] happens 2026-11-22
@endgantt
```

### Delivery

| Gateway | Planned decision date | Pull request | Merged | Merge commit | Issues closed | Milestone |
| --- | --- | --- | --- | --- | --- | --- |
| [MIL-001] | 2026-10-09 | [pull-16] | 2026-10-08 | [4815cff] | #1 to #6 | [milestone-79], closed |
| [MIL-002] | 2026-10-11 | [pull-17] | 2026-10-08 | [4bcb549] | #7 to #10 | [milestone-80], closed |
| [MIL-003] | 2026-10-13 | [pull-18] | 2026-10-08 | [f753430] | #11 to #15 | [milestone-81], closed |

- Every gateway went `Go` at its first review: the milestones in RC-004, RC-006
  and RC-008, the code in RC-005, RC-007 and RC-009. No `No-Go` occurred, so no
  date moved and the two buffer days (2026-10-14 and 2026-10-15) were not used.
- The continuous integration workflow `ci.yml` succeeded on all six runs on the
  git host: the pull requests #16, #17 and #18 and the three merges to `main`.
- Not reported yet: S01's own run of the finished game against the lecture video
  ([MIL-003] Go/No-Go row 7; an action item of RC-008 and RC-009).

## Scope Coverage

| Business Case scope item | Gateway | Delivered |
| --- | --- | --- |
| Screen set-up, bet input, six turtles at the starting line | [MIL-002] | [pull-17] |
| Race loop, winner, win/lose message | [MIL-003] | [pull-18] |
| Constants in `constants.py`; `src/`, `tests/`, `docs/` layout | [MIL-001] | [pull-16] |
| `pyproject.toml`, Python `.gitignore`, `Doxyfile`, README, continuous integration workflow | [MIL-001], README finished in [MIL-003] | [pull-16]; README finished in [pull-18] |
| Repository description and topics | Done on 2026-10-08 on the git host; checked again in [MIL-003] | Description and 10 topics set on 2026-10-08; checked for issue #15 |
| The baseline milestone: framework release, wiki, README template, licence metadata, traceability matrix, review records | The pull request of [MIL-004] |

## Dependencies

```
MIL-001 → MIL-002 → MIL-003 → MIL-004
```

A No-Go on a gateway returns it to S01 for rework and moves every later date by
the same number of days; the two buffer days absorb up to two days of slip
before the end date of 2026-10-15 moves. No `No-Go` occurred (see Delivery).

[MIL-004] documents and baselines the finished game and changes no code. A No-Go on it leaves the game and the earlier gateways as they are, and S01 decides a new date.

## Plan Risks

| Risk | Impact | Mitigation | Outcome |
| --- | --- | --- | --- |
| The planning documents take longer to review than the game takes to write | The first gateway slips | Review [BC-001], [SA-001] and this plan together in one sitting; keep the milestones small | Did not happen: the baseline was reviewed on 2026-10-08 (RC-001 to RC-004) and the first gateway was delivered before its decision date |
| Author and reviewer are the same person (S01) | A review can miss a defect | Use the QC checklists and the pull request as the second look; recorded in [BC-001] | Still true: no independent reviewer was added. Every review record (RC-001 to RC-010) states it |
| The git host has no Actions runner | The CI workflow is never executed | Run the same commands locally before each pull request; decide later whether a runner is needed | Did not happen: the host has runners and `ci.yml` succeeded on all six runs |
| Lecture details are only available as the summaries in the request | The game differs from the video | S01 compares the finished game with the video at the [MIL-003] Go/No-Go | Open: the comparison has not been reported (see Open Issues) |
| A continuous integration (CI) check fails on the pull request of [MIL-004] | The merge is delayed past 2026-11-22 | The failure is fixed on the same branch and the checks run again; after three failed rounds on one cause the work stops and S01 decides (trace: success criterion 8 of [BC-001]) | Open until the merge |

## Open Issues

Closed since the first version:

- **Framework baseline:** [MIL-004] adds the framework release, the wiki in English, Danish and Malay, the licence metadata and the traceability matrix. The domain of every document is now `education`. The Business Case, Stakeholder Analysis, Project Plan, dictionary and the three milestones were reviewed again against the current checklists (RC-011 to RC-019, autonomous, not independent); the source code is not reviewed again, and RC-005, RC-007, RC-009 and RC-010 stay its reviews.
- **Sync:** done on 2026-10-08. `sync-project.sh --apply` created the milestones
  79 to 81 and the issues #1 to #15; all issues were closed by the pull requests
  and all three milestones are closed.
- **"Python greater than 3.13":** read as Python 3.13 or newer
  (`requires-python = ">=3.13"`); merged in [pull-16], and the CI runs Python 3.13.
- **README template:** since [MIL-004] the README follows `framework/templates/README-template.md`, as `framework/scripts/check-readme.sh` expects, and the opt-in check is enabled. The sections of the Product Owner's earlier template are kept as sections or subsections of it, with their text unchanged; [MIL-001] criterion 7 describes the earlier layout as it was when that milestone was accepted.
- **Dates:** moot. The start date, phase lengths and the end date 2026-10-15 were
  proposals, and all three gateways were delivered on 2026-10-08.
- **Product Owner (PO) language:** `en` was accepted in the reviews of every
  PO-language document (RC-001 to RC-004, RC-006, RC-008). Changing it needs a new
  review of each document.
- **Stakeholder levels:** the Power and Interest levels of S02 and S03 were
  proposals in [SA-001] and were accepted with it in RC-002.
- **Course starter:** `turtle-race-start.zip` is ignored by `.gitignore` (merged
  in [pull-20]). The file stays in the project root and is not part of the
  repository.
- **Dev tools pinned:** the `dev` extra names `pytest==9.1.1`, `ruff==0.16.10` and
  `mypy==2.4.0` (merged in [pull-21]). The delta review RC-010 closes criterion 13
  of the code reviews RC-005, RC-007 and RC-009.

Still open:

- **S01's run of the game (MIL-003 row 7):** play `python -m turtle_race` once
  against the lecture video and report whether it matches (action item of RC-008
  and RC-009, due 2026-10-13).
- **Indirect dependencies and the build requirement:** only the three dev tools
  are pinned. Their own dependencies (pluggy, packaging, pygments, ...) have no
  constraints file, and the build requirement `setuptools>=77` is a minimum. The
  criterion does not require more; decide whether to pin them (action item of
  RC-010, due 2026-10-15).
- **Governance and traceability matrix:** `GOV` does not exist yet. The Traceability Matrix `TM-001` exists since [MIL-004] and has a row for every document and for the code reviews RC-005, RC-007, RC-009 and RC-010; the Project Plan is reviewed against `QC-PP-001` in a review record of [MIL-004].
- **No user story or use case:** the tasks were written and delivered as build
  steps, so they are plain technical tasks. The player's goal (bet on a colour and
  watch the race) is covered by [BC-001] objective 1. If the goal should be
  modelled, add a Use Case Diagram, a user story and a use case and reference them
  from the task rows.
- **GitHub viewers:** [SA-001] names S03 as GitHub viewers, but the repository is
  on the Tirsvad git host and no GitHub mirror is planned. A workflow
  `sync-github-metadata.yml` also runs on every push to `main` and succeeded on the
  three merges (runs 306, 309 and 315). It is not part of this repository, so where
  it comes from and what it does are not known here. Confirm whether a GitHub
  mirror exists or is wanted.
- **Diagram check:** the Gantt chart above is checked with the PlantUML server named in the artifact registry (`framework/scripts/render-diagrams.sh`).
- **Published wiki:** the wiki is checked on the git host after the merge, because the host copies it only then.

---

[BC-001]: ./business-case.md
[SA-001]: ./stakeholder-analysis.md
[MIL-001]: ./milestones/mil-001-project-foundation.md
[MIL-002]: ./milestones/mil-002-screen-bet-starting-line.md
[MIL-003]: ./milestones/mil-003-the-race.md
[milestone-79]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/79
[milestone-80]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/80
[milestone-81]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/81
[pull-16]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/pulls/16
[pull-17]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/pulls/17
[pull-18]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/pulls/18
[pull-20]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/pulls/20
[pull-21]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/pulls/21
[4815cff]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/4815cff26dec9dee1c5455427ef177c3e3ec2e59
[4bcb549]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/4bcb549727b394ae22a3dd3b99de65cb2b5de705
[f753430]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/f753430a7e470ffbe93734e06d689f67428420da
[d7e8aef]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/d7e8aef7cbbcfd197574c285c10cc5f8ed511510
[bb1272a]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/bb1272ab4654cbbd7c3b04f94367123af701e983
[MIL-004]: ./milestones/mil-004-framework-baseline.md
[milestone-526]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/milestone/526
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
