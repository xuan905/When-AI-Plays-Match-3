"""
第5章：初步學習 — Q-Learning 登場
練功檔案1：建立初始 Q-table

功能：
- 建立 6x6 三消棋盤
- 為每個棋盤位置初始化所有可能交換動作的 Q 值為 0
- 模擬 Q-table 結構

結果示意：
Q-table 狀態: 每個位置對應四個動作 [上, 下, 左, 右]，初始值皆為 0

劇情比喻：
AI拿到空白筆記本，準備記錄每次行動結果。
李哥：「從零開始，你將逐步累積智慧。」
"""

import numpy as np
import pygame

rows, cols = 6, 6
actions = ['up','down','left','right']

# 建立空的 Q-table，維度: rows x cols x actions
Q_table = np.zeros((rows, cols, len(actions)))

print("初始 Q-table：")
print(Q_table)
