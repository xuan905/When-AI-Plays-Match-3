"""
練功檔案4：分數追蹤系統

功能：
- 加入簡易消除判定。
- 每成功三連，+10分。
- 自動重置新局。

結果示意：
AI亂玩也偶爾得分，分數顯示在畫面上。

劇情比喻：
李哥：「亂玩也能中獎，至少知道什麼叫『好結果』。」

學習重點：
Reward Function（回饋函式）設計。
"""

import pygame, random

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
font = pygame.font.SysFont(None, 36)
board = [[random.choice(colors) for _ in range(cols)] for _ in range(rows)]
score = 0

def swap_random():
    a = (random.randint(0, cols-1), random.randint(0, rows-1))
    b = (random.randint(0, cols-1), random.randint(0, rows-1))
    board[a[1]][a[0]], board[b[1]][b[0]] = board[b[1]][b[0]], board[a[1]][a[0]]

def check_match():
    global score
    for y in range(rows):
        for x in range(cols-2):
            if board[y][x] == board[y][x+1] == board[y][x+2]:
                score += 10

clock = pygame.time.Clock()
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: running = False
    swap_random()
    check_match()
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, board[y][x], (x*size, y*size, size-2, size-2))
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10, 10))
    pygame.display.flip()
    clock.tick(5)
pygame.quit()
