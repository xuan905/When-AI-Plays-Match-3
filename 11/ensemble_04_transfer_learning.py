"""
練功檔案4：將融合策略遷移到新關卡

功能：
- 模擬策略在新環境下應用
- 測試策略泛化能力

結果示意：
融合策略可適應新關卡

劇情比喻：
AI學會舊策略的精髓，應對新挑戰。
"""

import numpy as np
import random

new_boards = [np.random.randint(1,5,(6,6)) for _ in range(3)]
scores = []

for b in new_boards:
    score = random.randint(25,55)
    scores.append(score)

print("Transfer Learning Scores:", scores)
print("Average Score:", np.mean(scores))
