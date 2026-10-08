# Turtle Race

A turtle race game in Python: bet on the colour of one of six turtles and watch
them race across the screen. It is the day-19 assignment of Udemy's *100 Days of
Code: The Complete Python Pro Bootcamp*, built with the standard library only
(`turtle`, `random`) and kept readable so that other course participants can run
it and compare solutions.

> **Status:** under construction. The game sets up the screen, asks for your bet
> and lines up the six turtles (milestone 2); the race itself arrives with
> milestone 3 (see `docs/milestones/`).

## Requirements

- Python 3.13 or newer, including `tkinter` (the `turtle` module needs it).
- Git, to clone the repository.
- No runtime dependencies. The development tools (pytest, ruff, mypy) are
  installed with the `dev` extra, see [Set up](#set-up).
- Optional: [Doxygen](https://www.doxygen.nl/) to build the source documentation.

## Set up

Create a local virtual environment named `.venv` in the project folder, upgrade
`pip` inside it, and install the project in editable mode with the development
tools. Do this once after cloning; activate the environment again in every new
terminal. Leave it with `deactivate`.

### Windows powershell

Install Python 3.13 from [python.org](https://www.python.org/downloads/) (keep
"tcl/tk and IDLE" ticked) or with `winget install Python.Python.3.13`.

```powershell
git clone https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race.git
cd 019-turtle-race
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

If PowerShell refuses to run the activation script, allow it for this window
only with `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`.

### Linux debian

Debian 13 (trixie) or newer ships Python 3.13. Debian 12 ships Python 3.11, which
is too old: install Python 3.13 separately (for example with `pyenv` or `uv`).

```bash
sudo apt update
sudo apt install git python3 python3-venv python3-tk
git clone https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race.git
cd 019-turtle-race
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### MacOS

Install Python 3.13 with its Tk support, for example with
[Homebrew](https://brew.sh/):

```bash
brew install git python@3.13 python-tk@3.13
git clone https://git.tirsystem.com/Tirsvad-Udemy-100-days-of-code/019-turtle-race.git
cd 019-turtle-race
python3.13 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

## Run

With the virtual environment active:

```bash
python -m turtle_race
```

The game opens a 500 by 400 screen and asks for your bet: type the colour of the
turtle you think wins (red, orange, yellow, green, blue or purple). The six
turtles then line up on the starting line. Click the screen to close it.

Not built yet (milestone 3): the race itself, and the message that tells you which
colour won and whether your bet was right.

## Run the tests

The tests need no display and no network. With the virtual environment active:

```bash
pytest
```

The same checks that the continuous integration runs, for code style and types:

```bash
ruff check .
ruff format --check .
mypy
```

## Continuous integration

`.github/workflows/ci.yml` runs on every push to `main` and on every pull
request. It sets up Python 3.13, runs `python -m pip install --upgrade pip` and
`python -m pip install -e ".[dev]"`, then `ruff check`, `ruff format --check`,
`mypy` and `pytest`. The workflow format is understood by both GitHub Actions
and Gitea Actions; the host needs a runner for it to execute.

## Build the source documentation

The source carries Doxygen comments and the `Doxyfile` is in the project root.
Install Doxygen, for example with `winget install DimitriVanHeesch.Doxygen`
(Windows), `sudo apt install doxygen` (Debian) or `brew install doxygen`
(MacOS), then run it from the project root:

```bash
doxygen Doxyfile
```

Open `build/doxygen/index.html` in a browser. A warning, such as an
undocumented public item, makes the build fail.

## Project layout

```text
.
├── .github/workflows/ci.yml   continuous integration
├── docs/                      project documents (business case, plan, milestones, reviews)
├── src/turtle_race/           the game
│   ├── __init__.py
│   ├── __main__.py            entry point of python -m turtle_race
│   ├── bet.py                 asking for the bet and normalising the answer
│   ├── constants.py           every constant of the game
│   ├── game.py                setting up the race and starting the game
│   ├── protocols.py           narrow views of the screen and the turtle
│   └── starting_line.py       starting positions and the turtles on them
├── tests/                     pytest tests (fakes of the screen and turtle included)
├── Doxyfile                   source documentation settings
├── pyproject.toml             project configuration, dependencies, tool settings
└── README.md
```

## License

GNU Affero General Public License v3.0. See [LICENSE](LICENSE).
