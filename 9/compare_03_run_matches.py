"""
練功檔案3：進行多場對戰，計算分數與勝率

功能：
- 模擬多場自對弈比賽
- 記錄勝利次數與平均分數
- Pygame 顯示簡單棋盤狀態

結果示意：
多場比賽勝率與分數統計

劇情比喻：
AI透過多場比賽累積經驗，互相學習。
"""

import pygame
import numpy as np
import random

pygame.init()
BOARD_SIZE = 6
CELL_SIZE = 40
SCREEN = pygame.display.set_mode((BOARD_SIZE*CELL_SIZE, BOARD_SIZE*CELL_SIZE))
pygame.display.set_caption("Run Multiple Matches")

agents = ["AI_1","AI_2"]
matches = 5
results = {a:[] for a in agents}

def simulate_game():
    return random.randint(10,50), random.randint(10,50)

for _ in range(matches):
    score1, score2 = simulate_game()
    results["AI_1"].append(score1)
    results["AI_2"].append(score2)

print("比賽分數統計:", results)
pygame.quit()
