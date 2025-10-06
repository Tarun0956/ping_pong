import pygame
import random

class Ball:
    def __init__(self, x, y, width, height, screen_width, screen_height,
                 sound_paddle_hit=None, sound_wall_bounce=None, sound_score=None):
        self.original_x = x
        self.original_y = y
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.velocity_x = random.choice([-5, 5])
        self.velocity_y = random.choice([-3, 3])

        # Sounds
        self.sound_paddle_hit = sound_paddle_hit
        self.sound_wall_bounce = sound_wall_bounce
        self.sound_score = sound_score

    def move(self):
        self.x += self.velocity_x
        self.y += self.velocity_y

        # Bounce off top/bottom walls
        if self.y <= 0 or self.y + self.height >= self.screen_height:
            self.velocity_y *= -1
            if self.sound_wall_bounce:
                self.sound_wall_bounce.play()

    def check_collision(self, paddles):
        """Check collision with paddles and bounce."""
        for paddle in paddles:
            if self.rect().colliderect(paddle.rect()):
                self.velocity_x *= -1
                if self.sound_paddle_hit:
                    self.sound_paddle_hit.play()
                break

    def reset(self):
        """Reset ball to center."""
        self.x = self.original_x
        self.y = self.original_y
        self.velocity_x *= -1
        self.velocity_y = random.choice([-3, 3])

    def rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
