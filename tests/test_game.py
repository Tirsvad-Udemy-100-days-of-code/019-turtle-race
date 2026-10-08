"""Tests of the game: set-up, the race and the start, with fakes and no window."""

import random

from fakes import FakeScreen, FakeTurtle, ScriptedRandom, as_fake_turtles
from turtle_race import constants
from turtle_race.game import main, play, set_up_race
from turtle_race.result import describe_no_bet

# A distance that takes a turtle from the starting line past the finish line.
FINISHING_DISTANCE = constants.FINISH_X - constants.START_X + 1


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


def test_play_runs_until_one_turtle_passes_the_finish_line_and_announces_it() -> None:
    messages: list[str] = []
    created: list[FakeTurtle] = []

    def make_turtle(shape: str) -> FakeTurtle:
        created.append(FakeTurtle(shape))
        return created[-1]

    winning_color = play(
        FakeScreen("red"), make_turtle, random.Random(42), messages.append
    )

    past_the_line = [t for t in created if t.xcor() > constants.FINISH_X]
    assert len(past_the_line) == 1
    assert winning_color == constants.TURTLE_COLORS[created.index(past_the_line[0])]
    assert len(messages) == 1
    assert str(winning_color) in messages[0]


def test_play_announces_a_win_when_the_bet_is_the_winner() -> None:
    messages: list[str] = []

    winning_color = play(
        FakeScreen("red"),
        FakeTurtle,
        ScriptedRandom([FINISHING_DISTANCE]),
        messages.append,
    )

    assert winning_color == "red"
    assert messages == ["You've won! The red turtle is the winner!"]


def test_play_announces_a_loss_when_the_bet_is_not_the_winner() -> None:
    messages: list[str] = []

    winning_color = play(
        FakeScreen("blue"),
        FakeTurtle,
        ScriptedRandom([FINISHING_DISTANCE]),
        messages.append,
    )

    assert winning_color == "red"
    assert messages == ["You've lost! The red turtle is the winner!"]


def test_play_starts_no_race_without_a_bet() -> None:
    messages: list[str] = []
    rng = ScriptedRandom([])

    winning_color = play(FakeScreen(answer=None), FakeTurtle, rng, messages.append)

    assert winning_color is None
    assert rng.calls == []
    assert messages == [describe_no_bet(constants.TURTLE_COLORS)]


def test_play_starts_no_race_for_an_unknown_colour() -> None:
    rng = ScriptedRandom([])

    assert play(FakeScreen(answer="pink"), FakeTurtle, rng, lambda _: None) is None
    assert rng.calls == []


def test_play_needs_several_rounds_when_nobody_finishes_in_the_first() -> None:
    rng = ScriptedRandom([1] * 6 + [FINISHING_DISTANCE])

    winning_color = play(FakeScreen("green"), FakeTurtle, rng, lambda _: None)

    assert winning_color == "red"
    assert len(rng.calls) == 7


def test_main_plays_and_waits_for_a_click() -> None:
    screen = FakeScreen("red")
    messages: list[str] = []

    main(screen, FakeTurtle, ScriptedRandom([FINISHING_DISTANCE]), messages.append)

    assert screen.calls == ["setup", "textinput", "exitonclick"]
    assert messages == ["You've won! The red turtle is the winner!"]


def test_main_still_waits_for_a_click_when_there_is_no_bet() -> None:
    screen = FakeScreen(answer=None)

    main(screen, FakeTurtle, ScriptedRandom([]), lambda _: None)

    assert screen.calls == ["setup", "textinput", "exitonclick"]
