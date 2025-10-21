"""
練功檔案4：訓練 DQN，更新 Q 值

功能：
- 建立訓練迴圈
- 使用 minibatch 更新 policy_net
- 支持 ε-greedy 策略探索

結果示意：
經過多局訓練，policy_net 能選出最佳動作，reward 穩定提升

劇情比喻：
AI透過大量模擬遊戲，智慧逐漸累積。
李哥：「每一次模擬都是智慧的養分。」
"""

import torch
import torch.nn as nn
import torch.optim as optim
import numpy as np
import random
from dqn_01_model import DQN
from dqn_02_replay_memory import ReplayMemory

input_dim = 36
output_dim = 4
policy_net = DQN(input_dim, output_dim)
target_net = DQN(input_dim, output_dim)
target_net.load_state_dict(policy_net.state_dict())
target_net.eval()

memory = ReplayMemory(100)
optimizer = optim.Adam(policy_net.parameters(), lr=0.001)
criterion = nn.MSELoss()
epsilon = 0.2
gamma = 0.9
batch_size = 4

# 模擬訓練 5 步
for step in range(5):
    state = np.random.rand(36)
    action = random.randint(0,3) if random.random()<epsilon else torch.argmax(policy_net(torch.tensor(state,dtype=torch.float))).item()
    reward = np.random.randint(1,10)
    next_state = np.random.rand(36)
    done = False
    memory.push(state, action, reward, next_state, done)
    
    if len(memory) >= batch_size:
        batch = memory.sample(batch_size)
        states = torch.tensor([b[0] for b in batch], dtype=torch.float)
        actions = torch.tensor([b[1] for b in batch]).unsqueeze(1)
        rewards = torch.tensor([b[2] for b in batch], dtype=torch.float)
        next_states = torch.tensor([b[3] for b in batch], dtype=torch.float)
        
        q_values = policy_net(states).gather(1, actions)
        next_q_values = target_net(next_states).max(1)[0].detach()
        expected_q_values = rewards + gamma * next_q_values
        expected_q_values = expected_q_values.unsqueeze(1)
        
        loss = criterion(q_values, expected_q_values)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

print("訓練迴圈模擬完成")
