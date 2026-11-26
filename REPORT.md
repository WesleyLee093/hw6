# 作業規定核對與測試結果

組別：＿＿＿　姓名：＿＿＿　學號：＿＿＿

## 各作業的 function 與測試目標

下表的指令數只計函式本體 AST 敘述，不計 def、else、註解、docstring 或空行。函式本體都至少 12 行，而且都含實際用途的判斷及迴圈。

| 作業 | function 本體指令數 | 判斷／迴圈 | 最少案例與指定目標涵蓋率 |
| --- | ---: | --- | --- |
| [HW1 包裹分類](hw1/README.md) | 16 | if／for | Line：5 例，17/17 = 100%（工具實測） |
| [HW2 三角形分類](hw2/README.md) | 15 | if／for | Line：5 例，16/16 = 100%（路徑分析） |
| [HW3 健走集點](hw3/README.md) | 12 | if／for | Edge：1 例 13/13；可行 Edge-Pair：3 例 15/15；Path：3 例 3/3 |
| [HW4 購物車極值](hw4/README.md) | 16 | if／for | 有效極值／無效類別：8 例，10/10 = 100% |
| [HW5 會員折扣](hw5/README.md) | 12 | if／for | Predicate：2 例 2/2；Clause：2 例 4/4；Combinatorial：4 例 4/4 |
| [HW6 包裹運費](hw6/REPORT.md) | 16 | if／for | Mutation：2 例，16/16 = 100%；補充分類 2 例、組合 8 例 |

## 規定對照

1. 每份作業說明 function 的輸入契約、輸出與運算規則，並連結原始碼。
2. 每個案例包含 Input values、expected result、test program's result、criteria analysis 四個欄位。
3. 每個測試目標皆提供涵蓋集合、分子／分母與最少性的下界證明。HW3 的不可行邊對明列排除原因，不能宣稱所有純圖論邊對都可被測到。
4. pytest 使用 assert 自動比對；例外案例以 pytest.raises 及訊息比對驗證。各作業的真實工具報告如下。
5. 只有 HW1 展示工具 Line Coverage：五例 17/17 = 100%，Miss=0；刻意移除 T5 時降為 94.12%，Missing=17。
6. HW6 每例另列變異敘述及變異輸出，並提供 16 個變異 × 2 組輸入的實測矩陣。最少兩例殺死全部 16 個變異。

| 作業 | 實際工具比對報告 |
| --- | --- |
| HW1 | [五例比對與行涵蓋率](hw6/evidence/hw1.txt)、[移除 T5 的漏測示範](hw6/evidence/hw1_missing.txt) |
| HW2 | [逐例結果](hw6/evidence/hw2.txt) |
| HW3 | [逐例結果](hw6/evidence/hw3.txt) |
| HW4 | [逐例結果](hw6/evidence/hw4.txt) |
| HW5 | [逐例結果](hw6/evidence/hw5.txt) |
| HW6 | [逐例與變異驗證](hw6/evidence/hw6.txt)、[預期／原版／變異矩陣](hw6/evidence/mutation_results.txt) |

工具環境：Python 3.9.6、pytest 8.4.2、pytest-cov 6.3.0、coverage.py 7.10.7。全套 56 項檢查通過。
重現方式見 [README](README.md)，原始 stdout、stderr 由 `tools/collect_hw6_evidence.py` 執行指令後保存，沒有將手寫 PASS 當成工具紀錄。
