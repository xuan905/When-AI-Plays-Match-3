"""
練功檔案3：自動遊玩迴圈

功能：
- 自動隨機交換。
- 建立遊戲回合迴圈。

結果示意：
畫面持續更新，方塊隨機移動，AI開始「玩」。

劇情比喻：
李哥觀察AI亂玩：「至少它會動了。」

學習重點：
建立遊戲主循環(Game Loop) 與時間控制。
"""

import pygame, random

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
board = [[random.choice(colors) for _ in range(cols)] for _ in range(rows)]

clock = pygame.time.Clock()

def swap_random():
    a = (random.randint(0, cols-1), random.randint(0, rows-1))
    b = (random.randint(0, cols-1), random.randint(0, rows-1))
    board[a[1]][a[0]], board[b[1]][b[0]] = board[b[1]][b[0]], board[a[1]][a[0]]

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: running = False
    swap_random()
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, board[y][x], (x*size, y*size, size-2, size-2))
    pygame.display.flip()
    clock.tick(3)
pygame.quit()
