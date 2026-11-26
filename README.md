# 軟體測試作業：符合指定格式的修正版

[作業六完整報告](hw6/REPORT.md) · [全部作業規定核對](REPORT.md)

以新的包裹分類與運費情境取代不符合行數／迴圈要求的舊例子。每份作業附輸入、預期值、實際結果、測試目標分析與最少案例數依據。

| 作業 | function 本體指令數 | 判斷／迴圈 | 最少案例與指定目標涵蓋率 |
| --- | ---: | --- | --- |
| [HW1 包裹分類](hw1/README.md) | 16 | if／for | Line：5 例，17/17 = 100%（工具實測） |
| [HW2 三角形分類](hw2/README.md) | 15 | if／for | Line：5 例，16/16 = 100%（路徑分析） |
| [HW3 健走集點](hw3/README.md) | 12 | if／for | Edge：1 例 13/13；可行 Edge-Pair：3 例 15/15；Path：3 例 3/3 |
| [HW4 購物車極值](hw4/README.md) | 16 | if／for | 有效極值／無效類別：8 例，10/10 = 100% |
| [HW5 會員折扣](hw5/README.md) | 12 | if／for | Predicate：2 例 2/2；Clause：2 例 4/4；Combinatorial：4 例 4/4 |
| [HW6 包裹運費](hw6/REPORT.md) | 16 | if／for | Mutation：2 例，16/16 = 100%；補充分類 2 例、組合 8 例 |

只有作業一展示測試工具 Line Coverage 與未測行號。其他作業以各自測試準則計算，不能把 pytest 的通過比例當作準則涵蓋率。HW3 不可行邊對的處理已於該報告明列。

## 安裝與重現

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -v
python -m pytest hw1 -v --cov=hw1.parcel --cov-report=term-missing
python tools/generate_mutants.py
python tools/collect_hw6_evidence.py
```

Windows 可用 `.venv\Scripts\python.exe` 取代 python。
實測 Python 3.9.6、pytest 8.4.2、pytest-cov 6.3.0、coverage.py 7.10.7；全專案 **56 項檢查通過**，其中 HW6 為 31 項。
[全部測試原始輸出](hw6/evidence/all_tests.txt)；各作業逐例比對報告在 [evidence](hw6/evidence/)。

最少案例數指每個測試目標需要的不同輸入數，與包含重複執行、變異檢查及設計檢查的 pytest 項目數不同。

舊版 PDF、Word、截圖與程式已保留於 [archive](archive/README.md)，僅供歷史參考；新版繳交內容以本頁連結的 Markdown 報告為準。
