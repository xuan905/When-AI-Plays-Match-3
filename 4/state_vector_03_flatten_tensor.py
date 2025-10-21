"""
練功檔案3：將2D棋盤轉為1D向量

功能：
- 將棋盤矩陣攤平成一維向量
- 模擬神經網路輸入層格式

結果示意：
6x6 棋盤 → 長度 36 的向量

劇情比喻：
AI開始「壓縮記憶」。
李哥：「要學得多，也要記得巧妙儲存。」
"""

import numpy as np

rows, cols = 6, 6
board = np.random.randint(0, 4, (rows, cols))
flattened = board.flatten()

print("2D棋盤：\n", board)
print("攤平成1D向量：\n", flattened)
