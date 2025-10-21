"""
練功檔案5：評估 Q-learning 策略，觀察分數提升

功能：
- 根據已訓練 Q-table 選擇最佳行動
- 模擬多局遊玩，計算平均分數

結果示意：
AI 選擇動作平均分數比隨機玩家高

劇情比喻：
AI第一次展示「智慧」，比隨機玩家更穩定得分。
李哥：「看，它終於學會選擇了。」
"""

import numpy as np
import random

rows, cols = 6,6
actions = ['up','down','left','right']
Q_table = np.random.randint(0,10,(rows,cols,len(actions)))  # 假設已訓練過

def select_best_action(y,x):
    return actions[np.argmax(Q_table[y][x])]

# 模擬多局
scores = []
for episode in range(5):
    score = 0
    for y in range(rows):
        for x in range(cols):
            action = select_best_action(y,x)
            score += Q_table[y][x][actions.index(action)]
    scores.append(score)

print("各局分數：", scores)
print("平均分數：", np.mean(scores))
