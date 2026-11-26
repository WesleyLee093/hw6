# 作業六：包裹批次運費的變異測試

組別：＿＿＿　姓名：＿＿＿　學號：＿＿＿

## 1. 被測試的 function 與規格

使用自訂的包裹運費情境，取代舊版 F(X,Y) 與課堂非負整數範例。
`shipping_fee(weights, express)` 接收正整數重量清單及布林急件旗標，回傳整數運費。
每件重量 1～5 公斤收 6 元，超過 5 公斤收 12 元；急件另加 20 元，一般另加 5 元。
至少三件折 4 元，最後最低收 0 元。清單可為空（仍收服務費）；負數、零、非整數及非布林旗標不在本題有效輸入契約內。
迴圈逐件計費與計數，並不修改輸入。if 分別判斷重量、急件與多件折扣。

[原始程式](shipping.py) 的函式本體有 **16 行可執行敘述**，不計 def、else、註解、空行。
以 AST 自動確認含有 for、if，而且每個敘述都有一個獨立變異版本。

```python
def shipping_fee(weights: list[int], express: bool) -> int:
    total = 0
    count = 0
    for weight in weights:
        if weight > 5:
            total += 12
        else:
            total += 6
        count += 1
    if express:
        total += 20
    else:
        total += 5
    discount = 0
    if count >= 3:
        discount = 4
    subtotal = total - discount
    fee = max(subtotal, 0)
    return fee
```

行號對照：

```text
 1 def shipping_fee(weights: list[int], express: bool) -> int:
 2     total = 0
 3     count = 0
 4     for weight in weights:
 5         if weight > 5:
 6             total += 12
 7         else:
 8             total += 6
 9         count += 1
10     if express:
11         total += 20
12     else:
13         total += 5
14     discount = 0
15     if count >= 3:
16         discount = 4
17     subtotal = total - discount
18     fee = max(subtotal, 0)
19     return fee
```

## 2. 最少測試案例與指定格式

測試目標是殺死下列明確定義的 16 個一階變異。每個變異均從原版只改一個敘述，並非在前一版繼續修改。
預期值依上面的費率規格手算並寫成常數，不用待測函式產生預期值。

### test case T1（測試案例）

1) **Input values**：`weights=[5, 6, 1], express=True`。
2) **expected result**：`40`（6 + 12 + 6 + 20 − 4 = 40）。
3) **test program's result**：原版實際回傳 `40`，pytest `assert actual == expected` 通過。
4) **criteria analysis**：下表逐一列出此輸入對各個變異的結果；KILLED 代表變異輸出與正確結果不同。

| 版本 | a) 突變的程式（修改的敘述） | b) 突變的程式執行後結果 | 工具比對 |
| --- | --- | ---: | --- |
| M01（L2） | `total = 0` → `total = 1` | 41 | KILLED |
| M02（L3） | `count = 0` → `count = 1` | 40 | 此案例未殺死 |
| M03（L4） | `for weight in weights:` → `for weight in weights[:-1]:` | 38 | KILLED |
| M04（L5） | `if weight > 5:` → `if weight >= 5:` | 46 | KILLED |
| M05（L6） | `total += 12` → `total += 13` | 41 | KILLED |
| M06（L8） | `total += 6` → `total += 7` | 42 | KILLED |
| M07（L9） | `count += 1` → `count += 0` | 44 | KILLED |
| M08（L10） | `if express:` → `if not express:` | 25 | KILLED |
| M09（L11） | `total += 20` → `total += 21` | 41 | KILLED |
| M10（L13） | `total += 5` → `total += 6` | 40 | 此案例未殺死 |
| M11（L14） | `discount = 0` → `discount = 1` | 40 | 此案例未殺死 |
| M12（L15） | `if count >= 3:` → `if count > 3:` | 44 | KILLED |
| M13（L16） | `discount = 4` → `discount = 5` | 39 | KILLED |
| M14（L17） | `subtotal = total - discount` → `subtotal = total + discount` | 48 | KILLED |
| M15（L18） | `fee = max(subtotal, 0)` → `fee = min(subtotal, 0)` | 0 | KILLED |
| M16（L19） | `return fee` → `return fee + 1` | 41 | KILLED |

### test case T2（測試案例）

1) **Input values**：`weights=[2, 6], express=False`。
2) **expected result**：`23`（6 + 12 + 5 − 0 = 23）。
3) **test program's result**：原版實際回傳 `23`，pytest `assert actual == expected` 通過。
4) **criteria analysis**：下表逐一列出此輸入對各個變異的結果；KILLED 代表變異輸出與正確結果不同。

| 版本 | a) 突變的程式（修改的敘述） | b) 突變的程式執行後結果 | 工具比對 |
| --- | --- | ---: | --- |
| M01（L2） | `total = 0` → `total = 1` | 24 | KILLED |
| M02（L3） | `count = 0` → `count = 1` | 19 | KILLED |
| M03（L4） | `for weight in weights:` → `for weight in weights[:-1]:` | 11 | KILLED |
| M04（L5） | `if weight > 5:` → `if weight >= 5:` | 23 | 此案例未殺死 |
| M05（L6） | `total += 12` → `total += 13` | 24 | KILLED |
| M06（L8） | `total += 6` → `total += 7` | 24 | KILLED |
| M07（L9） | `count += 1` → `count += 0` | 23 | 此案例未殺死 |
| M08（L10） | `if express:` → `if not express:` | 38 | KILLED |
| M09（L11） | `total += 20` → `total += 21` | 23 | 此案例未殺死 |
| M10（L13） | `total += 5` → `total += 6` | 24 | KILLED |
| M11（L14） | `discount = 0` → `discount = 1` | 22 | KILLED |
| M12（L15） | `if count >= 3:` → `if count > 3:` | 23 | 此案例未殺死 |
| M13（L16） | `discount = 4` → `discount = 5` | 23 | 此案例未殺死 |
| M14（L17） | `subtotal = total - discount` → `subtotal = total + discount` | 23 | 此案例未殺死 |
| M15（L18） | `fee = max(subtotal, 0)` → `fee = min(subtotal, 0)` | 0 | KILLED |
| M16（L19） | `return fee` → `return fee + 1` | 24 | KILLED |

## 3. 100% 涵蓋與最少性的證明

- 16 個變異全部可編譯執行，沒有以語法錯誤或例外冒充輸出差異。
- T1 與 T2 的殺死集合聯集為 M01～M16；每個變異至少有一個實際輸出不同的反例，所以此集合沒有等價變異。
- **Mutation score = 16 / (16 − 0) × 100% = 100%**，存活 0 個。
- M09 只改急件分支的 `total += 20`，必須 express=True 才能殺死；M10 只改一般分支的 `total += 5`，必須 express=False 才能殺死。同一次呼叫的旗標不可能同時真與假，故任何測試集合至少需要 **2 組不同輸入**。
- T1、T2 恰好達到此下界，因此最少為 **2 例**。不是把 16 次變異驗證或 32 格比較當成 16／32 組輸入。
- 100% 僅針對已列出的 16 個變異，不宣稱涵蓋所有可能的程式錯誤或所有變異運算子。

## 4. 測試工具展示與報告

Python 3.9 以上、pytest 8.4.2。pytest 的 assert 比對原版與手算預期值，並確認每個變異至少被一個案例偵測。
結構檢查會核對 16 個 AST 敘述、每個變異恰好一行不同，並防止將條件子敘述的修改重複計算。

```sh
python -m pytest hw6/test_mutation.py -v -s
python tools/generate_mutants.py
python tools/collect_hw6_evidence.py
```

[完整 pytest 實測報告](evidence/hw6.txt) · [32 格原版／變異實際輸出比對](evidence/mutation_results.txt) · [機器可讀 JSON](evidence/mutation_results.json)

本作業不以 Line Coverage 作為目標；只有作業一展示工具的行涵蓋率與遺漏行號。

## 5. 補充：新情境的 Input Domain Characterization

以下是額外的輸入領域練習，不混入上面的變異測試最小案例數。
領域限定每批同重量，以重量級距（1～5／>5，代表 5／6）、筆數（1～2／>=3，代表 1／3）、急件（False／True）三個獨立特性劃分。
這是限定子領域的代表值測試，不涵蓋空清單、混合重量或全部整數。
Categorization 使用 D1、D8，共 2 例涵蓋 6/6 個類別；每個特性有兩個互斥類別，所以至少 2 例。
Combinatorial 使用 D1～D8，共 8 例涵蓋 2×2×2=8/8 組合；一次只能命中一組，所以至少 8 例。

| 案例 | Input values | expected result | test program's result | criteria analysis（重量／筆數／急件） |
| --- | --- | ---: | ---: | --- |
| D1 | `[5], False` | 11 | 11 | 輕／少件／False |
| D2 | `[5], True` | 26 | 26 | 輕／少件／True |
| D3 | `[5, 5, 5], False` | 19 | 19 | 輕／多件／False |
| D4 | `[5, 5, 5], True` | 34 | 34 | 輕／多件／True |
| D5 | `[6], False` | 17 | 17 | 重／少件／False |
| D6 | `[6], True` | 32 | 32 | 重／少件／True |
| D7 | `[6, 6, 6], False` | 37 | 37 | 重／多件／False |
| D8 | `[6, 6, 6], True` | 52 | 52 | 重／多件／True |

```sh
python -m pytest hw6/test_input_domain.py -v -s
```

工具記錄包含於 [HW6 實測報告](evidence/hw6.txt)。共 31 項 pytest 檢查：變異部分 2 個原版案例、16 個變異驗證、2 個結構／最少性檢查；輸入領域部分 8 個組合案例、2 個分類案例、1 個設計檢查。
