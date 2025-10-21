"""
練功檔案5：視覺化反饋強化

功能：
- 消除時閃爍特效。
- 分數跳動。
- 加入「動作回饋」概念。

結果示意：
AI亂玩時，有時格子閃爍，分數彈出提示。

劇情比喻：
李哥笑了：「AI雖笨，但開始有了『情緒反應』。」

學習重點：
視覺回饋與學習回報之間的連結。
"""

import pygame, random, time

pygame.init()
size = 60
cols, rows = 6, 6
colors = [(255,0,0),(0,255,0),(0,0,255),(255,255,0)]
screen = pygame.display.set_mode((cols*size, rows*size))
font = pygame.font.SysFont(None, 36)
board = [[random.choice(colors) for _ in range(cols)] for _ in range(rows)]
score = 0

def swap_random():
    a = (random.randint(0, cols-1), random.randint(0, rows-1))
    b = (random.randint(0, cols-1), random.randint(0, rows-1))
    board[a[1]][a[0]], board[b[1]][b[0]] = board[b[1]][b[0]], board[a[1]][a[0]]

def check_match():
    global score
    matched = []
    for y in range(rows):
        for x in range(cols-2):
            if board[y][x] == board[y][x+1] == board[y][x+2]:
                matched.append((x,y)); matched.append((x+1,y)); matched.append((x+2,y))
    if matched:
        score += 10
        for (x,y) in matched:
            pygame.draw.rect(screen, (255,255,255), (x*size, y*size, size-2, size-2))
        pygame.display.flip()
        time.sleep(0.2)
        for (x,y) in matched:
            board[y][x] = random.choice(colors)

clock = pygame.time.Clock()
running = True
while running:
    for e in pygame.event.get():
        if e.type == pygame.QUIT: running = False
    swap_random()
    check_match()
    for y in range(rows):
        for x in range(cols):
            pygame.draw.rect(screen, board[y][x], (x*size, y*size, size-2, size-2))
    screen.blit(font.render(f"Score: {score}", True, (255,255,255)), (10, 10))
    pygame.display.flip()
    clock.tick(5)
pygame.quit()
