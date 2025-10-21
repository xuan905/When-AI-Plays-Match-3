"""
練功檔案5：繪製比賽結果曲線、比較不同模型表現

功能：
- 使用 matplotlib 繪製勝率與分數曲線
- 對比多個 AI 模型策略
- Pygame 可選視覺化棋盤

結果示意：
折線圖顯示多場比賽各 AI 分數變化

劇情比喻：
AI策略表現圖像化，直觀看到智慧差距。
李哥：「誰的策略更優秀，一目了然。」
"""

import matplotlib.pyplot as plt

results = {"AI_1":[30,40,25,35,35],"AI_2":[35,32,40,30,40]}
matches = list(range(1,len(results["AI_1"])+1))

for agent,scores in results.items():
    plt.plot(matches,scores,label=agent)
plt.xlabel("Match")
plt.ylabel("Score")
plt.title("AI Strategy Performance")
plt.legend()
plt.show()
