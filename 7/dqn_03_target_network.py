"""
練功檔案3：建立 Target Network，減少訓練震盪

功能：
- 建立 DQN 的目標網路
- 定期更新 target network 參數

結果示意：
target_net 參數與 policy_net 同步更新後，穩定訓練

劇情比喻：
AI學會「冷靜思考」，避免衝動決策。
李哥：「慢慢累積智慧，別急於改變。」
"""

import torch
import copy

# 假設已經有 policy_net
from dqn_01_model import DQN
input_dim = 36
output_dim = 4
policy_net = DQN(input_dim, output_dim)
target_net = copy.deepcopy(policy_net)
target_net.eval()

print("Target Network 建立完成")
