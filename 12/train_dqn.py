"""
train_dqn.py
功能：訓練 DQN AI 自動玩三消
劇情比喻：李哥誕生了第二代AI，能根據經驗選更好的方塊交換策略
"""

import numpy as np
import random
import torch
import torch.nn as nn
import torch.optim as optim

BOARD_SIZE = 6        # 棋盤大小，6x6 方塊。越大棋盤狀態空間越大，訓練越慢。
NUM_COLORS = 3        # 方塊顏色數量，決定匹配組合的可能性。顏色越多，學習越難。
MAX_EPISODES = 10    # 訓練總回合數，越大模型學得越穩定，但訓練時間越長。
MAX_STEP = 50         # 每回合最大步數，限制每局遊戲的動作次數，防止無限循環。
BATCH_SIZE = 64       # 每次從 Replay Buffer 取樣訓練的批次大小，批次越大梯度更新更穩定但耗時較長。
GAMMA = 0.99          # 折扣因子 (discount factor)，決定未來獎勵的重要性，接近 1 表示重視長期回報。
EPS_START = 1.0       # ε-greedy 初始探索率，值越大開始時隨機動作越多。
EPS_END = 0.05        # ε-greedy 最小探索率，訓練後期仍保留少量隨機動作。
EPS_DECAY = 0.995     # ε 衰減速度，每回合 ε *= EPS_DECAY，使 AI 越來越少隨機探索。
LR = 0.001            # 學習率 (learning rate)，控制神經網路權重更新速度，太大會不穩定，太小學得慢。
REPLAY_CAPACITY = 10000 # Replay Buffer 容量，存放經驗的最大數量，超過會丟掉最舊資料。容量越大模型記憶越完整，但耗記憶體。


# --- DQN模型 ---
class DQN(nn.Module):
    def __init__(self,input_dim,output_dim):
        super().__init__()
        self.fc = nn.Sequential(
            nn.Linear(input_dim,128),
            nn.ReLU(),
            nn.Linear(128,64),
            nn.ReLU(),
            nn.Linear(64,output_dim)
        )
    def forward(self,x):
        return self.fc(x)

# --- Replay Buffer ---
class ReplayBuffer:
    def __init__(self,capacity):
        self.capacity = capacity
        self.buffer = []
    def push(self,transition):
        self.buffer.append(transition)
        if len(self.buffer) > self.capacity:
            self.buffer.pop(0)
    def sample(self,batch_size):
        return random.sample(self.buffer,batch_size)
    def __len__(self):
        return len(self.buffer)

# --- 棋盤相關 ---
def generate_board():
    return np.random.randint(NUM_COLORS,size=(BOARD_SIZE,BOARD_SIZE))

def swap(board,a,b):
    board[a],board[b]=board[b],board[a]

def detect_matches(board):
    matches = np.zeros_like(board,dtype=bool)
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE-2):
            if board[y,x]==board[y,x+1]==board[y,x+2]:
                matches[y,x:x+3]=True
    for x in range(BOARD_SIZE):
        for y in range(BOARD_SIZE-2):
            if board[y,x]==board[y+1,x]==board[y+2,x]:
                matches[y:y+3,x]=True
    return matches

def apply_gravity(board):
    for x in range(BOARD_SIZE):
        col = board[:,x]
        new_col = col[col!=-1]
        missing = BOARD_SIZE-len(new_col)
        board[:,x] = [-1]*missing + list(new_col)
        for i in range(missing):
            board[i,x] = random.randint(0,NUM_COLORS-1)
    return board

# --- 動作編碼 ---
def get_valid_actions():
    actions=[]
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            if x<BOARD_SIZE-1: actions.append(((y,x),(y,x+1)))
            if y<BOARD_SIZE-1: actions.append(((y,x),(y+1,x)))
    return actions

# --- 選動作 ε-greedy ---
def select_action(dqn,state,epsilon,actions):
    if random.random()<epsilon:
        return random.randint(0,len(actions)-1)
    state_v = torch.FloatTensor(state)
    qvals = dqn(state_v)
    return qvals.argmax().item()

# --- 訓練 ---
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
actions = get_valid_actions()
dqn = DQN(BOARD_SIZE*BOARD_SIZE,len(actions)).to(device)
optimizer = optim.Adam(dqn.parameters(),lr=LR)
criterion = nn.MSELoss()
buffer = ReplayBuffer(REPLAY_CAPACITY)
epsilon = EPS_START

for episode in range(MAX_EPISODES):
    board = generate_board()
    step = 0
    total_reward = 0
    done = False
    while not done:
        state = board.flatten()
        action_idx = select_action(dqn,state,epsilon,actions)
        a,b = actions[action_idx]
        swap(board,a,b)
        matches = detect_matches(board)
        reward = np.sum(matches)*10-1
        total_reward += reward
        while matches.any():
            board = apply_gravity(board)
            matches = detect_matches(board)
        next_state = board.flatten()
        buffer.push((state,action_idx,reward,next_state))
        step+=1
        if step>=MAX_STEP: done=True
        # --- DQN更新 ---
        if len(buffer)>=BATCH_SIZE:
            batch = buffer.sample(BATCH_SIZE)
            s,a,r,s2 = zip(*batch)
            s = torch.FloatTensor(s).to(device)
            a = torch.LongTensor(a).unsqueeze(1).to(device)
            r = torch.FloatTensor(r).unsqueeze(1).to(device)
            s2 = torch.FloatTensor(s2).to(device)
            qvals = dqn(s).gather(1,a)
            max_next = dqn(s2).max(1)[0].unsqueeze(1)
            target = r + GAMMA*max_next
            loss = criterion(qvals,target)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
    epsilon = max(EPS_END,epsilon*EPS_DECAY)

    # --- 簡單列印訓練進度 ---
    print(f"Episode {episode+1}/{MAX_EPISODES} TotalReward: {total_reward} Epsilon: {epsilon:.2f}")

print("訓練完成！儲存模型...")
torch.save(dqn.state_dict(),"dqn_model.pth")
print("DQN模型已儲存為 dqn_model.pth")
