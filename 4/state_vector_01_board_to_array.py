"""
第4章：觀察與記憶 — 狀態向量化
練功檔案1：將棋盤轉為顏色代碼矩陣

功能：
- 建立 6x6 三消棋盤
- 使用顏色索引代表狀態（0=紅,1=綠,2=藍,3=黃）
- 以 NumPy 儲存為矩陣

結果示意：
[[0 1 3 2 2 1]
 [2 0 0 1 3 3]
 ...]

劇情比喻：
AI第一次「看見」世界。
李哥：「這些顏色，能不能變成數字？」
AI點點頭：「那我就能學起來。」
"""

import pygame, random
import numpy as np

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

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    draw_board()
    pygame.display.flip()
pygame.quit()

print("棋盤狀態矩陣：")
print(board)
