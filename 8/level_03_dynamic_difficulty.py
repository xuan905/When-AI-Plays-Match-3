"""
練功檔案3：動態調整關卡難度

功能：
- 根據回合數或分數，增加障礙方塊數量
- 模擬多層難度變化
- Pygame 視覺化

結果示意：
隨遊戲進度，棋盤出現更多障礙，玩家需調整策略

劇情比喻：
棋盤變化就像遊戲世界隨時間改變，AI必須適應。
李哥：「每一層都有新挑戰，別掉以輕心。」
"""

import pygame
import numpy as np
import random

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Dynamic Difficulty")

OBSTACLE = 5

def generate_board(level):
    board = np.random.randint(1,5,size=(BOARD_SIZE,BOARD_SIZE))
    # 隨著 level 增加障礙數量
    for _ in range(level):
        board[random.randint(0,BOARD_SIZE-1)][random.randint(0,BOARD_SIZE-1)] = OBSTACLE
    return board

level = 1
board = generate_board(level)
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(128,128,128),(255,255,0)]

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
pygame.quit()
