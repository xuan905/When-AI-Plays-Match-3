"""
第11章：智慧覺醒 — 策略融合與泛化
練功檔案1：載入多個已訓練 AI 模型

功能：
- 模擬載入多個 AI 模型參數
- Pygame 顯示棋盤狀態
- 準備進行策略融合

結果示意：
多個模型已準備就緒

劇情比喻：
李哥召集各位棋手，準備融合智慧。
"""

import pygame
import numpy as np

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 40
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Load Multiple AI Models")

# 模擬多個模型
models = ["Random_AI","Q_Learning_AI","DQN_AI"]
print("Loaded Models:", models)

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
