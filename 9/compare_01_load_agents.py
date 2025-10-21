"""
第9章：學會策略 — 模型評估與對戰
練功檔案1：載入不同訓練好的 AI 模型

功能：
- 模擬載入多個 AI 模型
- 以 dict 儲存不同策略 AI
- Pygame 顯示簡單棋盤

結果示意：
AI齊聚一堂，準備比賽

劇情比喻：
AI齊聚一堂，各自展示智慧。李哥：「看看誰更靈光！」 
"""

import pygame
import numpy as np

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Load AI Agents")

# 模擬不同 AI 模型
agents = {"AI_1":"Random Policy", "AI_2":"Q-Learning", "AI_3":"DQN"}

# 簡單棋盤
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
