"""Regenerate real test logs, all mutation comparisons and the submission report."""
from pathlib import Path
import ast
import json
import subprocess
import shlex
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from hw6.shipping import shipping_fee
from hw6.cases import MUTATION_CASES, DOMAIN_CASES
from hw6.test_mutation import MANIFEST, load_mutant
OUT = ROOT / 'hw6/evidence'
OUT.mkdir(exist_ok=True)

def run(name, args, code=0):
    cmd = [sys.executable, '-m', 'pytest', *args]
    result = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    (OUT / (name+'.txt')).write_text('$ python -m pytest '+shlex.join(args)+'\n\n'+result.stdout+result.stderr)
    assert result.returncode == code, result.stdout+result.stderr

for i in range(1,7):
    args = [f'hw{i}', '-v', '-s']
    if i == 1:
        args += ['--cov=hw1.parcel', '--cov-report=term-missing', '--cov-report=json:hw6/evidence/hw1_coverage.json']
    run(f'hw{i}', args)
run('hw1_missing', ['hw1','-v','-k','not T5','--cov=hw1.parcel','--cov-report=term-missing'], 1)
run('all_tests', ['-q'])
rows=[]
for record in MANIFEST:
    for ident, weights, express, expected in MUTATION_CASES:
        actual=shipping_fee(weights,express)
        changed=load_mutant(record['id'])(weights,express)
        assert actual == expected
        rows.append(dict(**record, case=ident, weights=weights, express=express,
                         expected=expected, actual=actual, mutated=changed, killed=changed!=expected))
assert all(any(r['id']==m['id'] and r['killed'] for r in rows) for m in MANIFEST)
(OUT/'mutation_results.json').write_text(json.dumps(rows,indent=2)+'\n')
lines=['ID | Case | Input | Expected | Original | Mutant | Killed']
for r in rows:
    lines.append(f"{r['id']} | {r['case']} | {r['weights']}, {r['express']} | {r['expected']} | {r['actual']} | {r['mutated']} | {r['killed']}")
lines.append('Generated=16; Valid=16; Killed=16; Survived=0; Equivalent=0; Mutation score=100%')
(OUT/'mutation_results.txt').write_text('\n'.join(lines)+'\n')
source=(ROOT/'hw6/shipping.py').read_text()
report='''# 作業六：包裹批次運費的變異測試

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
'''+source+'''```

行號對照：

```text
'''+ '\n'.join(f'{i:2} {line}' for i,line in enumerate(source.splitlines(),1))+'''
```

## 2. 最少測試案例與指定格式

測試目標是殺死下列明確定義的 16 個一階變異。每個變異均從原版只改一個敘述，並非在前一版繼續修改。
預期值依上面的費率規格手算並寫成常數，不用待測函式產生預期值。

'''
for ident, weights, express, expected in MUTATION_CASES:
    actual=shipping_fee(weights,express)
    explanation='6 + 12 + 6 + 20 − 4 = 40' if ident=='T1' else '6 + 12 + 5 − 0 = 23'
    report+=f'''### test case {ident}（測試案例）

1) **Input values**：`weights={weights}, express={express}`。
2) **expected result**：`{expected}`（{explanation}）。
3) **test program's result**：原版實際回傳 `{actual}`，pytest `assert actual == expected` 通過。
4) **criteria analysis**：下表逐一列出此輸入對各個變異的結果；KILLED 代表變異輸出與正確結果不同。

| 版本 | a) 突變的程式（修改的敘述） | b) 突變的程式執行後結果 | 工具比對 |
| --- | --- | ---: | --- |
'''
    for row in [r for r in rows if r['case']==ident]:
        report+=f"| {row['id']}（L{row['line']}） | `{row['before']}` → `{row['after']}` | {row['mutated']} | {'KILLED' if row['killed'] else '此案例未殺死'} |\n"
    report+='\n'
report+='''## 3. 100% 涵蓋與最少性的證明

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
'''
for ident,w,e,expected in DOMAIN_CASES:
    actual=shipping_fee(w,e); assert actual==expected
    report+=f"| {ident} | `{w}, {e}` | {expected} | {actual} | {'重' if w[0]>5 else '輕'}／{'多件' if len(w)>=3 else '少件'}／{e} |\n"
report+='''
```sh
python -m pytest hw6/test_input_domain.py -v -s
```

工具記錄包含於 [HW6 實測報告](evidence/hw6.txt)。共 31 項 pytest 檢查：變異部分 2 個原版案例、16 個變異驗證、2 個結構／最少性檢查；輸入領域部分 8 個組合案例、2 個分類案例、1 個設計檢查。
'''
(ROOT/'hw6/REPORT.md').write_text(report)
print('Saved actual logs, mutation matrix and hw6/REPORT.md.')
