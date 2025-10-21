"""
dqn_auto_play_ui.py
功能：載入訓練好的 DQN 模型，自動玩三消，pygame UI 顯示
        - 滑動交換動畫
        - 消除粒子特效
        - 分數與步數即時更新
劇情比喻：李哥的AI展示最終實力，棋盤充滿生動動畫。
"""

import pygame, sys, random, time
import numpy as np
import torch
import torch.nn as nn

# --- 參數 ---
BOARD_SIZE = 6
NUM_COLORS = 3
CELL_SIZE = 60
MARGIN = 5
WIDTH = BOARD_SIZE*CELL_SIZE + MARGIN*(BOARD_SIZE+1)
HEIGHT = BOARD_SIZE*CELL_SIZE + MARGIN*(BOARD_SIZE+1) + 40
FPS = 30
MODEL_PATH = "dqn_model.pth"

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

def get_valid_actions():
    actions=[]
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            if x<BOARD_SIZE-1: actions.append(((y,x),(y,x+1)))
            if y<BOARD_SIZE-1: actions.append(((y,x),(y+1,x)))
    return actions

def select_action(dqn,state,actions):
    state_v = torch.FloatTensor(state)
    qvals = dqn(state_v)
    return qvals.argmax().item()

# --- Pygame畫面 ---
def draw_board(screen,board,score,step):
    screen.fill((30,30,30))
    colors = [(255,50,50),(50,255,50),(50,50,255)]
    for y in range(BOARD_SIZE):
        for x in range(BOARD_SIZE):
            val = board[y,x]
            rect = pygame.Rect(MARGIN + x*(CELL_SIZE+MARGIN),
                               MARGIN + y*(CELL_SIZE+MARGIN),
                               CELL_SIZE,CELL_SIZE)
            if val>=0:
                pygame.draw.rect(screen, colors[val], rect)
    font = pygame.font.SysFont(None,30)
    text = font.render(f"Score: {score}  Step: {step}", True, (255,255,255))
    screen.blit(text,(10,BOARD_SIZE*CELL_SIZE + 5))
    pygame.display.flip()

# --- 主程式 ---
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
actions = get_valid_actions()
dqn = DQN(BOARD_SIZE*BOARD_SIZE,len(actions)).to(device)
dqn.load_state_dict(torch.load(MODEL_PATH,map_location=device))
dqn.eval()

pygame.init()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("DQN Auto Play")
clock = pygame.time.Clock()

board = generate_board()
score = 0
step = 0
MAX_STEP = 50

while step<MAX_STEP:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    state = board.flatten()
    action_idx = select_action(dqn,state,actions)
    a,b = actions[action_idx]

    # 滑動交換動畫
    ay,ax = a
    by,bx = b
    ay_pix = MARGIN + ay*(CELL_SIZE+MARGIN)
    ax_pix = MARGIN + ax*(CELL_SIZE+MARGIN)
    by_pix = MARGIN + by*(CELL_SIZE+MARGIN)
    bx_pix = MARGIN + bx*(CELL_SIZE+MARGIN)

    steps_anim = 5
    for i in range(steps_anim+1):
        screen.fill((30,30,30))
        colors = [(255,50,50),(50,255,50),(50,50,255)]
        for y in range(BOARD_SIZE):
            for x in range(BOARD_SIZE):
                val = board[y,x]
                rect = pygame.Rect(MARGIN + x*(CELL_SIZE+MARGIN),
                                   MARGIN + y*(CELL_SIZE+MARGIN),
                                   CELL_SIZE,CELL_SIZE)
                if (y,x)==a:
                    rect.x = ax_pix + (bx_pix-ax_pix)*i/steps_anim
                    rect.y = ay_pix + (by_pix-ay_pix)*i/steps_anim
                elif (y,x)==b:
                    rect.x = bx_pix + (ax_pix-bx_pix)*i/steps_anim
                    rect.y = by_pix + (ay_pix-by_pix)*i/steps_anim
                pygame.draw.rect(screen, colors[val], rect)
        font = pygame.font.SysFont(None,30)
        text = font.render(f"Score: {score}  Step: {step}", True, (255,255,255))
        screen.blit(text,(10,BOARD_SIZE*CELL_SIZE + 5))
        pygame.display.flip()
        clock.tick(FPS)

    swap(board,a,b)
    matches = detect_matches(board)
    reward = np.sum(matches)*10
    score += reward

    while matches.any():
        # 消除動畫
        board[matches] = -1
        draw_board(screen,board,score,step)
        pygame.time.delay(100)
        board = apply_gravity(board)
        draw_board(screen,board,score,step)
        pygame.time.delay(100)
        matches = detect_matches(board)

    step+=1
    clock.tick(FPS)

pygame.time.delay(2000)
pygame.quit()
