"""
功能：在空白處補上新方塊
劇情比喻：
世界的循環法則啟動，李哥讓新的靈魂誕生，
空白處自動再生色彩。

重點：
- 隨機填補空白（-1）
結果示意：
灰色空格會被隨機新顏色補滿。
"""

import pygame, random

pygame.init()
WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS
colors = [(255,100,100),(100,255,100),(100,100,255),(255,255,100)]
screen = pygame.display.set_mode((WIDTH, HEIGHT))

board = [[random.randint(-1,3) for _ in range(COLS)] for _ in range(ROWS)]

def refill_board(board):
    for r in range(ROWS):
        for c in range(COLS):
            if board[r][c] == -1:
                board[r][c] = random.randint(0,3)

clock = pygame.time.Clock()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); exit()
    refill_board(board)
    screen.fill((0,0,0))
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, colors[board[r][c]], pygame.Rect(c*CELL, r*CELL, CELL-2, CELL-2))
    pygame.display.flip()
    clock.tick(1)
