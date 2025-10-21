"""
檔案名稱：chapter1_env_setup_01.py
功能：建立棋盤環境的資料結構 (Environment)
劇情比喻：
李哥創造了方塊宇宙的基本法則。
在空無一物的螢幕上，六乘六的彩色世界逐漸成形。
結果示意：
顯示一個隨機產生的 6x6 色塊棋盤，可關閉視窗結束。
"""

import pygame, random

pygame.init()
W, H = 480, 480
ROWS, COLS = 6, 6
CELL = W // COLS
COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("三消 AI - 棋盤生成")

grid = [[random.choice(COLORS) for _ in range(COLS)] for _ in range(ROWS)]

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
