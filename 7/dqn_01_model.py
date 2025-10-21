"""
第7章：智慧升級 — DQN深度強化學習
練功檔案1：搭建 DQN 神經網路架構

功能：
- 建立簡單神經網路，輸入棋盤狀態，輸出每個動作的 Q 值
- 使用 PyTorch 實作

結果示意：
輸入 6x6 棋盤向量，輸出 [up, down, left, right] Q 值

劇情比喻：
AI 3 號擁有了大腦，開始理解棋盤模式。
李哥：「有了大腦，你可以思考下一步，而不只是隨機選擇。」
"""

import torch
import torch.nn as nn
import torch.nn.functional as F

class DQN(nn.Module):
    def __init__(self, input_dim, output_dim):
        super(DQN, self).__init__()
        self.fc1 = nn.Linear(input_dim, 64)
        self.fc2 = nn.Linear(64, 64)
        self.fc3 = nn.Linear(64, output_dim)
    
    def forward(self, x):
        x = F.relu(self.fc1(x))
        x = F.relu(self.fc2(x))
        return self.fc3(x)

# 範例建立模型
input_dim = 6*6  # 棋盤展平成向量
output_dim = 4    # 上下左右
model = DQN(input_dim, output_dim)
print("DQN 模型建立完成")
