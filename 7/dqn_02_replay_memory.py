"""
練功檔案2：建立 Replay Memory，儲存經驗

功能：
- 儲存 (state, action, reward, next_state, done)
- 支持隨機取樣 minibatch 用於訓練

結果示意：
存入多筆經驗後，可隨機抽取 batch

劇情比喻：
李哥教它記住每一次選擇與結果。
AI：「記錄每一刻，我才能不斷成長。」
"""

import random
from collections import deque
import numpy as np

class ReplayMemory:
    def __init__(self, capacity):
        self.memory = deque(maxlen=capacity)
    
    def push(self, state, action, reward, next_state, done):
        self.memory.append((state, action, reward, next_state, done))
    
    def sample(self, batch_size):
        return random.sample(self.memory, batch_size)
    
    def __len__(self):
        return len(self.memory)

# 範例
memory = ReplayMemory(100)
state = np.zeros((6,6))
memory.push(state, 0, 10, state, False)
batch = memory.sample(1)
print("隨機抽取 batch：", batch)
