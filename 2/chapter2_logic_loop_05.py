"""
功能：整合偵測、消除、重力、補新 → 完整邏輯迴圈
劇情比喻：
AI 完成「第一次宇宙循環」。
李哥看著棋盤閃爍，世界自我消除、下落、重生。

重點：
- 完整三消流程
- Reward + 狀態轉移
結果示意：
方塊自動消除、掉落、再生，世界持續循環。
"""

import pygame, random, time

pygame.init()
WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS
colors = [(255,100,100),(100,255,100),(100,100,255),(255,255,100),(80,80,80)]
screen = pygame.display.set_mode((WIDTH, HEIGHT))

board = [[random.randint(0,3) for _ in range(COLS)] for _ in range(ROWS)]

def detect_matches(b):
    matches = set()
    for r in range(ROWS):
        for c in range(COLS-2):
            if b[r][c] == b[r][c+1] == b[r][c+2]:
                matches |= {(r,c),(r,c+1),(r,c+2)}
    for c in range(COLS):
        for r in range(ROWS-2):
            if b[r][c] == b[r+1][c] == b[r+2][c]:
                matches |= {(r,c),(r+1,c),(r+2,c)}
    return matches

def clear_matches(b,m):
    for (r,c) in m:
        b[r][c]=-1

def apply_gravity(b):
    for c in range(COLS):
        col=[b[r][c] for r in range(ROWS) if b[r][c]!=-1]
        for r in range(ROWS-1,-1,-1):
            b[r][c]=col.pop() if col else -1

def refill_board(b):
    for r in range(ROWS):
        for c in range(COLS):
            if b[r][c]==-1:
                b[r][c]=random.randint(0,3)

clock = pygame.time.Clock()
while True:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit(); exit()

    matches = detect_matches(board)
    if matches:
        clear_matches(board, matches)
        time.sleep(0.3)
        apply_gravity(board)
        refill_board(board)
    screen.fill((0,0,0))
    for r in range(ROWS):
        for c in range(COLS):
            col = colors[board[r][c]] if board[r][c]>=0 else (80,80,80)
            pygame.draw.rect(screen, col, pygame.Rect(c*CELL, r*CELL, CELL-2, CELL-2))
    pygame.display.flip()
    clock.tick(3)
