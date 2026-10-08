## @file protocols.py
#  @brief Narrow views of the turtle screen and the turtle.
#
#  The game talks to the screen and to the turtles only through these
#  protocols. The real `turtle.Screen` and `turtle.Turtle` fit them, and so do
#  the simple fakes of the tests, so the rules can be tested without a window.

"""Narrow views of the turtle screen and turtle that the game uses."""

from collections.abc import Callable
from typing import Protocol


class ScreenLike(Protocol):
    """@brief The part of `turtle.Screen` that the game uses."""

    def setup(self, width: int, height: int) -> None:
        """@brief Set the size of the screen.

        @param width Width in pixels.
        @param height Height in pixels.
        """

    def textinput(self, title: str, prompt: str) -> str | None:
        """@brief Ask the player for a line of text.

        @param title Title of the prompt.
        @param prompt Text of the prompt.
        @return The answer, or None when the prompt is cancelled.
        """

    def exitonclick(self) -> None:
        """@brief Keep the screen open until the player clicks on it."""


class TurtleLike(Protocol):
    """@brief The part of `turtle.Turtle` that the game uses."""

    def color(self, color: str, /) -> None:
        """@brief Set the colour of the pen and the fill.

        @param color Name of the colour.
        """

    def penup(self) -> None:
        """@brief Lift the pen, so that moving the turtle draws no line."""

    def goto(self, x: float, y: float) -> None:
        """@brief Move the turtle to a position.

        @param x The x coordinate.
        @param y The y coordinate.
        """

    def forward(self, distance: float) -> None:
        """@brief Move the turtle forward in the direction it faces.

        @param distance The distance in steps.
        """

    def xcor(self) -> float:
        """@brief Get the x coordinate of the turtle.

        @return The x coordinate.
        """


class RandomLike(Protocol):
    """@brief The part of `random` (the module or a `Random`) that the game uses."""

    def randint(self, a: int, b: int) -> int:
        """@brief Pick a random whole number.

        @param a The smallest possible number.
        @param b The largest possible number.
        @return A number from a to b, both included.
        """


## @brief Anything that makes a turtle when called with `shape=...`, such as
#  the class `turtle.Turtle`.
TurtleFactory = Callable[..., TurtleLike]
