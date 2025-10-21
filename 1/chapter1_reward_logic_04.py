"""
檔案名稱：chapter1_reward_logic_04.py
功能：定義得分規則與懲罰 (Reward System)
劇情比喻：
李哥制定了世界的獎懲之書。
AI 每一次移動，若成功造成三消，便得到回報；若徒勞無功，則失去能量。
結果示意：
交換方塊後，若形成三消，顯示得分；否則扣分。
"""

import pygame, random

pygame.init()
W, H = 480, 480
ROWS, COLS = 6, 6
CELL = W // COLS
COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("獎懲之書")

grid = [[random.choice(COLORS) for _ in range(COLS)] for _ in range(ROWS)]
font = pygame.font.SysFont(None, 36)
score = 0
selected = None

def is_adjacent(a,b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1]) == 1

def check_match():
    global score  # ✅ 提前宣告
    matches = []
    for r in range(ROWS):
        for c in range(COLS-2):
            if grid[r][c] == grid[r][c+1] == grid[r][c+2]:
                matches += [(r,c),(r,c+1),(r,c+2)]
    for c in range(COLS):
        for r in range(ROWS-2):
            if grid[r][c] == grid[r+1][c] == grid[r+2][c]:
                matches += [(r,c),(r+1,c),(r+2,c)]
    return set(matches)

def draw():
    for r in range(ROWS):
        for c in range(COLS):
            pygame.draw.rect(screen, grid[r][c], (c*CELL, r*CELL, CELL-2, CELL-2))
    score_text = font.render(f"Score: {score}", True, (255,255,255))
    screen.blit(score_text, (10,10))

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.MOUSEBUTTONDOWN:
            
            x, y = pygame.mouse.get_pos()
            r, c = y // CELL, x // CELL
            
            if selected and is_adjacent(selected, (r,c)):
                sr, sc = selected
                grid[sr][sc], grid[r][c] = grid[r][c], grid[sr][sc]
                matched = check_match()
                if matched:
                    score += len(matched)
                else:
                    score -= 1
                selected = None
            else:
                selected = (r,c)
    screen.fill((0,0,0))
    draw()
    pygame.display.flip()

pygame.quit()
