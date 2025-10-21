"""
練功檔案2：捕捉玩家輸入

功能：
- 玩家使用滑鼠點擊選擇方塊
- 顯示選取框
- 準備進行交換操作

結果示意：
玩家可操作棋盤，選擇方塊進行消除

劇情比喻：
玩家第一次進場，緊張操作棋盤。
"""

import pygame
import numpy as np

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 50
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("PvP: Human Input")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
selected = None

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            cell = (my//CELL_SIZE, mx//CELL_SIZE)
            selected = cell
            print("Player selected:", selected)
    SCREEN.fill((50,50,50))
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            rect = pygame.Rect(x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE)
            pygame.draw.rect(SCREEN, colors[board[y][x]], rect)
            if selected == (y,x):
                pygame.draw.rect(SCREEN, (255,255,255), rect, 3)
    pygame.display.flip()

pygame.quit()
