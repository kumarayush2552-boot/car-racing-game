# Car Racing Game

<div align="center">

[![Python](https://skillicons.dev/icons?i=python&theme=dark)](https://www.python.org/)
[![Docker](https://skillicons.dev/icons?i=docker&theme=dark)](https://www.docker.com/)
[![GitHub Actions](https://skillicons.dev/icons?i=githubactions&theme=dark)](https://github.com/features/actions)
[![GitHub](https://skillicons.dev/icons?i=github&theme=dark)](https://github.com/kumarayush2552-boot/car-racing-game)
[![Linux](https://skillicons.dev/icons?i=linux&theme=dark)](https://www.linux.org/)
[![VS Code](https://skillicons.dev/icons?i=vscode&theme=dark)](https://code.visualstudio.com/)

[![Pygame](https://img.shields.io/badge/Pygame-2.6.1-FFD43B?style=for-the-badge&logo=python&logoColor=3776AB)](https://www.pygame.org/)
[![Pytest](https://img.shields.io/badge/Pytest-8.4.2-00D1A0?style=for-the-badge&logo=pytest&logoColor=white)](https://docs.pytest.org/)
[![setuptools](https://img.shields.io/badge/setuptools-PEP_517-4E9BCD?style=for-the-badge&logo=python&logoColor=white)](https://setuptools.pypa.io/)

</div>

A lightweight arcade racing game built with Python and Pygame. It includes keyboard controls, animated road movement, obstacles, collision detection, scoring, and progressively increasing difficulty.

## Tech Stack

- **Language:** Python 3.10+
- **Game framework:** Pygame
- **Package format:** PEP 517 with setuptools
- **Testing:** Pytest
- **Container:** Docker and Docker Compose
- **CI:** GitHub Actions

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

## Local Installation

Requires Python 3.10 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e "."
```

## Run Locally

```powershell
python -m car_racing
```

Alternatively:

```powershell
car-racing
```

## Development

```powershell
python -m pip install -e ".[dev]"
python -m pytest
```

## Docker

Docker Desktop must be running and Pygame needs a Windows display server to show the game window.

### 1. Install Docker Desktop

1. Install Docker Desktop for Windows.
2. Enable the **WSL 2 backend**.
3. Start Docker Desktop.
4. Wait until Docker Desktop reports that the engine is running.
5. Verify Docker in PowerShell:

```powershell
docker --version
docker info
```

### 2. Set Up a Windows Display Server

Pygame runs inside a Linux container, so Windows needs an X server to receive the game window.

1. Install and start **VcXsrv**.
2. Open VcXsrv using these settings:
   - Multiple windows
   - Start no client
   - Disable access control
3. Allow VcXsrv through Windows Firewall if prompted.

Set the display variables in PowerShell:

```powershell
$env:DISPLAY = "host.docker.internal:0.0"
$env:SDL_VIDEODRIVER = "x11"
```

### 3. Build the Container

From the project directory:

```powershell
cd "C:\Users\Nidhi PC\Downloads\pytho project\Python-Projects\Car Racing Game"
docker compose build
```

The build downloads the Python base image, installs Pygame system libraries, copies the application and assets, and creates `car-racing-game:local`.

### 4. Start the Game

```powershell
docker compose up
```

Docker creates and starts the container. The Pygame window should open through VcXsrv.

Stop and remove the container with:

```powershell
docker compose down
```

To rebuild after changing source code:

```powershell
docker compose up --build
```

To build the image without starting the container:

```powershell
docker build -t car-racing-game:local .
```

To run the built image directly:

```powershell
docker run --rm -it -e DISPLAY="host.docker.internal:0.0" -e SDL_VIDEODRIVER="x11" car-racing-game:local
```

## Project Structure

```text
car-racing-game/
├── assets/                 Runtime graphics and audio
├── src/car_racing/         Application package
├── tests/                  Automated tests
├── .github/workflows/      Continuous integration
├── main.py                 Direct-script compatibility entry point
├── Dockerfile              Container build instructions
├── compose.yaml            Docker Compose configuration
├── .dockerignore           Files excluded from the image context
└── pyproject.toml          Package and tool configuration
```
