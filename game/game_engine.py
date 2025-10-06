import pygame
import os
from .paddle import Paddle
from .ball import Ball

WHITE = (255, 255, 255)

class GameEngine:
    def __init__(self, width, height, max_score=5):
        self.width = width
        self.height = height
        self.paddle_width = 10
        self.paddle_height = 100
        self.max_score = max_score

        # Load sound effects
        assets_path = os.path.join(os.path.dirname(__file__), '..', 'assets')
        self.sound_paddle_hit = pygame.mixer.Sound(os.path.join(assets_path, 'paddle_hit.wav'))
        self.sound_wall_bounce = pygame.mixer.Sound(os.path.join(assets_path, 'wall_bounce.wav'))
        self.sound_score = pygame.mixer.Sound(os.path.join(assets_path, 'score.wav'))

        # Player (Left) and AI (Right)
        self.player = Paddle(10, height // 2 - 50, self.paddle_width, self.paddle_height)
        self.ai = Paddle(width - 20, height // 2 - 50, self.paddle_width, self.paddle_height)

        # Ball with sound effects passed in
        self.ball = Ball(
            width // 2, height // 2, 7, 7,
            width, height,
            self.sound_paddle_hit,
            self.sound_wall_bounce,
            self.sound_score
        )

        # Score
        self.player_score = 0
        self.ai_score = 0
        self.font = pygame.font.SysFont("Arial", 30)

        # Game state
        self.game_over = False
        self.winner_message = None

    def handle_input(self):
        if self.game_over:
            return
        keys = pygame.key.get_pressed()
        if keys[pygame.K_w]:
            self.player.move(-10, self.height)
        if keys[pygame.K_s]:
            self.player.move(10, self.height)

    def update(self):
        if self.game_over:
            return

        self.ball.move()
        self.ball.check_collision([self.player, self.ai])

        # Scoring
        if self.ball.x <= 0:
            self.ai_score += 1
            self.sound_score.play()
            self.ball.reset()
        elif self.ball.x >= self.width:
            self.player_score += 1
            self.sound_score.play()
            self.ball.reset()

        # AI tracking
        self.ai.auto_track(self.ball, self.height)

        # Check for win
        self.check_game_over()

    def render(self, screen):
        screen.fill((0, 0, 0))
        pygame.draw.rect(screen, WHITE, self.player.rect())
        pygame.draw.rect(screen, WHITE, self.ai.rect())
        pygame.draw.ellipse(screen, WHITE, self.ball.rect())
        pygame.draw.aaline(screen, WHITE, (self.width // 2, 0), (self.width // 2, self.height))

        # Scores
        player_text = self.font.render(str(self.player_score), True, WHITE)
        ai_text = self.font.render(str(self.ai_score), True, WHITE)
        screen.blit(player_text, (self.width // 4, 20))
        screen.blit(ai_text, (self.width * 3 // 4, 20))

        if self.game_over:
            self.display_game_over(screen)

    def check_game_over(self):
        if self.player_score >= self.max_score:
            self.winner_message = "Player Wins!"
            self.game_over = True
        elif self.ai_score >= self.max_score:
            self.winner_message = "AI Wins!"
            self.game_over = True

    def display_game_over(self, screen):
        winner_text = self.font.render(self.winner_message, True, WHITE)
        screen.blit(
            winner_text,
            (self.width // 2 - winner_text.get_width() // 2, self.height // 2 - 100),
        )

        # Replay menu
        options = [
            "Press 3 for Best of 3",
            "Press 5 for Best of 5",
            "Press 7 for Best of 7",
            "Press ESC to Exit",
        ]
        for i, text in enumerate(options):
            option_text = self.font.render(text, True, WHITE)
            screen.blit(
                option_text,
                (self.width // 2 - option_text.get_width() // 2, self.height // 2 - 20 + i * 40),
            )

    def handle_replay_choice(self, event):
        if not self.game_over:
            return

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_3:
                self.reset_game(3)
            elif event.key == pygame.K_5:
                self.reset_game(5)
            elif event.key == pygame.K_7:
                self.reset_game(7)
            elif event.key == pygame.K_ESCAPE:
                pygame.quit()
                exit()

    def reset_game(self, max_score=None):
        self.player_score = 0
        self.ai_score = 0
        self.ball.reset()
        self.player.y = self.height // 2 - self.paddle_height // 2
        self.ai.y = self.height // 2 - self.paddle_height // 2
        self.game_over = False
        self.winner_message = None
        if max_score:
            self.max_score = max_score
