"""
第10章：自動調參 — 李哥的Meta AI
練功檔案1：設定不同超參數組合 (Grid Search)

功能：
- 建立不同 learning_rate, γ, ε 組合
- 模擬簡單棋盤遊戲環境
- Pygame 顯示棋盤狀態

結果示意：
多組參數正在測試中

劇情比喻：
AI翻閱策略手冊，試不同學習公式。
"""

import pygame
import numpy as np
import itertools

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Grid Search Params")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

learning_rates = [0.1,0.3]
gammas = [0.9,0.95]
epsilons = [0.1,0.2]

param_grid = list(itertools.product(learning_rates,gammas,epsilons))
print("Parameter Grid:", param_grid)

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
