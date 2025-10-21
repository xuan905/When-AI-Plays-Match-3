"""
第6章：視覺化與回饋 — 分數曲線的誕生
練功檔案1：模擬訓練過程，生成 train_log.csv

功能：
- 模擬多局遊戲訓練過程
- 生成每局 reward 與 loss，並存成 train_log.csv

結果示意：
train_log.csv
episode,reward,loss
1,12,5.3
2,15,4.7
...

劇情比喻：
AI開始寫日記，記錄每一次成功與失敗。
李哥：「把每個瞬間記錄下來，你才能回顧與學習。」
"""

import numpy as np
import pandas as pd

episodes = 20
rewards = np.random.randint(5,20,size=episodes)
losses = np.random.uniform(2,6,size=episodes)

log_df = pd.DataFrame({"episode":np.arange(1,episodes+1),
                       "reward":rewards,
                       "loss":losses})
log_df.to_csv("train_log.csv", index=False)
print("train_log.csv 已生成")
