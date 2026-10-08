## @file constants.py
#  @brief Constants of the turtle race.
#
#  Every value that the two lectures fix lives here, so that no other module
#  contains a magic number. The turtle coordinate system has its centre at
#  (0, 0); the 500 by 400 screen therefore reaches from -250 to 250 on the
#  x axis and from -200 to 200 on the y axis.

"""Constants of the turtle race, as fixed by the two lectures."""

from typing import Final

## @brief Width of the screen in pixels.
SCREEN_WIDTH: Final[int] = 500

## @brief Height of the screen in pixels.
SCREEN_HEIGHT: Final[int] = 400

## @brief Shape of every racing turtle.
TURTLE_SHAPE: Final[str] = "turtle"

## @brief Colours of the turtles, in the order from the bottom of the starting line.
TURTLE_COLORS: Final[tuple[str, ...]] = (
    "red",
    "orange",
    "yellow",
    "green",
    "blue",
    "purple",
)

## @brief The x coordinate of the starting line.
START_X: Final[int] = -230

## @brief The x coordinate of the finish line; a turtle ends the race by passing it.
FINISH_X: Final[int] = 230

## @brief The y coordinate of the first (lowest) turtle on the starting line.
FIRST_Y: Final[int] = -70

## @brief Vertical distance between two neighbouring turtles on the starting line.
Y_SPACING: Final[int] = 30

## @brief Shortest distance a turtle moves in one round, in steps.
MIN_DISTANCE: Final[int] = 0

## @brief Longest distance a turtle moves in one round, in steps.
MAX_DISTANCE: Final[int] = 10

## @brief Title of the prompt that asks for the bet.
BET_TITLE: Final[str] = "Make your bet"

## @brief Text of the prompt that asks for the bet.
BET_PROMPT: Final[str] = "Which turtle will win the race? Enter a color: "
