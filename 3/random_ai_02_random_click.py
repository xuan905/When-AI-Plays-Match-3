"""
練功檔案2：隨機點擊交換

功能：
- AI 隨機選兩格交換。
- 每秒自動嘗試。

結果示意：
方塊不停交換位置，但沒有分數機制。

劇情比喻：
AI像剛學走路的嬰兒，亂抓亂換：「這樣行嗎？」

學習重點：
理解行為空間(action space)。
"""

import pygame, random, time

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
board = [[random.choice(colors) for _ in range(cols)] for _ in range(rows)]

def swap(a, b):
    ax, ay = a
    bx, by = b
    board[ay][ax], board[by][bx] = board[by][bx], board[ay][ax]

running = True
last_action = time.time()
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: running = False

    if time.time() - last_action > 0.5:
        a = (random.randint(0, cols-1), random.randint(0, rows-1))
        b = (random.randint(0, cols-1), random.randint(0, rows-1))
        swap(a, b)
        last_action = time.time()

    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, board[y][x], (x*size, y*size, size-2, size-2))
    pygame.display.flip()
pygame.quit()
