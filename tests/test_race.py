"""Tests of the rules of the race: the distance and the finish line."""

import random

import pytest

from fakes import FakeTurtle, ScriptedRandom, as_fake_turtles
from turtle_race import constants
from turtle_race.race import random_distance, run_round
from turtle_race.starting_line import create_turtles

COLORS = constants.TURTLE_COLORS
# The distance from the starting line to a position exactly on the finish line.
TRACK_LENGTH = constants.FINISH_X - constants.START_X


def test_random_distance_asks_for_the_lecture_range() -> None:
    rng = ScriptedRandom([7])

    assert random_distance(rng) == 7
    assert rng.calls == [(constants.MIN_DISTANCE, constants.MAX_DISTANCE)]


def test_random_distance_stays_in_range_and_varies_with_a_seeded_generator() -> None:
    rng = random.Random(1)
    distances = [random_distance(rng) for _ in range(1000)]

    assert all(constants.MIN_DISTANCE <= d <= constants.MAX_DISTANCE for d in distances)
    assert len(set(distances)) > 1


def test_run_round_moves_every_turtle_once_when_nobody_finishes() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))

    winner = run_round(all_turtles, COLORS, ScriptedRandom([1, 2, 3, 4, 5, 6]))

    assert winner is None
    assert [turtle.moves for turtle in all_turtles] == [[1], [2], [3], [4], [5], [6]]


def test_run_round_returns_the_colour_of_the_first_turtle_past_the_finish_line() -> (
    None
):
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))
    distances = [5, TRACK_LENGTH + 1, 5, 5, 5, 5]

    assert run_round(all_turtles, COLORS, ScriptedRandom(distances)) == COLORS[1]


def test_run_round_moves_no_turtle_after_the_winner() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))
    rng = ScriptedRandom([5, TRACK_LENGTH + 1, 5, 5, 5, 5])

    run_round(all_turtles, COLORS, rng)

    assert len(rng.calls) == 2
    assert [turtle.moves for turtle in all_turtles[2:]] == [[], [], [], []]


def test_run_round_lets_only_the_first_of_two_finishing_turtles_win() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))
    rng = ScriptedRandom([TRACK_LENGTH + 1, TRACK_LENGTH + 5, 0, 0, 0, 0])

    assert run_round(all_turtles, COLORS, rng) == COLORS[0]


def test_a_turtle_exactly_on_the_finish_line_has_not_passed_it() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))

    winner = run_round(
        all_turtles, COLORS, ScriptedRandom([TRACK_LENGTH, 0, 0, 0, 0, 0])
    )

    assert winner is None


def test_run_round_rejects_turtles_and_colours_of_different_number() -> None:
    all_turtles = create_turtles(FakeTurtle)

    with pytest.raises(ValueError, match="shorter|longer"):
        run_round(all_turtles, COLORS[:3], ScriptedRandom([0] * 6))
