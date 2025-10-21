"""
第12章：終極考驗 — AI對抗人類
練功檔案1：建立人機對戰 UI

功能：
- 使用 Pygame 建立棋盤界面
- 顯示玩家與 AI 分數
- 初始化對戰環境

結果示意：
棋盤已顯示，人類與 AI 準備對戰

劇情比喻：
李哥準備擂台，人類與 AI 對決。
"""

import pygame
import numpy as np

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 50
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE + 50))
pygame.display.set_caption("PvP: Human vs AI")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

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
