"""Tests of the messages that tell the player how the race went."""

import pytest

from turtle_race import constants
from turtle_race.result import describe_no_bet, describe_result


def test_describe_result_says_won_when_the_bet_is_the_winner() -> None:
    assert describe_result("red", "red") == "You've won! The red turtle is the winner!"


def test_describe_result_says_lost_and_names_the_winner_otherwise() -> None:
    message = describe_result("red", "blue")

    assert message == "You've lost! The blue turtle is the winner!"


@pytest.mark.parametrize("winner", constants.TURTLE_COLORS)
def test_describe_result_names_the_winning_colour(winner: str) -> None:
    assert winner in describe_result("red", winner)


def test_describe_no_bet_names_every_colour_to_bet_on() -> None:
    message = describe_no_bet(constants.TURTLE_COLORS)

    assert all(color in message for color in constants.TURTLE_COLORS)
    assert "no race" in message
