## @file bet.py
#  @brief The player's bet on the colour of the winning turtle.

"""The player's bet on the colour of the winning turtle."""

from collections.abc import Sequence

from turtle_race.constants import BET_PROMPT, BET_TITLE, TURTLE_COLORS
from turtle_race.protocols import ScreenLike


def normalize_bet(
    text: str | None, colors: Sequence[str] = TURTLE_COLORS
) -> str | None:
    """@brief Turn the player's answer into a colour of the race, or no bet.

    Leading and trailing blanks and the letter case are ignored.

    @param text The answer of the prompt; None when the prompt was cancelled.
    @param colors The colours that may be bet on.
    @return The colour in lower case, or None for a cancelled prompt, an empty
            answer or a colour that is not in the list.
    """
    if text is None:
        return None
    candidate = text.strip().lower()
    return candidate if candidate in colors else None


def ask_bet(screen: ScreenLike) -> str | None:
    """@brief Ask the player which turtle will win.

    @param screen The screen that shows the prompt.
    @return The colour the player bets on, or None when there is no valid bet.
    """
    answer = screen.textinput(title=BET_TITLE, prompt=BET_PROMPT)
    return normalize_bet(answer)
