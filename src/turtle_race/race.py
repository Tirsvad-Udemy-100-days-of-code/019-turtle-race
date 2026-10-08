## @file race.py
#  @brief The rules of the race: how far a turtle moves and who wins.

"""The rules of the race: how far a turtle moves and who wins."""

import random
from collections.abc import Sequence

from turtle_race.constants import FINISH_X, MAX_DISTANCE, MIN_DISTANCE
from turtle_race.protocols import RandomLike, TurtleLike


def random_distance(rng: RandomLike = random) -> int:
    """@brief Pick how far a turtle moves in one round.

    @param rng The source of randomness; the `random` module unless a test passes
           a seeded generator.
    @return A whole number of steps from MIN_DISTANCE to MAX_DISTANCE, both included.
    """
    return rng.randint(MIN_DISTANCE, MAX_DISTANCE)


def run_round(
    all_turtles: Sequence[TurtleLike],
    colors: Sequence[str],
    rng: RandomLike = random,
) -> str | None:
    """@brief Move every turtle a random distance, until one passes the finish line.

    The turtles move in the order of the list. A turtle has passed the finish line
    when its x coordinate is greater than FINISH_X. The first turtle that does so
    ends the round at once, so no turtle after it moves and only one turtle can win.

    @param all_turtles The racing turtles (the lecture's `all_turtles`).
    @param colors The colour of each turtle, in the same order as the turtles.
    @param rng The source of randomness; the `random` module unless a test passes
           a seeded or scripted generator.
    @return The colour of the turtle that passed the finish line, or None if no
            turtle did in this round.
    @throws ValueError If the turtles and the colours are not the same number.
    """
    for turtle, color in zip(all_turtles, colors, strict=True):
        turtle.forward(random_distance(rng))
        if turtle.xcor() > FINISH_X:
            return color
    return None
