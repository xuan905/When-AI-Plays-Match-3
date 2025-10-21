"""
練功檔案4：分析勝率、平均分數及策略效果

功能：
- 計算勝率、平均分數
- 比較不同 AI 策略效果
- 顯示統計資訊

結果示意：
AI_1 平均分數 32.4，勝率 40%
AI_2 平均分數 35.6，勝率 60%

劇情比喻：
李哥做數據分析，找出最優策略。
AI學會從數據判斷策略效果。
"""

import numpy as np

results = {"AI_1":[30,40,25,35,35],"AI_2":[35,32,40,30,40]}
avg_scores = {a:np.mean(s) for a,s in results.items()}
win_count = {"AI_1":0, "AI_2":0}

for i in range(len(results["AI_1"])):
    if results["AI_1"][i]>results["AI_2"][i]:
        win_count["AI_1"] +=1
    else:
        win_count["AI_2"] +=1

print("平均分數:", avg_scores)
print("勝場統計:", win_count)
