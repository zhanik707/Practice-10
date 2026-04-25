import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Paint App (Mac Trackpad)")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE  = (0, 0, 255)

colors = [BLACK, RED, GREEN, BLUE]
current_color = BLACK

# Tools
PENCIL = "pencil"
RECT = "rect"
CIRCLE = "circle"
ERASER = "eraser"

tool = PENCIL

canvas = pygame.Surface((WIDTH, HEIGHT))
canvas.fill(WHITE)

drawing = False
start_pos = None

def draw_palette():
    for i, color in enumerate(colors):
        pygame.draw.rect(screen, color, (10 + i*50, 10, 40, 40))

running = True
while running:
    screen.fill(WHITE)
    screen.blit(canvas, (0, 0))
    draw_palette()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # 🎨 выбор цвета
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos

            for i in range(len(colors)):
                if 10 + i*50 <= mx <= 50 + i*50 and 10 <= my <= 50:
                    current_color = colors[i]

            drawing = True
            start_pos = event.pos

        if event.type == pygame.MOUSEBUTTONUP:
            if drawing:
                end_pos = event.pos

                if tool == RECT:
                    x = min(start_pos[0], end_pos[0])
                    y = min(start_pos[1], end_pos[1])
                    w = abs(start_pos[0] - end_pos[0])
                    h = abs(start_pos[1] - end_pos[1])
                    pygame.draw.rect(canvas, current_color, (x, y, w, h))

                elif tool == CIRCLE:
                    radius = int(((end_pos[0]-start_pos[0])**2 + (end_pos[1]-start_pos[1])**2) ** 0.5)
                    pygame.draw.circle(canvas, current_color, start_pos, radius)

            drawing = False

        # ⌨️ смена инструмента
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_1:
                tool = PENCIL
            if event.key == pygame.K_2:
                tool = RECT
            if event.key == pygame.K_3:
                tool = CIRCLE
            if event.key == pygame.K_4:
                tool = ERASER

    # ✏️ карандаш
    if pygame.mouse.get_pressed()[0]:
        mx, my = pygame.mouse.get_pos()

        if tool == PENCIL:
            pygame.draw.circle(canvas, current_color, (mx, my), 3)

        elif tool == ERASER:
            pygame.draw.circle(canvas, WHITE, (mx, my), 10)

    # 👁 preview фигур
    if drawing:
        mx, my = pygame.mouse.get_pos()

        if tool == RECT:
            pygame.draw.rect(screen, current_color,
                             (*start_pos, mx-start_pos[0], my-start_pos[1]), 1)

        elif tool == CIRCLE:
            radius = int(((mx-start_pos[0])**2 + (my-start_pos[1])**2) ** 0.5)
            pygame.draw.circle(screen, current_color, start_pos, radius, 1)

    # UI текст
    font = pygame.font.SysFont(None, 24)
    text = font.render(f"Tool: {tool} (1-pencil,2-rect,3-circle,4-eraser)", True, BLACK)
    screen.blit(text, (10, 60))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()