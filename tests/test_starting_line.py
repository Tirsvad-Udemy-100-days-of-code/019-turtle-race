"""Tests of the starting line: the positions and the turtles on it."""

import pytest

from fakes import FakeTurtle, as_fake_turtles
from turtle_race import constants
from turtle_race.starting_line import (
    create_turtles,
    starting_positions,
    starting_y_positions,
)

HALF_HEIGHT = constants.SCREEN_HEIGHT / 2


def test_starting_y_positions_match_the_lecture() -> None:
    assert starting_y_positions(6) == [-70, -40, -10, 20, 50, 80]


def test_starting_y_positions_are_distinct_evenly_spaced_and_on_the_screen() -> None:
    y_positions = starting_y_positions(len(constants.TURTLE_COLORS))
    gaps = {
        upper - lower
        for lower, upper in zip(y_positions, y_positions[1:], strict=False)
    }

    assert len(set(y_positions)) == len(y_positions)
    assert gaps == {constants.Y_SPACING}
    assert all(abs(y) < HALF_HEIGHT for y in y_positions)


@pytest.mark.parametrize("count", [0, 1, 3, 6])
def test_starting_y_positions_has_one_value_for_each_turtle(count: int) -> None:
    assert len(starting_y_positions(count)) == count


def test_starting_y_positions_rejects_a_negative_count() -> None:
    with pytest.raises(ValueError, match="negative"):
        starting_y_positions(-1)


def test_starting_positions_put_every_turtle_on_the_starting_line() -> None:
    positions = starting_positions(6)

    assert {x for x, _ in positions} == {constants.START_X}
    assert [y for _, y in positions] == starting_y_positions(6)


def test_starting_positions_rejects_a_negative_count() -> None:
    with pytest.raises(ValueError, match="negative"):
        starting_positions(-1)


def test_create_turtles_makes_one_turtle_of_each_colour_in_order() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))

    assert [turtle.pen_color for turtle in all_turtles] == list(constants.TURTLE_COLORS)


def test_create_turtles_makes_turtle_shaped_turtles_with_the_pen_up() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))

    assert all(turtle.shape == constants.TURTLE_SHAPE for turtle in all_turtles)
    assert not any(turtle.is_pen_down for turtle in all_turtles)


def test_create_turtles_puts_them_on_the_starting_line_one_above_the_other() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle))
    positions = [turtle.position for turtle in all_turtles]

    assert positions == [(constants.START_X, y) for y in starting_y_positions(6)]


def test_create_turtles_follows_the_given_colours() -> None:
    all_turtles = as_fake_turtles(create_turtles(FakeTurtle, colors=("pink", "black")))

    assert [turtle.pen_color for turtle in all_turtles] == ["pink", "black"]
    assert len({turtle.position for turtle in all_turtles}) == 2
