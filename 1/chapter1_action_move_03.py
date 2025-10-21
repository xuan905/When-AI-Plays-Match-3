"""
檔案名稱：chapter1_action_move_03.py
功能：實作交換動作與有效性檢查 (Action)
劇情比喻：
AI學會伸手移動方塊。
它第一次嘗試改變世界的形狀，雖然動作笨拙，但已踏出創造的一步。
結果示意：
點擊兩個相鄰格子可交換顏色，非相鄰則忽略。
"""

import pygame, random

pygame.init()
W, H = 480, 480
ROWS, COLS = 6, 6
CELL = W // COLS
COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("AI動作測試")

grid = [[random.choice(COLORS) for _ in range(COLS)] for _ in range(ROWS)]
selected = None

def is_adjacent(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1

def draw_grid():
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, grid[r][c], (c*CELL, r*CELL, CELL-2, CELL-2))

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.MOUSEBUTTONDOWN:
            x, y = pygame.mouse.get_pos()
            r, c = y // CELL, x // CELL
            if selected and is_adjacent(selected, (r, c)):
                sr, sc = selected
                grid[sr][sc], grid[r][c] = grid[r][c], grid[sr][sc]
                selected = None
            else:
                selected = (r, c)
    screen.fill((0,0,0))
    draw_grid()
    pygame.display.flip()

pygame.quit()
