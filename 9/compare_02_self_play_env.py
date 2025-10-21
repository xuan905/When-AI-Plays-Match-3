"""
練功檔案2：建立自對弈環境

功能：
- 模擬兩個 AI 在同一棋盤對弈
- 紀錄每回合動作與分數
- Pygame 顯示對弈棋盤

結果示意：
兩個 AI 交替行動，分數計算中

劇情比喻：
AI們互相挑戰，棋盤成為戰場。
"""

import pygame
import numpy as np
import random

pygame.init()
CELL_SIZE = 40
BOARD_SIZE = 6
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Self-Play Environment")

board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))
colors = [(0,0,0),(255,0,0),(0,255,0),(0,0,255),(255,255,0)]

scores = {"AI_1":0, "AI_2":0}
turn = "AI_1"

def random_move(board):
    x,y = random.randint(0,BOARD_SIZE-1), random.randint(0,BOARD_SIZE-1)
    board[y][x] = random.randint(1,4)
    return 1

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    # 模擬行動
    scores[turn] += random_move(board)
    turn = "AI_2" if turn=="AI_1" else "AI_1"
    SCREEN.fill((50,50,50))
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            pygame.draw.rect(SCREEN, colors[board[y][x]], (x*CELL_SIZE, y*CELL_SIZE, CELL_SIZE, CELL_SIZE))
    pygame.display.flip()
    pygame.time.delay(300)
pygame.quit()
