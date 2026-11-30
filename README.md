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

## Docker

Docker Desktop is required. Pygame opens a graphical window, so Docker Desktop must be able to forward graphics to the Windows desktop.

### Windows

1. Install Docker Desktop and enable the WSL 2 backend.
2. Open Docker Desktop and wait until it reports that the engine is running.
3. Install an X server such as VcXsrv, start it, and enable "Disable access control".
4. Set the display environment variable in PowerShell:

    ```powershell
    $env:DISPLAY = "host.docker.internal:0.0"
    $env:SDL_VIDEODRIVER = "x11"
    ```

5. Build and run:

    ```powershell
    docker compose up --build
    ```

    Stop the container:

    ```powershell
    docker compose down
    ```

The container image can be built independently with:

```powershell
docker build -t car-racing-game:local .
```
