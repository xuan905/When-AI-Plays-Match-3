"""
第8章：難度調整 — 三消世界升級
練功檔案1：建立基礎多層級棋盤環境

功能：
- 建立多層棋盤，每層難度不同
- 使用 NumPy 建立棋盤資料結構
- Pygame 視覺化基礎棋盤

結果示意：
6x6 棋盤，每層方塊隨機生成

劇情比喻：
李哥建造多層樓房，每層棋盤都有不同挑戰。
AI在每一層都必須重新適應。
"""

import pygame
import numpy as np

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Level Environment Basic")

def generate_board():
    return np.random.randint(1, 5, size=(BOARD_SIZE, BOARD_SIZE))

board = generate_board()
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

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
