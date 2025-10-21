"""
練功檔案4：記錄各組參數的分數與收斂情況

功能：
- 將不同參數結果儲存到 log
- 分析分數趨勢
- Pygame 可視化棋盤狀態

結果示意：
log顯示每組參數分數

劇情比喻：
李哥翻閱實驗筆記，分析哪組策略更強。
"""

import numpy as np

results = [
    {"lr":0.1,"gamma":0.9,"epsilon":0.1,"score":30},
    {"lr":0.2,"gamma":0.9,"epsilon":0.2,"score":35},
    {"lr":0.3,"gamma":0.95,"epsilon":0.1,"score":40}
]

for r in results:
    print(f"lr={r['lr']}, gamma={r['gamma']}, epsilon={r['epsilon']} -> Score={r['score']}")
