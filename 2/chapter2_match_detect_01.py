"""
第2章：遊戲邏輯核心 — 三消判定系統
檔案：chapter2_match_detect_01.py
功能：偵測橫向與縱向三連線

劇情比喻：
李哥賜予 AI 「洞察之眼」，讓它能看見方塊世界中，
哪些靈魂因共鳴而產生能量波動。這是世界法則的第一步。

AI學習重點：
- 狀態空間建模
- 模式偵測：判斷三個以上相同顏色的連線

結果示意：
執行後，畫面上會以 Pygame 顯示棋盤，並以紅框標出被偵測到的三連線。
"""

import pygame
import random

pygame.init()
WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS

colors = [(255, 100, 100), (100, 255, 100), (100, 100, 255), (255, 255, 100)]
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Detect Match-3")

board = [[random.randint(0, len(colors) - 1) for _ in range(COLS)] for _ in range(ROWS)]

def detect_matches(board):
    matches = []
    # Horizontal
    for r in range(ROWS):
        for c in range(COLS - 2):
            if board[r][c] == board[r][c+1] == board[r][c+2]:
                matches.append((r, c))
                matches.append((r, c+1))
                matches.append((r, c+2))
    # Vertical
    for c in range(COLS):
        for r in range(ROWS - 2):
            if board[r][c] == board[r+1][c] == board[r+2][c]:
                matches.append((r, c))
                matches.append((r+1, c))
                matches.append((r+2, c))
    return list(set(matches))

clock = pygame.time.Clock()
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
    screen.fill((0, 0, 0))
    matches = detect_matches(board)
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c * CELL, r * CELL, CELL-2, CELL-2)
            pygame.draw.rect(screen, colors[board[r][c]], rect)
            if (r, c) in matches:
                pygame.draw.rect(screen, (255, 0, 0), rect, 3)
    pygame.display.flip()
    clock.tick(2)
pygame.quit()
