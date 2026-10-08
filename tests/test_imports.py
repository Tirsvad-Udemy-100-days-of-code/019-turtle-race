"""Test that importing the package opens no window."""

import os
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"

MODULES = [
    "turtle_race",
    "turtle_race.constants",
    "turtle_race.protocols",
    "turtle_race.bet",
    "turtle_race.starting_line",
    "turtle_race.race",
    "turtle_race.result",
    "turtle_race.game",
    "turtle_race.__main__",
]


def test_importing_every_module_does_not_import_turtle() -> None:
    code = (
        "import importlib, sys\n"
        f"for name in {MODULES!r}:\n"
        "    importlib.import_module(name)\n"
        "sys.exit(1 if 'turtle' in sys.modules else 0)\n"
    )
    env = {**os.environ, "PYTHONPATH": str(SRC)}

    result = subprocess.run(
        [sys.executable, "-c", code],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )

    assert result.returncode == 0, result.stderr
