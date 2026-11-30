# Car Racing Game

A lightweight arcade racing game built with Python and Pygame.

## Features

- Smooth keyboard controls
- Moving road animation
- Random obstacles
- Collision detection
- Progressive difficulty
- Score tracking and restart support

## Controls

| Action | Keys |
|---|---|
| Move left | Left Arrow / A |
| Move right | Right Arrow / D |
| Move up | Up Arrow / W |
| Move down | Down Arrow / S |
| Restart | R |
| Quit | Close window |

## Installation

Requires Python 3.10 or newer.

```powershell
python -m pip install -e "."
```

## Run

```powershell
car-racing
```

Or:

```powershell
python -m car_racing
```

## Development

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Project Structure

```text
car-racing-game/
├── assets/                 Runtime graphics and audio
├── src/car_racing/         Application package
├── tests/                  Automated tests
├── .github/workflows/      Continuous integration
├── main.py                 Direct-script compatibility entry point
└── pyproject.toml          Package and tool configuration
```
