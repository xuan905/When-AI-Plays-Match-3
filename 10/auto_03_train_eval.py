"""
練功檔案3：訓練不同參數模型並評估

功能：
- 模擬多組參數訓練
- 記錄每組參數的分數
- Pygame 可視化棋盤

結果示意：
不同參數模型分數比較

劇情比喻：
AI進行多次訓練比對，找出最有潛力的策略。
"""

import pygame
import numpy as np
import random

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 40
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Train and Evaluate Params")

agents_params = [(0.1,0.9,0.1),(0.2,0.9,0.2),(0.3,0.95,0.1)]
results = []

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

for lr,gamma,epsilon in agents_params:
    score = random.randint(20,50)
    results.append((lr,gamma,epsilon,score))

print("Training Results:", results)
pygame.quit()
