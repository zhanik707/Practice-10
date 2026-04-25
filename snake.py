import pygame
import random
import sys

pygame.init()

# Screen size
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# Snake settings
block_size = 20

# Font
font = pygame.font.SysFont("Arial", 25)


# Draw text
def show_text(text, x, y, color=WHITE):
    label = font.render(text, True, color)
    screen.blit(label, (x, y))


# Generate food not on snake
def generate_food(snake):
    while True:
        x = random.randrange(0, WIDTH, block_size)
        y = random.randrange(0, HEIGHT, block_size)
        if [x, y] not in snake:
            return [x, y]


def game():

    game_over = False
    game_close = False

    snake = [[100, 100]]
    direction = "RIGHT"

    food = generate_food(snake)

    score = 0
    level = 1
    foods_to_next_level = 3

    # 🐢 START SLOWER SPEED
    speed = 6

    while not game_over:

        while game_close:
            screen.fill(BLACK)
            show_text("Game Over! C - restart / Q - quit", 60, 150)
            show_text(f"Score: {score}", 250, 200)
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        game_over = True
                        game_close = False
                    if event.key == pygame.K_c:
                        game()

        # Controls
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                game_over = True

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and direction != "RIGHT":
                    direction = "LEFT"
                if event.key == pygame.K_RIGHT and direction != "LEFT":
                    direction = "RIGHT"
                if event.key == pygame.K_UP and direction != "DOWN":
                    direction = "UP"
                if event.key == pygame.K_DOWN and direction != "UP":
                    direction = "DOWN"

        # Move snake
        head = snake[0].copy()

        if direction == "LEFT":
            head[0] -= block_size
        if direction == "RIGHT":
            head[0] += block_size
        if direction == "UP":
            head[1] -= block_size
        if direction == "DOWN":
            head[1] += block_size

        # Wall collision
        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT:
            game_close = True

        # Self collision
        if head in snake:
            game_close = True

        snake.insert(0, head)

        # Eat food
        if head == food:
            score += 1
            food = generate_food(snake)

            # Level system
            if score % foods_to_next_level == 0:
                level += 1
                speed += 1   # 🟢 smoother speed increase

        else:
            snake.pop()

        # Drawing
        screen.fill(BLACK)

        for block in snake:
            pygame.draw.rect(screen, GREEN, (block[0], block[1], block_size, block_size))

        pygame.draw.rect(screen, RED, (food[0], food[1], block_size, block_size))

        show_text(f"Score: {score}", 10, 10)
        show_text(f"Level: {level}", 10, 40)

        pygame.display.update()

        clock.tick(speed)

    pygame.quit()
    sys.exit()


game()