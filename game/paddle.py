import pygame

class Paddle:
    def __init__(self, x, y, width, height, speed=7):
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.speed = speed

    def move(self, dy, screen_height):
        """Move the paddle up or down within screen bounds."""
        self.y += dy
        self.y = max(0, min(self.y, screen_height - self.height))

    def rect(self):
        """Return a pygame.Rect for collision and drawing."""
        return pygame.Rect(self.x, self.y, self.width, self.height)

    def auto_track(self, ball, screen_height):
        """Optional: Follow the ball (used for AI paddle)."""
        if ball.y < self.y:
            self.move(-self.speed, screen_height)
        elif ball.y > self.y + self.height:
            self.move(self.speed, screen_height)
