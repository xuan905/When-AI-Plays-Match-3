"""
檔案名稱：chapter1_state_vision_02.py
功能：將棋盤轉成 AI 可讀取的狀態 (State Encoding)
劇情比喻：
AI睜開眼，看見彩色的世界。
色彩被轉成數字，感官變成了向量。
結果示意：
在視窗顯示棋盤，終端列印對應的數值矩陣。
"""

import pygame, random, numpy as np

pygame.init()
W, H = 480, 480
ROWS, COLS = 6, 6
CELL = W // COLS
COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

def color_to_index(color):
    return COLORS.index(color)

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("AI視覺啟動")

grid = [[random.choice(COLORS) for _ in range(COLS)] for _ in range(ROWS)]

def get_state_matrix(grid):
    return np.array([[color_to_index(c) for c in row] for row in grid])

print("AI眼中的棋盤狀態：\n", get_state_matrix(grid))

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, grid[r][c], (c*CELL, r*CELL, CELL-2, CELL-2))
    pygame.display.flip()
pygame.quit()
