"""
練功檔案4：繪製 reward / loss 的移動平均曲線

功能：
- 計算 reward 與 loss 移動平均
- 平滑曲線以觀察整體趨勢

結果示意：
折線圖顯示平滑後 reward 與 loss 的趨勢線

劇情比喻：
李哥：「平滑曲線能更清楚看見趨勢。」
AI：「我可以更直覺地理解自己的進步。」
"""

import pandas as pd
import matplotlib.pyplot as plt

log_df = pd.read_csv("train_log.csv")
window = 3
reward_ma = log_df['reward'].rolling(window).mean()
loss_ma = log_df['loss'].rolling(window).mean()

plt.plot(log_df['episode'], reward_ma, label='Reward MA', color='blue')
plt.plot(log_df['episode'], loss_ma, label='Loss MA', color='red')
plt.title("Moving Average Reward & Loss")
plt.xlabel("Episode")
plt.ylabel("Value")
plt.legend()
plt.grid(True)
plt.show()
