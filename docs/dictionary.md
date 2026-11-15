# Domain Dictionary: Turtle Race

## Metadata
| Key | Value |
| --- | --- |
| ID | DICT-001 |
| CrossReference | [BC-001], [SA-001] |
| Language | en |
| Domain | education |

## Version History
| Date | Status | Author | Reviewer | Change | Commit |
| --- | --- | --- | --- | --- | --- |
| 2026-10-08 | Deprecated | Jens Tirsvad Nielsen | S01 | Initial version | [3509634] |
| 2026-11-15 | Accepted | Jens Tirsvad Nielsen | AI as stand-in for S01 | Set the domain to education and the rows in ascending order of the PO term (QC-DICT-001 criteria 7 and 8); the terms and definitions are unchanged; reviewed in autonomous mode, not independent | [acd540c] |

---

## Purpose and Scope

Maps each Product Owner (PO) term to its professional IT term. PO language:
`en` (domain `education`), from the registry's `Languages` section. The PO terms are
the words of the two lectures as the planning documents use them; the IT terms
are the names in the code. The dictionary covers the vocabulary of the game; it
exists so that the planning documents use one word for one thing and so that S02
can find the lecture's names in the code.

## Dictionary

| PO term | Language | IT term | Definition | Used as PO term in | Used as IT term in |
| --- | --- | --- | --- | --- | --- |
| bet | en | `user_bet` | The colour the player enters before the race to name the expected winner. | BC, SA, PP, MIL | PY |
| colour | en | `color` | The colour of a turtle, one of red, orange, yellow, green, blue and purple. | BC, SA, PP, MIL | PY |
| distance | en | argument of `forward` | How far a turtle moves in one round, from 0 to 10 steps. | BC, SA, PP, MIL | PY |
| finish line | en | `FINISH_X` | The x coordinate that a turtle must pass to end the race. | BC, SA, PP, MIL | PY |
| player | en | user | The person who bets and watches the race. | BC, SA, PP, MIL | PY |
| race | en | `is_race_on` | The competition from the first move until a turtle passes the finish line. | BC, SA, PP, MIL | PY |
| round | en | loop iteration | One pass in which every turtle moves once. | BC, SA, PP, MIL | PY |
| screen | en | `Screen` | The drawing area that the game sets up and on which the race is shown. | BC, SA, PP, MIL | PY |
| starting line | en | `START_X` | The x coordinate at which every turtle begins the race. | BC, SA, PP, MIL | PY |
| turtle | en | `Turtle` | A racer drawn on the screen; there is one turtle for each colour. | BC, SA, PP, MIL | PY |
| window | en | Tk window | The desktop window that holds the screen and is opened when the game starts. | BC, SA, PP, MIL | PY |
| winner | en | `winning_color` | The first turtle that passes the finish line. | BC, SA, PP, MIL | PY |

## Rules

- The Business Case, Stakeholder Analysis, Project Plan and milestones use the
  PO term; the source code and its tests use the IT term. The other design
  artifacts (Domain Model, Operation Contract, Sequence Diagram, Design Class
  Diagram, ERD) do not exist in this project.
- One IT term per PO term and one PO term per IT term; no synonyms.
- The PO term "colour" is British spelling; the IT term `color` follows the
  spelling of the `turtle` module and the lecture.
- A code identifier written in backticks in a planning document is an IT term
  and is allowed there.

---

[BC-001]: ./business-case.md
[SA-001]: ./stakeholder-analysis.md
[3509634]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/3509634d5a507fdb494ab5b036df23011d0c73eb
[acd540c]: https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race/commit/acd540c3835d7814ecebb92fe0b36f4598c630ad
