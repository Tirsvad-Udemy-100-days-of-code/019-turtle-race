"""Tests of the game set-up and start, with a fake screen and a fake turtle class."""

from fakes import FakeScreen, FakeTurtle, as_fake_turtles
from turtle_race import constants
from turtle_race.game import main, set_up_race


def test_set_up_race_sets_the_screen_size_from_the_constants() -> None:
    screen = FakeScreen()

    set_up_race(screen, FakeTurtle)

    assert screen.size == (constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT)


def test_set_up_race_asks_for_the_bet_after_the_screen_is_set_up() -> None:
    screen = FakeScreen()

    set_up_race(screen, FakeTurtle)

    assert screen.calls == ["setup", "textinput"]


def test_set_up_race_returns_the_bet_and_six_turtles() -> None:
    user_bet, all_turtles = set_up_race(FakeScreen(answer="Blue"), FakeTurtle)

    assert user_bet == "blue"
    assert len(as_fake_turtles(all_turtles)) == 6


def test_set_up_race_still_lines_up_the_turtles_without_a_bet() -> None:
    user_bet, all_turtles = set_up_race(FakeScreen(answer=None), FakeTurtle)

    assert user_bet is None
    assert len(all_turtles) == len(constants.TURTLE_COLORS)


def test_main_sets_up_the_race_and_waits_for_a_click() -> None:
    screen = FakeScreen()

    main(screen, FakeTurtle)

    assert screen.calls == ["setup", "textinput", "exitonclick"]
