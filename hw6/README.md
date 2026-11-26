# 作業六：包裹批次運費變異測試

[完整繳交報告與每例分析](REPORT.md) · [待測 function](shipping.py) · [測試程式](test_mutation.py) · [16 個變異](mutants/)

- 函式本體 16 行指令，含 if 與 for。
- 最少 2 組輸入殺死 16/16 個變異，Mutation score 100%。
- 每例列出 Input values、expected result、原版實際 result、突變敘述及突變實際結果。
- [pytest 比對報告](evidence/hw6.txt) 與 [32 格實測矩陣](evidence/mutation_results.txt) 可直接查看。
- 補充輸入領域練習：Categorization 最少 2 例，Combinatorial 最少 8 例，分別 100%。

```sh
python -m pip install -r requirements.txt
python -m pytest hw6 -v -s
python tools/generate_mutants.py
python tools/collect_hw6_evidence.py
```

以上指令均於專案根目錄執行。舊版 F(X,Y)、課程例子、PDF、Word 與截圖已移到 [歷史存檔](../archive/README.md)，不是本次新版繳交內容。
