"""
練功檔案3：更新 Q-table 根據 reward

功能：
- 根據 Q-Learning 更新公式更新 Q 值
- 模擬簡單回報

結果示意：
執行動作後 Q-table 更新，成功消除方塊對應的 Q 值上升

劇情比喻：
AI學會從成功與失敗中修正選擇。
李哥：「每一次選擇都有價值，失敗也能累積智慧。」
"""

import numpy as np

rows, cols = 6,6
actions = ['up','down','left','right']
Q_table = np.zeros((rows,cols,len(actions)))

alpha = 0.1   # 學習率
gamma = 0.9   # 折扣因子
reward = 10

y, x = 2,3
action_idx = 0  # 假設執行 'up'

# 更新公式
Q_table[y][x][action_idx] = Q_table[y][x][action_idx] + alpha * (reward + gamma*np.max(Q_table[y][x]) - Q_table[y][x][action_idx])

print("更新後 Q 值：", Q_table[y][x])
