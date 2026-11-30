"""Core gameplay implementation."""

from __future__ import annotations

import random

import pygame

from car_racing.constants import (
    ASSET_DIR,
    BLACK,
    CAR_HEIGHT,
    CAR_WIDTH,
    FPS,
    RED,
    ROAD_WIDTH,
    ROAD_X,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    WHITE,
)


class Car:
    def __init__(self) -> None:
        self.x = SCREEN_WIDTH // 2 - CAR_WIDTH // 2
        self.y = SCREEN_HEIGHT - CAR_HEIGHT - 20
        self.speed_x = 0
        self.speed_y = 0
        image = pygame.image.load(ASSET_DIR / "car.png").convert_alpha()
        self.image = pygame.transform.scale(image, (CAR_WIDTH, CAR_HEIGHT))

    def update_position(self) -> None:
        self.x += self.speed_x
        self.y += self.speed_y
        self.x = max(ROAD_X + 10, min(ROAD_X + ROAD_WIDTH - CAR_WIDTH - 10, self.x))
        self.y = max(250, min(SCREEN_HEIGHT - CAR_HEIGHT - 10, self.y))

    def get_rect(self) -> pygame.Rect:
        return pygame.Rect(self.x + 8, self.y + 8, CAR_WIDTH - 16, CAR_HEIGHT - 16)

    def draw(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, (self.x, self.y))


class Road:
    def __init__(self) -> None:
        self.y = 0
        self.speed = 5
        image = pygame.image.load(ASSET_DIR / "road.jpg").convert()
        self.image = pygame.transform.scale(image, (ROAD_WIDTH, SCREEN_HEIGHT))

    def move(self) -> None:
        self.y = (self.y + self.speed) % SCREEN_HEIGHT

    def draw(self, surface: pygame.Surface) -> None:
        surface.blit(self.image, (ROAD_X, self.y))
        surface.blit(self.image, (ROAD_X, self.y - SCREEN_HEIGHT))


class HurdleManager:
    def __init__(self) -> None:
        self.hurdles: list[pygame.Rect] = []
        self.speed = 6
        self.spawn_delay = 850
        self.last_spawn = 0

    def update(self, now: int) -> None:
        if now - self.last_spawn >= self.spawn_delay:
            size = random.randint(35, 65)
            x = random.randint(ROAD_X + 20, ROAD_X + ROAD_WIDTH - size - 20)
            self.hurdles.append(pygame.Rect(x, -size, size, size))
            self.last_spawn = now

        for hurdle in self.hurdles:
            hurdle.y += self.speed
        self.hurdles = [hurdle for hurdle in self.hurdles if hurdle.y < SCREEN_HEIGHT]

    def draw(self, surface: pygame.Surface) -> None:
        for hurdle in self.hurdles:
            pygame.draw.rect(surface, RED, hurdle, border_radius=8)
            pygame.draw.rect(surface, WHITE, hurdle, 3, border_radius=8)


class Game:
    def __init__(self, surface: pygame.Surface) -> None:
        self.screen = surface
        self.reset()

    def reset(self) -> None:
        self.car = Car()
        self.road = Road()
        self.hurdle_manager = HurdleManager()
        self.score = 0
        self.game_over = False
        self.running = True
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self._play_music()

    def _play_music(self) -> None:
        try:
            pygame.mixer.init()
            pygame.mixer.music.load(ASSET_DIR / "background_music.wav")
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass

    def handle_events(self) -> None:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and self.game_over:
                self.reset()

        if self.game_over:
            self.car.speed_x = 0
            self.car.speed_y = 0
            return

        keys = pygame.key.get_pressed()
        left = keys[pygame.K_LEFT] or keys[pygame.K_a]
        right = keys[pygame.K_RIGHT] or keys[pygame.K_d]
        up = keys[pygame.K_UP] or keys[pygame.K_w]
        down = keys[pygame.K_DOWN] or keys[pygame.K_s]

        self.car.speed_x = -7 if left else 7 if right else 0
        self.car.speed_y = -5 if up else 5 if down else 0

    def update(self) -> None:
        if self.game_over:
            return

        self.road.move()
        self.car.update_position()
        self.hurdle_manager.update(pygame.time.get_ticks())

        difficulty = min(10, self.score // 600)
        self.road.speed = 5 + difficulty
        self.hurdle_manager.speed = 6 + difficulty
        self.hurdle_manager.spawn_delay = max(400, 850 - difficulty * 55)

        if any(self.car.get_rect().colliderect(hurdle) for hurdle in self.hurdle_manager.hurdles):
            self.game_over = True
            pygame.mixer.music.stop()

        self.score += 1

    def draw(self) -> None:
        self.screen.fill(BLACK)
        self.road.draw(self.screen)
        self.hurdle_manager.draw(self.screen)
        self.car.draw(self.screen)
        self.screen.blit(self.font.render(f"Score: {self.score}", True, WHITE), (20, 20))

        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            self.screen.blit(overlay, (0, 0))
            title = self.big_font.render("GAME OVER", True, RED)
            score = self.font.render(f"Score: {self.score}", True, WHITE)
            restart = self.font.render("Press R to restart", True, WHITE)
            self.screen.blit(title, title.get_rect(center=(SCREEN_WIDTH // 2, 300)))
            self.screen.blit(score, score.get_rect(center=(SCREEN_WIDTH // 2, 360)))
            self.screen.blit(restart, restart.get_rect(center=(SCREEN_WIDTH // 2, 410)))

        pygame.display.update()

    def run(self) -> None:
        clock = pygame.time.Clock()
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            clock.tick(FPS)


def main() -> None:
    pygame.init()
    pygame.display.set_caption("Car Racing Game")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Game(screen).run()
    pygame.quit()
