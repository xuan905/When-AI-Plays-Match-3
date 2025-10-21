"""
練功檔案4：建立訓練循環，自動多局遊玩

功能：
- 模擬多局遊玩，更新 Q-table
- 可觀察分數累積與策略提升

結果示意：
每局結束後 Q-table 持續更新
平均分數逐漸提高

劇情比喻：
AI開始累積經驗，變得愈來愈聰明。
李哥：「經驗是智慧的養分。」
"""

import numpy as np
import random

rows, cols = 6,6
actions = ['up','down','left','right']
Q_table = np.zeros((rows,cols,len(actions)))

alpha = 0.1
gamma = 0.9
epsilon = 0.2

def select_action(y,x):
    return random.choice(actions) if random.random()<epsilon else actions[np.argmax(Q_table[y][x])]

def reward_function():
    return random.randint(0,10)

# 訓練多局
for episode in range(5):
    for y in range(rows):
        for x in range(cols):
            action_idx = actions.index(select_action(y,x))
            reward = reward_function()
            Q_table[y][x][action_idx] += alpha * (reward + gamma*np.max(Q_table[y][x]) - Q_table[y][x][action_idx])

print("訓練後 Q-table：")
print(Q_table)
