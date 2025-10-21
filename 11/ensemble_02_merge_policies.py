"""
練功檔案2：將不同模型策略融合成單一策略

功能：
- 模擬多個模型策略融合
- 以投票法決定最終行動
- Pygame 顯示融合後的棋盤決策

結果示意：
融合策略生成完成

劇情比喻：
AI們交換棋藝，合力形成最強戰術。
"""

import pygame
import numpy as np
import random

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 40
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Merge AI Policies")

# 模擬多模型建議
actions_models = [random.randint(0,3) for _ in range(3)]
final_action = max(set(actions_models), key=actions_models.count)
print("Individual Actions:", actions_models, "Merged Action:", final_action)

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
