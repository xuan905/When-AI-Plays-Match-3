"""
練功檔案4：多層級 Reward Shaping

功能：
- 設計不同 reward 回饋，鼓勵完成關卡任務
- 特殊方塊或高難度消除獲得額外分數

結果示意：
每次消除後回傳分數，並記錄在 log 中

劇情比喻：
李哥教 AI 分數不只是消除數，還包括策略運用。
AI學會獎勵自己正確的決策，而不是只求消除數量。
"""

import numpy as np

def reward_function(cleared, special=False, level=1):
    reward = cleared * 10
    if special:
        reward += 20
    reward += level * 5
    return reward

# 範例計算
print("普通消除 3 個方塊:", reward_function(3))
print("特殊方塊消除 3 個:", reward_function(3, special=True))
print("第2層特殊消除:", reward_function(3, special=True, level=2))
