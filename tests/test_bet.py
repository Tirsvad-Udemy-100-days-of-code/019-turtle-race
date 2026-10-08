"""Tests of the bet: normalising the answer and asking the player."""

import pytest

from fakes import FakeScreen
from turtle_race import constants
from turtle_race.bet import ask_bet, normalize_bet


@pytest.mark.parametrize("color", constants.TURTLE_COLORS)
def test_normalize_bet_keeps_a_colour_of_the_list(color: str) -> None:
    assert normalize_bet(color) == color


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("  Blue ", "blue"),
        ("PURPLE", "purple"),
        ("\tRed\n", "red"),
        ("Orange", "orange"),
    ],
)
def test_normalize_bet_ignores_blanks_and_letter_case(text: str, expected: str) -> None:
    assert normalize_bet(text) == expected


@pytest.mark.parametrize("text", [None, "", "   ", "pink", "re d", "blue green"])
def test_normalize_bet_gives_no_bet_for_cancelled_empty_or_unknown(
    text: str | None,
) -> None:
    assert normalize_bet(text) is None


def test_normalize_bet_uses_the_given_colours() -> None:
    assert normalize_bet(" Pink ", colors=("pink", "black")) == "pink"
    assert normalize_bet("red", colors=("pink", "black")) is None


def test_ask_bet_shows_the_lecture_prompt_and_returns_the_colour() -> None:
    screen = FakeScreen(answer=" Green ")

    assert ask_bet(screen) == "green"
    assert screen.prompt == (constants.BET_TITLE, constants.BET_PROMPT)


def test_ask_bet_gives_no_bet_when_the_prompt_is_cancelled() -> None:
    assert ask_bet(FakeScreen(answer=None)) is None


def test_ask_bet_gives_no_bet_for_an_unknown_colour() -> None:
    assert ask_bet(FakeScreen(answer="pink")) is None
