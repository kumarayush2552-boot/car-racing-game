import os
import random

import pygame

# Constants
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 700
CAR_WIDTH = 80
CAR_HEIGHT = 160
ROAD_X = 200
ROAD_WIDTH = 600
FPS = 60
WHITE = (255, 255, 255)
RED = (220, 50, 50)
BLACK = (0, 0, 0)


class Car:
    def __init__(self):
        self.x = SCREEN_WIDTH // 2 - CAR_WIDTH // 2
        self.y = SCREEN_HEIGHT - CAR_HEIGHT - 20
        self.speed_x = 0
        self.speed_y = 0
        image_path = os.path.join(BASE_DIR, "car.png")
        image = pygame.image.load(image_path).convert_alpha()
        self.image = pygame.transform.scale(image, (CAR_WIDTH, CAR_HEIGHT))

    def move_left(self):
        self.speed_x = -7

    def move_right(self):
        self.speed_x = 7

    def move_forward(self):
        self.speed_y = -5

    def move_backward(self):
        self.speed_y = 5

    def stop_x(self):
        self.speed_x = 0

    def stop_y(self):
        self.speed_y = 0

    def update_position(self):
        self.x += self.speed_x
        self.y += self.speed_y
        self.x = max(ROAD_X + 10, min(ROAD_X + ROAD_WIDTH - CAR_WIDTH - 10, self.x))
        self.y = max(250, min(SCREEN_HEIGHT - CAR_HEIGHT - 10, self.y))

    def get_rect(self):
        return pygame.Rect(self.x + 8, self.y + 8, CAR_WIDTH - 16, CAR_HEIGHT - 16)

    def draw(self, surface):
        surface.blit(self.image, (self.x, self.y))


class Road:
    def __init__(self):
        self.y = 0
        self.speed = 5
        image_path = os.path.join(BASE_DIR, "road.jpg")
        image = pygame.image.load(image_path).convert()
        self.image = pygame.transform.scale(image, (ROAD_WIDTH, SCREEN_HEIGHT))

    def move(self):
        self.y = (self.y + self.speed) % SCREEN_HEIGHT

    def draw(self, surface):
        surface.blit(self.image, (ROAD_X, self.y))
        surface.blit(self.image, (ROAD_X, self.y - SCREEN_HEIGHT))


class HurdleManager:
    def __init__(self):
        self.hurdles = []
        self.speed = 6
        self.spawn_delay = 850
        self.last_spawn = 0

    def update(self, now):
        if now - self.last_spawn >= self.spawn_delay:
            size = random.randint(35, 65)
            x = random.randint(ROAD_X + 20, ROAD_X + ROAD_WIDTH - size - 20)
            self.hurdles.append(pygame.Rect(x, -size, size, size))
            self.last_spawn = now

        for hurdle in self.hurdles:
            hurdle.y += self.speed
        self.hurdles = [hurdle for hurdle in self.hurdles if hurdle.y < SCREEN_HEIGHT]

    def draw(self, surface):
        for hurdle in self.hurdles:
            pygame.draw.rect(surface, RED, hurdle, border_radius=8)
            pygame.draw.rect(surface, WHITE, hurdle, 3, border_radius=8)


class Game:
    def __init__(self, surface):
        self.screen = surface
        self.reset()

    def reset(self):
        self.car = Car()
        self.road = Road()
        self.hurdle_manager = HurdleManager()
        self.score = 0
        self.game_over = False
        self.running = True
        self.font = pygame.font.Font(None, 36)
        self.big_font = pygame.font.Font(None, 72)
        self.play_background_music()

    def play_background_music(self):
        try:
            pygame.mixer.init()
            music_path = os.path.join(BASE_DIR, "background_music.wav")
            pygame.mixer.music.load(music_path)
            pygame.mixer.music.play(-1)
        except pygame.error:
            pass

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_r and self.game_over:
                    self.reset()

        keys = pygame.key.get_pressed()
        if not self.game_over:
            if keys[pygame.K_LEFT] or keys[pygame.K_a]:
                self.car.move_left()
            elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
                self.car.move_right()
            else:
                self.car.stop_x()

            if keys[pygame.K_UP] or keys[pygame.K_w]:
                self.car.move_forward()
            elif keys[pygame.K_DOWN] or keys[pygame.K_s]:
                self.car.move_backward()
            else:
                self.car.stop_y()

    def update(self):
        if self.game_over:
            return

        now = pygame.time.get_ticks()
        self.road.move()
        self.car.update_position()
        self.hurdle_manager.update(now)

        # Gradually increase difficulty as the score rises.
        elapsed_score = self.score // 600
        self.road.speed = min(12, 5 + elapsed_score)
        self.hurdle_manager.speed = min(14, 6 + elapsed_score)
        self.hurdle_manager.spawn_delay = max(400, 850 - elapsed_score * 55)

        if any(self.car.get_rect().colliderect(hurdle) for hurdle in self.hurdle_manager.hurdles):
            self.game_over = True
            pygame.mixer.music.stop()

        self.score += 1

    def draw(self):
        self.screen.fill(BLACK)
        self.road.draw(self.screen)
        self.hurdle_manager.draw(self.screen)
        self.car.draw(self.screen)

        score_text = self.font.render("Score: {}".format(self.score), True, WHITE)
        self.screen.blit(score_text, (20, 20))

        if self.game_over:
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 150))
            self.screen.blit(overlay, (0, 0))

            title = self.big_font.render("GAME OVER", True, RED)
            final_score = self.font.render("Score: {}".format(self.score), True, WHITE)
            restart = self.font.render("Press R to restart", True, WHITE)
            title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 300))
            score_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, 360))
            restart_rect = restart.get_rect(center=(SCREEN_WIDTH // 2, 410))
            self.screen.blit(title, title_rect)
            self.screen.blit(final_score, score_rect)
            self.screen.blit(restart, restart_rect)

        pygame.display.update()

    def run(self):
        clock = pygame.time.Clock()
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            clock.tick(FPS)


def main():
    pygame.init()
    pygame.display.set_caption("Car Racing Game")
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    Game(screen).run()
    pygame.quit()


if __name__ == "__main__":
    main()
