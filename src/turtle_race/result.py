## @file result.py
#  @brief The messages that tell the player how the race went.

"""The messages that tell the player how the race went."""

from collections.abc import Sequence


def describe_result(user_bet: str, winning_color: str) -> str:
    """@brief Tell the player whether the bet won.

    @param user_bet The colour the player bet on.
    @param winning_color The colour of the turtle that won the race.
    @return "You've won!" when the colours are equal, otherwise "You've lost!",
            followed by the colour of the winner.
    """
    outcome = "won" if user_bet == winning_color else "lost"
    return f"You've {outcome}! The {winning_color} turtle is the winner!"


def describe_no_bet(colors: Sequence[str]) -> str:
    """@brief Tell the player why there is no race.

    @param colors The colours that may be bet on.
    @return A message that names the colours.
    """
    return f"No valid bet, so there is no race. Bet on one of: {', '.join(colors)}."
