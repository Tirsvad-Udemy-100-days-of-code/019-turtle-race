"""Simple fakes of the turtle screen and the turtle, so that no test opens a window."""

from collections.abc import Sequence

from turtle_race.protocols import TurtleLike


class FakeScreen:
    """A screen that records what the game asks of it and answers the prompt."""

    def __init__(self, answer: str | None = "red") -> None:
        self.answer = answer
        self.calls: list[str] = []
        self.size: tuple[int, int] | None = None
        self.prompt: tuple[str, str] | None = None

    def setup(self, width: int, height: int) -> None:
        self.calls.append("setup")
        self.size = (width, height)

    def textinput(self, title: str, prompt: str) -> str | None:
        self.calls.append("textinput")
        self.prompt = (title, prompt)
        return self.answer

    def exitonclick(self) -> None:
        self.calls.append("exitonclick")


class FakeTurtle:
    """A turtle that records its shape, colour, pen and position."""

    def __init__(self, shape: str = "classic") -> None:
        self.shape = shape
        self.pen_color: str | None = None
        self.is_pen_down = True
        self.position: tuple[float, float] = (0, 0)

    def color(self, color: str, /) -> None:
        self.pen_color = color

    def penup(self) -> None:
        self.is_pen_down = False

    def goto(self, x: float, y: float) -> None:
        self.position = (x, y)


def as_fake_turtles(turtles: Sequence[TurtleLike]) -> list[FakeTurtle]:
    """Return the turtles as FakeTurtle objects; fail if one is something else."""
    fakes = [turtle for turtle in turtles if isinstance(turtle, FakeTurtle)]
    assert len(fakes) == len(turtles)
    return fakes
