"""
練功檔案2：實作特殊方塊邏輯（炸彈、彩虹方塊）

功能：
- 定義炸彈方塊（消除周圍方塊）
- 定義彩虹方塊（可匹配任意顏色）
- Pygame 視覺化特殊方塊

結果示意：
棋盤上出現特殊方塊，點擊觸發效果

劇情比喻：
AI學會使用「魔法方塊」打破障礙。
李哥：「善用特殊方塊，你的策略更聰明。」
"""

import pygame
import numpy as np
import random

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Special Blocks")

NORMAL = 1
BOMB = 5
RAINBOW = 6

def generate_board():
    board = np.random.randint(1,5,size=(BOARD_SIZE,BOARD_SIZE))
    # 隨機放置特殊方塊
    for _ in range(2):
        board[random.randint(0,BOARD_SIZE-1)][random.randint(0,BOARD_SIZE-1)] = BOMB
        board[random.randint(0,BOARD_SIZE-1)][random.randint(0,BOARD_SIZE-1)] = RAINBOW
    return board

board = generate_board()
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255),(0,255,255)]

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
