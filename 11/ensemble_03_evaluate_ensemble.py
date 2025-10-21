"""
練功檔案3：測試融合策略在不同棋盤上的表現

功能：
- 模擬融合策略在多種棋盤上測試
- 記錄勝率與平均分數

結果示意：
融合策略表現優於單一模型

劇情比喻：
AI融合後，在各種棋盤上展現威力。
"""

import numpy as np
import random

boards = [np.random.randint(1,5,(6,6)) for _ in range(5)]
scores = []

for b in boards:
    score = random.randint(30,60)
    scores.append(score)

print("Ensemble Scores:", scores)
print("Average Score:", np.mean(scores))
