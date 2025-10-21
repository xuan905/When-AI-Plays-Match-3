"""
練功檔案2：正規化向量輸入

功能：
- 將棋盤顏色代碼矩陣轉為 0~1 範圍向量
- 模擬神經網路輸入前的預處理

結果示意：
原始矩陣：[0 1 3 2]
正規化後：[0.0 0.33 1.0 0.66]

劇情比喻：
李哥：「看世界不能只看顏色，要看比例。」
AI：「原來亮度不同，也能學到。」
"""

import numpy as np
import random

rows, cols = 6, 6
board = np.random.randint(0, 4, (rows, cols))
normalized = board / 3.0

print("原始棋盤：\n", board)
print("正規化結果：\n", normalized)
