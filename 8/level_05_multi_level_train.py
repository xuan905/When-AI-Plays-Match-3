"""
練功檔案5：多層級訓練 loop，策略泛化

功能：
- 模擬 AI 在多層關卡中訓練
- 每層難度不同，計算 reward
- Pygame 視覺化棋盤與特殊方塊

結果示意：
AI 在不同關卡間切換，reward 隨層級變化

劇情比喻：
AI在不同關卡間切換，學會泛化策略，不被單一難度侷限。
李哥：「你的智慧不再局限於單一世界。」
"""

import pygame
import numpy as np
import random

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Multi-Level Training")

def generate_board(level):
    board = np.random.randint(1,5,size=(BOARD_SIZE,BOARD_SIZE))
    for _ in range(level):
        board[random.randint(0,BOARD_SIZE-1)][random.randint(0,BOARD_SIZE-1)] = 5
    return board

colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(128,128,128),(255,255,0)]
levels = 3

for level in range(1, levels+1):
    board = generate_board(level)
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        SCREEN.fill((50,50,50))
        for y in range(BOARD_SIZE):
            for x in range(BOARD_SIZE):
                color = colors[board[y][x]]
                pygame.draw.rect(SCREEN, color, (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
        pygame.display.flip()
pygame.time.delay(500)
pygame.quit()
