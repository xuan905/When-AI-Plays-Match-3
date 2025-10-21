"""
練功檔案5：可視化不同超參數對分數影響

功能：
- 使用 matplotlib 繪製不同參數對分數影響圖
- 比較多組參數的表現
- Pygame 可選顯示棋盤

結果示意：
折線圖顯示分數隨參數變化

劇情比喻：
統計圖呈現 AI 智慧曲線，直觀決策參數選擇。
"""

import matplotlib.pyplot as plt

results = [
    {"lr":0.1,"score":30},
    {"lr":0.2,"score":35},
    {"lr":0.3,"score":40}
]

lrs = [r["lr"] for r in results]
scores = [r["score"] for r in results]

plt.plot(lrs,scores, marker='o')
plt.xlabel("Learning Rate")
plt.ylabel("Score")
plt.title("Parameter Tuning Result")
plt.show()
