"""
練功檔案5：結合 reward 與 loss，生成整體成長圖

功能：
- 同時繪製 reward 與 loss 曲線及其移動平均
- 生成整體成長視覺圖，觀察 AI 學習軌跡

結果示意：
折線圖顯示 reward / loss 及移動平均曲線

劇情比喻：
AI第一次看到自己完整的「成長歷程圖」。
李哥：「你的努力都被看見了。」
"""

import pandas as pd
import matplotlib.pyplot as plt

log_df = pd.read_csv("train_log.csv")
window = 3
reward_ma = log_df['reward'].rolling(window).mean()
loss_ma = log_df['loss'].rolling(window).mean()

plt.figure(figsize=(8,5))
plt.plot(log_df['episode'], log_df['reward'], marker='o', color='blue', alpha=0.5, label='Reward')
plt.plot(log_df['episode'], log_df['loss'], marker='x', color='red', alpha=0.5, label='Loss')
plt.plot(log_df['episode'], reward_ma, color='blue', label='Reward MA', linewidth=2)
plt.plot(log_df['episode'], loss_ma, color='red', label='Loss MA', linewidth=2)
plt.title("AI Training Growth Overview")
plt.xlabel("Episode")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.show()
