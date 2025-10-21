"""
練功檔案4：更新棋盤狀態與分數

功能：
- 根據玩家或 AI 行動更新棋盤
- 計算分數
- 顯示棋盤最新狀態

結果示意：
棋盤更新，分數顯示

劇情比喻：
李哥看著棋盤，方塊隨人機交替消除。
"""

import pygame
import numpy as np
import random

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 50
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE + 50))
pygame.display.set_caption("PvP: Update Board")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
score = 0

# 模擬一次交換消除
x1,y1 = random.randint(0,5), random.randint(0,5)
x2,y2 = min(x1+1,5), y1
board[y1][x1], board[y2][x2] = board[y2][x2], board[y1][x1]
score += random.randint(5,15)
print("Board Updated. Score:", score)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    SCREEN.fill((50,50,50))
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            pygame.draw.rect(SCREEN, colors[board[y][x]], (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.display.flip()

pygame.quit()
