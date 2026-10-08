## @file game.py
#  @brief The turtle race game: set-up, the race and the start.

"""The turtle race game: set-up, the race and the start."""

import random
from collections.abc import Callable

from turtle_race.bet import ask_bet
from turtle_race.constants import SCREEN_HEIGHT, SCREEN_WIDTH, TURTLE_COLORS
from turtle_race.protocols import RandomLike, ScreenLike, TurtleFactory, TurtleLike
from turtle_race.race import run_round
from turtle_race.result import describe_no_bet, describe_result
from turtle_race.starting_line import create_turtles


def set_up_race(
    screen: ScreenLike, turtle_factory: TurtleFactory
) -> tuple[str | None, list[TurtleLike]]:
    """@brief Set up the screen, ask for the bet and line up the turtles.

    @param screen The screen of the game.
    @param turtle_factory Makes the turtles; the class `turtle.Turtle` in the game.
    @return The bet (the lecture's `user_bet`; None when there is no valid bet)
            and the turtles on the starting line (the lecture's `all_turtles`).
    """
    screen.setup(width=SCREEN_WIDTH, height=SCREEN_HEIGHT)
    user_bet = ask_bet(screen)
    all_turtles = create_turtles(turtle_factory)
    return user_bet, all_turtles


def play(
    screen: ScreenLike,
    turtle_factory: TurtleFactory,
    rng: RandomLike = random,
    show: Callable[[str], None] = print,
) -> str | None:
    """@brief Set up the race, run it and tell the player how it went.

    The race starts only when the player has made a valid bet (`is_race_on`, as in
    the lecture). Without a bet no turtle moves.

    @param screen The screen of the game.
    @param turtle_factory Makes the turtles; the class `turtle.Turtle` in the game.
    @param rng The source of randomness; the `random` module unless a test passes
           a seeded or scripted generator.
    @param show Shows a message to the player; `print` unless a test collects it.
    @return The colour of the winning turtle, or None when there was no race.
    """
    user_bet, all_turtles = set_up_race(screen, turtle_factory)
    is_race_on = user_bet is not None
    winning_color: str | None = None
    while is_race_on:
        winning_color = run_round(all_turtles, TURTLE_COLORS, rng)
        is_race_on = winning_color is None
    if user_bet is None:
        show(describe_no_bet(TURTLE_COLORS))
    elif winning_color is not None:
        show(describe_result(user_bet, winning_color))
    return winning_color


def main(
    screen: ScreenLike | None = None,
    turtle_factory: TurtleFactory | None = None,
    rng: RandomLike = random,
    show: Callable[[str], None] = print,
) -> None:
    """@brief Start the game.

    Without arguments the game uses the real `turtle.Screen` and `turtle.Turtle`
    and imports them only here, so that importing the package opens no window and
    needs no `tkinter`. A test passes a fake screen and a fake turtle class.

    @param screen The screen of the game; the real one when None.
    @param turtle_factory Makes the turtles; `turtle.Turtle` when None.
    @param rng The source of randomness; the `random` module unless a test passes
           a seeded or scripted generator.
    @param show Shows a message to the player; `print` unless a test collects it.
    """
    if screen is None:
        from turtle import Screen

        screen = Screen()
    if turtle_factory is None:
        from turtle import Turtle

        turtle_factory = Turtle
    play(screen, turtle_factory, rng, show)
    screen.exitonclick()
