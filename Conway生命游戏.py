import pygame
import random

WIDTH, HEIGHT = 800, 600
CELL_SIZE = 10
GRID_W = WIDTH // CELL_SIZE
GRID_H = HEIGHT // CELL_SIZE

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (40, 40, 40)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Conway 生命游戏")
clock = pygame.time.Clock()


def create_grid():
    grid = [[0 for _ in range(GRID_H)] for _ in range(GRID_W)]
    for x in range(GRID_W):
        for y in range(GRID_H):
            grid[x][y] = random.randint(0, 1)
    return grid


def count_neighbors(grid, x, y):
    count = 0
    for dx in (-1, 0, 1):
        for dy in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue
            nx = x + dx
            ny = y + dy
            if 0 <= nx < GRID_W and 0 <= ny < GRID_H:
                count += grid[nx][ny]
    return count


def next_generation(grid):
    new_grid = [[0]*GRID_H for _ in range(GRID_W)]
    for x in range(GRID_W):
        for y in range(GRID_H):
            n = count_neighbors(grid, x, y)
            if grid[x][y] == 1:
                if n == 2 or n == 3:
                    new_grid[x][y] = 1
            else:
                if n == 3:
                    new_grid[x][y] = 1
    return new_grid


def draw_grid(grid):
    for x in range(GRID_W):
        for y in range(GRID_H):
            rect = pygame.Rect(x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE-1, CELL_SIZE-1)
            if grid[x][y] == 1:
                pygame.draw.rect(screen, WHITE, rect)
            else:
                pygame.draw.rect(screen, GRAY, rect)


def main():
    grid = create_grid()
    running = True
    pause = False
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    pause = not pause
                if event.key == pygame.K_r:
                    grid = create_grid()
            # 鼠标点击切换细胞死活
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                gx = mx // CELL_SIZE
                gy = my // CELL_SIZE
                if 0 <= gx < GRID_W and 0 <= gy < GRID_H:
                    grid[gx][gy] ^= 1

        screen.fill(BLACK)
        draw_grid(grid)
        if not pause:
            grid = next_generation(grid)

        pygame.display.flip()
        clock.tick(10)

    pygame.quit()


if __name__ == "__main__":
    main()
