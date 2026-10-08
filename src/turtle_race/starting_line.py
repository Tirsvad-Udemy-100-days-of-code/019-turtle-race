## @file starting_line.py
#  @brief The turtles on the starting line.

"""The turtles on the starting line."""

from collections.abc import Sequence

from turtle_race.constants import (
    FIRST_Y,
    START_X,
    TURTLE_COLORS,
    TURTLE_SHAPE,
    Y_SPACING,
)
from turtle_race.protocols import TurtleFactory, TurtleLike


def starting_y_positions(count: int) -> list[int]:
    """@brief Calculate the y values of the starting line.

    The turtles stand above each other, evenly spaced, from the lowest up.

    @param count The number of turtles.
    @return One y value for each turtle, from the lowest to the highest.
    @throws ValueError If count is negative.
    """
    if count < 0:
        raise ValueError(f"count must not be negative, got {count}")
    return [FIRST_Y + index * Y_SPACING for index in range(count)]


def starting_positions(count: int) -> list[tuple[int, int]]:
    """@brief Calculate the (x, y) position of each turtle on the starting line.

    @param count The number of turtles.
    @return One (x, y) position for each turtle, from the lowest to the highest.
    @throws ValueError If count is negative.
    """
    return [(START_X, y) for y in starting_y_positions(count)]


def create_turtles(
    turtle_factory: TurtleFactory, colors: Sequence[str] = TURTLE_COLORS
) -> list[TurtleLike]:
    """@brief Put one turtle of each colour on the starting line.

    @param turtle_factory Makes a turtle when called with `shape=...`; pass the
           class `turtle.Turtle`, or a fake in a test.
    @param colors The colours of the turtles, in the order from the bottom.
    @return The turtles, in the order of the colours (the lecture's `all_turtles`).
    """
    all_turtles: list[TurtleLike] = []
    for color, (x, y) in zip(colors, starting_positions(len(colors)), strict=True):
        new_turtle = turtle_factory(shape=TURTLE_SHAPE)
        new_turtle.color(color)
        new_turtle.penup()
        new_turtle.goto(x=x, y=y)
        all_turtles.append(new_turtle)
    return all_turtles
