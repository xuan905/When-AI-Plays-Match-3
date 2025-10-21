"""
練功檔案2：實作 ε-greedy 選擇策略

功能：
- 根據 ε-greedy 選擇行動
- 隨機探索或選擇最大 Q 值動作

結果示意：
棋盤位置 (2,3) 選擇行動 'up' 或隨機行動
可觀察 epsilon 影響探索與利用

劇情比喻：
李哥教它偶爾冒險，嘗試新動作。
AI：「冒險與謹慎，我要平衡。」
"""

import numpy as np
import random

rows, cols = 6,6
actions = ['up','down','left','right']
Q_table = np.zeros((rows,cols,len(actions)))
epsilon = 0.2  # 探索率

def select_action(y, x):
    if random.random() < epsilon:
        return random.choice(actions)
    else:
        return actions[np.argmax(Q_table[y][x])]

# 範例選擇位置 (2,3)
action = select_action(2,3)
print("選擇的行動：", action)
