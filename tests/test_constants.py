"""Tests of the constants that the two lectures fix."""

from turtle_race import constants

HALF_WIDTH = constants.SCREEN_WIDTH / 2
HALF_HEIGHT = constants.SCREEN_HEIGHT / 2


def starting_y_values() -> list[int]:
    """Return the y value of every turtle on the starting line."""
    return [
        constants.FIRST_Y + index * constants.Y_SPACING
        for index in range(len(constants.TURTLE_COLORS))
    ]


def test_screen_size_matches_lecture() -> None:
    assert (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT) == (500, 400)


def test_turtle_shape_is_turtle() -> None:
    assert constants.TURTLE_SHAPE == "turtle"


def test_colors_are_six_distinct_names() -> None:
    colors = constants.TURTLE_COLORS

    assert len(colors) == 6
    assert len(set(colors)) == len(colors)


def test_start_is_left_of_finish() -> None:
    assert constants.START_X < constants.FINISH_X


def test_lines_are_inside_the_screen() -> None:
    assert abs(constants.START_X) < HALF_WIDTH
    assert abs(constants.FINISH_X) < HALF_WIDTH


def test_starting_positions_are_inside_the_screen() -> None:
    assert all(abs(y) < HALF_HEIGHT for y in starting_y_values())


def test_starting_positions_are_distinct_and_evenly_spaced() -> None:
    y_values = starting_y_values()
    gaps = {upper - lower for lower, upper in zip(y_values, y_values[1:], strict=False)}

    assert len(set(y_values)) == len(y_values)
    assert gaps == {constants.Y_SPACING}


def test_distance_range_is_ordered_and_not_negative() -> None:
    assert 0 <= constants.MIN_DISTANCE <= constants.MAX_DISTANCE


def test_longest_distance_fits_between_the_lines() -> None:
    assert constants.MAX_DISTANCE < constants.FINISH_X - constants.START_X
