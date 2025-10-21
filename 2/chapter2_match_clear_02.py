"""
功能：清除被偵測到的三連線並標記空格
劇情比喻：
AI學會「化光」之術，當三個靈魂共鳴，它懂得讓它們化為能量消散。

重點：
- 消除偵測結果
- 標記空格為 -1
結果示意：
被消除的方塊會變成灰色區塊。
"""

import pygame, random

pygame.init()
WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS
colors = [(255,100,100),(100,255,100),(100,100,255),(255,255,100),(80,80,80)]
screen = pygame.display.set_mode((WIDTH, HEIGHT))

board = [[random.randint(0,3) for _ in range(COLS)] for _ in range(ROWS)]

def detect_matches(board):
    matches = set()
    for r in range(ROWS):
        for c in range(COLS-2):
            if board[r][c] == board[r][c+1] == board[r][c+2]:
                matches |= {(r,c),(r,c+1),(r,c+2)}
    for c in range(COLS):
        for r in range(ROWS-2):
            if board[r][c] == board[r+1][c] == board[r+2][c]:
                matches |= {(r,c),(r+1,c),(r+2,c)}
    return matches

def clear_matches(board, matches):
    for (r,c) in matches:
        board[r][c] = -1

clock = pygame.time.Clock()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); exit()
    matches = detect_matches(board)
    clear_matches(board, matches)
    screen.fill((0,0,0))
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c*CELL, r*CELL, CELL-2, CELL-2)
            color = colors[board[r][c]] if board[r][c] >=0 else (80,80,80)
            pygame.draw.rect(screen, color, rect)
    pygame.display.flip()
    clock.tick(1)
