import pygame, sys, random
from pygame.locals import *

pygame.init()

WIDTH, HEIGHT = 400, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Racer Final")

clock = pygame.time.Clock()

# Цвета
WHITE = (255, 255, 255)
GRAY = (50, 50, 50)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 150, 0)

font = pygame.font.SysFont(None, 30)
big_font = pygame.font.SysFont(None, 60)

# 🔥 функция сброса игры
def reset_game():
    player = pygame.Rect(170, 480, 60, 90)
    enemy = pygame.Rect(random.randint(100, WIDTH-160), 0, 60, 90)
    coin = pygame.Rect(random.randint(100, WIDTH-120), 0, 20, 20)
    coins = 0
    game_over = False
    return player, enemy, coin, coins, game_over

# начальные значения
player, enemy, coin, coins, game_over = reset_game()

road_y = 0

# ---------------- GAME LOOP ----------------
while True:
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        # 🔥 если game over — нажми R для рестарта
        if event.type == KEYDOWN:
            if event.key == K_r and game_over:
                player, enemy, coin, coins, game_over = reset_game()

    keys = pygame.key.get_pressed()

    if not game_over:
        # движение игрока
        if keys[K_LEFT] and player.left > 80:
            player.x -= 5
        if keys[K_RIGHT] and player.right < WIDTH - 80:
            player.x += 5

        # враг
        enemy.y += 6
        if enemy.top > HEIGHT:
            enemy.x = random.randint(100, WIDTH-160)
            enemy.y = 0

        # монета
        coin.y += 5
        if coin.top > HEIGHT:
            coin.x = random.randint(100, WIDTH-120)
            coin.y = 0

        # столкновения
        if player.colliderect(enemy):
            game_over = True

        if player.colliderect(coin):
            coins += 1
            coin.x = random.randint(100, WIDTH-120)
            coin.y = 0

    # ---------------- РИСУЕМ ----------------
    screen.fill(GREEN)

    # дорога
    pygame.draw.rect(screen, GRAY, (80, 0, WIDTH-160, HEIGHT))

    # границы
    pygame.draw.line(screen, WHITE, (80, 0), (80, HEIGHT), 5)
    pygame.draw.line(screen, WHITE, (WIDTH-80, 0), (WIDTH-80, HEIGHT), 5)

    # полосы
    road_y += 5
    if road_y >= 40:
        road_y = 0

    for i in range(0, HEIGHT, 40):
        pygame.draw.rect(screen, WHITE, (WIDTH//2 - 60, i + road_y, 10, 20))
        pygame.draw.rect(screen, WHITE, (WIDTH//2 + 50, i + road_y, 10, 20))

    # объекты
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, RED, enemy)
    pygame.draw.circle(screen, YELLOW, coin.center, 10)

    # текст
    text = font.render(f"Coins: {coins}", True, WHITE)
    screen.blit(text, (WIDTH - 140, 10))

    # 💥 GAME OVER экран
    if game_over:
        over_text = big_font.render("GAME OVER", True, RED)
        restart_text = font.render("Press R to restart", True, WHITE)
        screen.blit(over_text, (70, HEIGHT//2 - 40))
        screen.blit(restart_text, (110, HEIGHT//2 + 20))

    pygame.display.update()
    clock.tick(60)