"""
檔案名稱：chapter1_random_play_05.py
功能：讓AI隨機遊玩棋盤（Baseline）
劇情比喻：
AI誕生後的第一場混亂試煉。
它胡亂移動、失誤連連，但每一步都是覺醒的起點。
結果示意：
AI自動隨機交換方塊，隨機得分變化，顯示即時畫面。
"""

import pygame, random, time

pygame.init()
W, H = 480, 480
ROWS, COLS = 6, 6
CELL = W // COLS
COLORS = [(255,0,0),(0,255,0),(0,0,255),(255,255,0),(255,0,255)]

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("AI隨機試煉")
font = pygame.font.SysFont(None, 36)

grid = [[random.choice(COLORS) for _ in range(COLS)] for _ in range(ROWS)]
score = 0

def check_match():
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
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10,10))

running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False

    r1, c1 = random.randint(0, ROWS-1), random.randint(0, COLS-1)
    r2, c2 = r1 + random.choice([0,1,-1,0]), c1 + random.choice([0,0,1,-1])
    if 0 <= r2 < ROWS and 0 <= c2 < COLS:
        grid[r1][c1], grid[r2][c2] = grid[r2][c2], grid[r1][c1]
        matched = check_match()
        if matched:
            score += len(matched)
        else:
            score -= 1

    screen.fill((0,0,0))
    draw()
    pygame.display.flip()
    time.sleep(0.2)

pygame.quit()
