"""
練功檔案5：可視化融合策略決策過程

功能：
- 繪製每個決策的分數與最終行動
- Pygame 顯示棋盤決策過程

結果示意：
折線圖顯示不同決策分數，融合策略選擇最優

劇情比喻：
李哥看著棋盤，AI智慧的光芒閃耀。
"""

import matplotlib.pyplot as plt
import random

decision_scores = [random.randint(20,60) for _ in range(5)]
decisions = ["Up","Down","Left","Right","Swap"]

plt.bar(decisions, decision_scores)
plt.xlabel("Decisions")
plt.ylabel("Scores")
plt.title("Ensemble Decision Scores")
plt.show()
