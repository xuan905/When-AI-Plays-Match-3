"""
功能：模擬方塊下落填補空缺
劇情比喻：
李哥編寫「重力法典」，讓失去能量的靈魂之上，
新的能量自然落下，填補空缺。

重點：
- 模擬重力下落
- 將上方非空格往下移
結果示意：
每次下落後，棋盤自動填滿底部。
"""

import pygame, random

pygame.init()
WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS
colors = [(255,100,100),(100,255,100),(100,100,255),(255,255,100),(80,80,80)]
screen = pygame.display.set_mode((WIDTH, HEIGHT))

board = [[random.randint(0,3) for _ in range(COLS)] for _ in range(ROWS)]
for _ in range(10):
    board[random.randint(0,ROWS-1)][random.randint(0,COLS-1)] = -1

def apply_gravity(board):
    for c in range(COLS):
        column = [board[r][c] for r in range(ROWS) if board[r][c] != -1]
        empty = ROWS - len(column)
        board[:empty] = [[-1]*COLS for _ in range(empty)]
        for r in range(empty, ROWS):
            board[r][c] = column[r-empty]

clock = pygame.time.Clock()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); exit()
    apply_gravity(board)
    screen.fill((0,0,0))
    for r in range(ROWS):
        for c in range(COLS):
            color = colors[board[r][c]] if board[r][c] >=0 else (80,80,80)
            pygame.draw.rect(screen, color, pygame.Rect(c*CELL, r*CELL, CELL-2, CELL-2))
    pygame.display.flip()
    clock.tick(1)
