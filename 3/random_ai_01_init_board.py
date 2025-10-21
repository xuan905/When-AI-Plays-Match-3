"""
第3章：李哥的第一個AI — 隨機玩家
練功檔案1：初始化三消棋盤

功能：
- 建立6x6棋盤，隨機生成顏色方塊。
- 顯示初始畫面。

結果示意：
啟動後畫面出現彩色格子，無任何互動。
AI 尚未介入。

劇情比喻：
李哥帶AI來到三消世界。AI張大眼睛：「哇，這世界有好多顏色！」

學習重點：
學會用 pygame 畫格子、建立初始狀態空間。
"""

import pygame, random

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
board = [[random.choice(colors) for _ in range(cols)] for _ in range(rows)]

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, board[y][x], (x*size, y*size, size-2, size-2))
    pygame.display.flip()
pygame.quit()
