"""
train_dqn_fast.py
功能：快速訓練 DQN 三消 AI，不渲染畫面。
"""

import numpy as np
import random
import torch
import torch.nn as nn
import torch.optim as optim

# --- 超參數 ---
BOARD_SIZE = 6
NUM_COLORS = 3
MAX_EPISODES = 500
MAX_STEP = 50
BATCH_SIZE = 64
GAMMA = 0.99
EPS_START = 1.0
EPS_END = 0.05
EPS_DECAY = 0.995
LR = 0.001
REPLAY_CAPACITY = 10000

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

# --- 棋盤操作 ---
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

def get_valid_actions():
    actions=[]
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            if x<BOARD_SIZE-1: actions.append(((y,x),(y,x+1)))
            if y<BOARD_SIZE-1: actions.append(((y,x),(y+1,x)))
    return actions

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

        if len(buffer)>=BATCH_SIZE:
            batch = buffer.sample(BATCH_SIZE)
            s,a_batch,r,s2 = zip(*batch)
            s = torch.FloatTensor(s).to(device)
            a_batch = torch.LongTensor(a_batch).unsqueeze(1).to(device)
            r = torch.FloatTensor(r).unsqueeze(1).to(device)
            s2 = torch.FloatTensor(s2).to(device)
            qvals = dqn(s).gather(1,a_batch)
            max_next = dqn(s2).max(1)[0].unsqueeze(1)
            target = r + GAMMA*max_next
            loss = criterion(qvals,target)
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()

    epsilon = max(EPS_END,epsilon*EPS_DECAY)
    print(f"Episode {episode+1}/{MAX_EPISODES} TotalReward: {total_reward} Epsilon: {epsilon:.2f}")

torch.save(dqn.state_dict(),"dqn_model.pth")
print("DQN模型已儲存為 dqn_model.pth")
