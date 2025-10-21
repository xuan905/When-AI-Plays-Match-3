"""
練功檔案5：顯示最終結果與勝率

功能：
- 顯示玩家與 AI 分數
- Pygame 視覺化勝負
- 可選展示折線圖或文字

結果示意：
AI 與玩家分數顯示，勝負清楚

劇情比喻：
AI 與人類對決結束，勝負一目了然。
"""

import pygame
import random

pygame.init()
SCREEN = pygame.display.set_mode((400,200))
pygame.display.set_caption("PvP: End Game Result")

player_score = random.randint(30,60)
ai_score = random.randint(30,60)
winner = "AI" if ai_score>player_score else "Human"

print("Player Score:", player_score, "AI Score:", ai_score, "Winner:", winner)

font = pygame.font.SysFont(None, 40)
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    SCREEN.fill((50,50,50))
    text = font.render(f"Player: {player_score}  AI: {ai_score}  Winner: {winner}", True, (255,255,255))
    SCREEN.blit(text, (20,80))
    pygame.display.flip()

pygame.quit()
