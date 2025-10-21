"""
練功檔案4：從pygame畫面即時轉換成向量特徵

功能：
- 建立 pygame 棋盤畫面
- 讀取畫面每格顏色
- 將棋盤轉換成向量特徵矩陣

結果示意：
pygame畫面 -> 特徵矩陣 -> 神經網路輸入

劇情比喻：
李哥安裝了「眼睛模組」，AI能邊看邊記錄。
"""

import pygame, numpy as np
import random

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
board = np.random.randint(0, len(colors), (rows, cols))

def draw_board():
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, colors[board[y][x]], (x*size, y*size, size-2, size-2))

def board_to_vector(board_matrix):
    return board_matrix.flatten()

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    draw_board()
    pygame.display.flip()

vec = board_to_vector(board)
pygame.quit()
print("棋盤向量化結果：\n", vec)
