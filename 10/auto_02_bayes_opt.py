"""
練功檔案2：使用貝氏優化尋找最佳參數

功能：
- 模擬貝氏優化調參
- 隨機模擬不同超參數的分數
- Pygame 顯示棋盤

結果示意：
AI像偵探尋找最優策略寶藏

劇情比喻：
AI像偵探一樣尋找最優策略寶藏。
"""

import pygame
import numpy as np
import random

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Bayesian Optimization Params")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

def evaluate_params(lr,gamma,epsilon):
    return random.randint(20,50)  # 模擬分數

best_score = -1
best_params = None

for _ in range(10):
    lr = random.choice([0.1,0.2,0.3])
    gamma = random.choice([0.9,0.95])
    epsilon = random.choice([0.1,0.2])
    score = evaluate_params(lr,gamma,epsilon)
    if score > best_score:
        best_score = score
        best_params = (lr,gamma,epsilon)

print("Best Params:", best_params, "Score:", best_score)

pygame.quit()
