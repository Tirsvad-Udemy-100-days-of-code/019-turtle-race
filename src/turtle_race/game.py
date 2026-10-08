## @file game.py
#  @brief The turtle race game: set-up and start.

"""The turtle race game: set-up and start."""

from turtle_race.bet import ask_bet
from turtle_race.constants import SCREEN_HEIGHT, SCREEN_WIDTH
from turtle_race.protocols import ScreenLike, TurtleFactory, TurtleLike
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


def main(
    screen: ScreenLike | None = None, turtle_factory: TurtleFactory | None = None
) -> None:
    """@brief Start the game.

    Without arguments the game uses the real `turtle.Screen` and `turtle.Turtle`
    and imports them only here, so that importing the package opens no window and
    needs no `tkinter`. A test passes a fake screen and a fake turtle class.

    @param screen The screen of the game; the real one when None.
    @param turtle_factory Makes the turtles; `turtle.Turtle` when None.
    """
    if screen is None:
        from turtle import Screen

        screen = Screen()
    if turtle_factory is None:
        from turtle import Turtle

        turtle_factory = Turtle
    set_up_race(screen, turtle_factory)
    screen.exitonclick()
