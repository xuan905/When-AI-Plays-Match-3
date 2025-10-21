"""
練功檔案3：AI 根據策略決定行動

功能：
- 模擬 AI 選擇交換動作
- 顯示 AI 行動選擇
- 打印建議移動方塊位置

結果示意：
AI 選擇最佳交換行動

劇情比喻：
AI 思考棋盤，做出最佳回應。
"""

import numpy as np
import random

BOARD_SIZE = 6
board = np.random.randint(1,5,(BOARD_SIZE,BOARD_SIZE))

# 模擬 AI 輸出行動 (隨機示範)
actions = ["Up","Down","Left","Right","Swap"]
chosen_action = random.choice(actions)
print("AI Decision:", chosen_action)
print("Board State:\n", board)
