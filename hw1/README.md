# 作業一：Python、pytest 與 Line Coverage

組別：＿＿＿　姓名：＿＿＿　學號：＿＿＿

## 測試工具與待測功能

以 Python 撰寫程式，pytest 用 `assert actual == expected` 自動比對結果，參數化測試為每個案例顯示 PASSED／FAILED。pytest-cov 整合 coverage.py，報表的 Stmts 為可執行行數、Miss 為未執行數、Cover 為百分比、Missing 為未測到的原始碼行號。使用 100% 門檻，漏測時指令會回傳非零狀態。
本次實測 Python 3.9.6、pytest 8.4.2、pytest-cov 6.3.0、coverage.py 7.10.7。

[包裹分類函式](parcel.py) `classify_batch(weights)` 接收整數重量清單，以 for 逐件累計總重量及重件數，以 if 判斷空批次、不合法重量、超重及重件。回傳字串：empty、invalid、overweight、heavy 或 standard。空批次優先回傳 empty；任何非正重量回傳 invalid；總重超過 20 回傳 overweight；否則有重量超過 5 的包裹回傳 heavy；其餘回傳 standard。輸入型別須是整數清單。

函式本體共 **16 行指令**，不計 def；coverage.py 加計函式定義行，共 17 行。空行與註解不湊行數。

## 每個測試案例

| 案例 | Input values | expected result | test program's result | criteria analysis（執行行號） |
| --- | --- | --- | --- | --- |
| T1 | `[]` | `empty` | `empty` | 2、3、4、5、6；空批次返回。 |
| T2 | `[0]` | `invalid` | `invalid` | 2、3、4、5、7、8、9；迴圈內拒絕重量。 |
| T3 | `[11,10]` | `overweight` | `overweight` | 2、3、4、5、7、8、10、11、12、13、14；兩件共 21 公斤。 |
| T4 | `[6]` | `heavy` | `heavy` | 2、3、4、5、7、8、10、11、12、13、15、16；未超總重但有重件。 |
| T5 | `[2,3]` | `standard` | `standard` | 2、3、4、5、7、8、10、11、13、15、17；一般包裹。 |

第 1 行在模組匯入時執行。五例聯集加上定義行涵蓋 1～17 行。
第 6、9、14、16、17 行是五個不同的 return，一次呼叫只會走到其中一個，因此至少需要 5 例。這五例達到下界，最少 **5 例，17/17 = 100%**。

## 工具指令與實際報告

```sh
python -m pytest hw1 -v -s --cov=hw1.parcel --cov-report=term-missing
```

[完整工具輸出](../hw6/evidence/hw1.txt) · [Coverage JSON](../hw6/evidence/hw1_coverage.json)

```text
Name            Stmts   Miss  Cover   Missing
hw1/parcel.py      17      0   100%
```

完整五例沒有未測行。以下刻意移除 T5，展示工具如何列出缺漏；這不是正式繳交的最小集合。

```sh
python -m pytest hw1 -v -k "not T5" --cov=hw1.parcel --cov-report=term-missing
```

```text
Name            Stmts   Miss  Cover   Missing
hw1/parcel.py      17      1    94%   17
FAIL Required test coverage of 100.0% not reached. Total coverage: 94.12%
```

[移除 T5 的真實工具報告](../hw6/evidence/hw1_missing.txt)。工具指出第 17 行 `return "standard"` 沒有測過，並以失敗狀態結束。只有作業一展示工具 Line Coverage；其餘作業使用各自準則分析。
