"""
練功檔案5：將多局遊玩轉為平均特徵分佈

功能：
- 建立多局棋盤
- 每局棋盤向量化
- 計算每個位置平均顏色特徵

結果示意：
6x6 特徵矩陣（平均值）
可視化趨勢或輸入神經網路

劇情比喻：
AI第一次「回想」它看過的棋盤。
李哥：「觀察加總，才有智慧。」
"""

import numpy as np

rows, cols = 6, 6
games = 5
boards = [np.random.randint(0,4,(rows,cols)) for _ in range(games)]
vectors = [b.flatten() for b in boards]
avg_features = np.mean(vectors, axis=0)

for i, b in enumerate(boards):
    print(f"第{i+1}局棋盤:\n{b}\n")
print("平均特徵向量：\n", avg_features)
