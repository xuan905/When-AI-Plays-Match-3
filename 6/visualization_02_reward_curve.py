"""
練功檔案2：從 train_log.csv 繪製 reward 曲線

功能：
- 讀取訓練日誌
- 繪製 reward 曲線，觀察 AI 成長趨勢

結果示意：
折線圖顯示 reward 隨 episode 增加而波動

劇情比喻：
李哥說：「看，它每天都進步了。」
AI眼睛一亮，第一次看到自己的分數軌跡。
"""

import pandas as pd
import matplotlib.pyplot as plt

log_df = pd.read_csv("train_log.csv")

plt.plot(log_df['episode'], log_df['reward'], marker='o', color='blue')
plt.title("Reward Curve")
plt.xlabel("Episode")
plt.ylabel("Reward")
plt.grid(True)
plt.show()
