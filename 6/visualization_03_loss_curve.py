"""
練功檔案3：從 train_log.csv 繪製 loss 曲線

功能：
- 讀取訓練日誌
- 繪製 loss 曲線，觀察模型收斂趨勢

結果示意：
折線圖顯示 loss 隨 episode 下降收斂

劇情比喻：
AI看到自己的錯誤逐漸減少，像畫一條收斂的軌跡。
李哥：「每個失誤都是學習的足跡。」
"""

import pandas as pd
import matplotlib.pyplot as plt

log_df = pd.read_csv("train_log.csv")

plt.plot(log_df['episode'], log_df['loss'], marker='x', color='red')
plt.title("Loss Curve")
plt.xlabel("Episode")
plt.ylabel("Loss")
plt.grid(True)
plt.show()
