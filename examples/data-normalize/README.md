# AIデータ整形ツール — 購入前に確認できる架空例

CSVの先頭ゼロ付きID、金額の小数表現、日付、真偽値を明示した型でJSONに整形する使い方です。以下は架空データをローカルCLI v0.1.0で実行した結果です。実行用ソースやZIPは含みません。

## 正常例

```csv
商品ID,個数,単価,確認日,確認済
0001,2,125.00,2026-12-24,true
0002,3,85.50,2026-12-24,
```

対応表（各フィールドの source, target, type, required, trim 等を指定します）:

```json
{"fields":[{"source":"商品ID","target":"item_id","type":"string","required":true,"trim":false},{"source":"個数","target":"quantity","type":"integer","required":true,"trim":true},{"source":"単価","target":"unit_price","type":"decimal","required":true,"trim":false},{"source":"確認日","target":"checked_on","type":"date","required":true,"trim":false},{"source":"確認済","target":"checked","type":"boolean","required":false,"trim":false}],"allow_extra_columns":false}
```

実行結果（値を含める設定）:

```json
{"version":"0.1.0","status":"READY","rows_checked":2,"mapped_columns":5,"issue_count":0,"issues":[],"issues_truncated":false,"records_included":true,"records":[{"item_id":"0001","quantity":2,"unit_price":"125.00","checked_on":"2026-12-24","checked":true},{"item_id":"0002","quantity":3,"unit_price":"85.50","checked_on":"2026-12-24","checked":null}]}
```

## 例外あり（2行目の個数・日付・真偽値が不正）

```csv
商品ID,個数,単価,確認日,確認済
0001,2,125.00,2026-12-24,true
0002,03,85.50,2026-02-30,YES
```

実行結果:

```json
{"version":"0.1.0","status":"REVIEW","rows_checked":2,"mapped_columns":5,"issue_count":3,"issues":[{"code":"INVALID_INTEGER","row":2,"field_index":2},{"code":"INVALID_DATE","row":2,"field_index":4},{"code":"INVALID_BOOLEAN","row":2,"field_index":5}],"issues_truncated":false,"records_included":false}
```

正常例では先頭ゼロと小数文字列を保持し、任意の空値をnullにします。異常例は全件出力を保留。用途に合う型や対応表は別途設定してください。CSV/JSONの変換であって、値の事実性・安全性・法的承認を保証しません。ローカルMCP/CLI。本体に含まれる説明の対応環境・制約を参照。AIが使う場合も購入は人の承認または明示された委任・予算が必要です。

## 購入・導入前に手元で試す（無料） / Try before purchase

上の正常例を `before.csv` と `normal.json`（実行結果の `records` 配列のみ）として保存すると、独立した[無料ID保持チェック](../../free/id-preservation-check/README.md)で、変換後のID型・値・順序・件数を点検できます。

```sh
python check_ids.py --csv before.csv --json normal.json --csv-column 商品ID --json-field item_id
```

Python 3.12 / Linuxで実行：両行が文字列IDなら `MATCH` / 終了コード0。1行目の `"item_id":"0001"` を `"item_id":1` にした架空負例では `REVIEW` / 終了コード1、指摘 `JSON_ID_NOT_STRING`（行1）でした。結果はJSON。無料CLIは一意の単一ID列に限定し、データ整形機能そのもの・他の列の正しさ・安全性・購入承認は含みません。ネットワーク・追加API契約不要。



## 型検査に通る列の取り違え（架空4行・実測）

「実績」と「予定」の同じ型の列がある場合、型を明示しても間違った列を指定すれば、型検査は成功してしまいます。AIが作成した対応表は、業務上の列選択が正しいかを独立に確認してください。

| 架空ID | 実績案件 | 予定案件 | 実績時間 | 予定時間 |
|---|---|---|---:|---:|
| 0001 | A | B | 1.25 | 2.75 |
| 0002 | A | B | 2.75 | 1.25 |
| 0003 | B | A | 3.00 | 3.00 |
| 0004 | B | A | 5.00 | 5.00 |

実販売版のCLIでIDを文字列、案件を文字列、時間を小数文字列に指定。続けて独立した無料ID保持CLIで照合しました。Linux Python 3.12、架空データ、出力Schema適合を確認した実測です。

| 列対応 | 整形CLI | 無料ID確認 | 独立元表の行ごとの突合 |
|---|---|---|---|
| 実績案件＋実績時間 | READY | MATCH | 差0行 |
| 予定案件＋実績時間 | READY | MATCH | 差4行 |
| 実績案件＋予定時間 | READY | MATCH | 差2行 |

全ケースでIDと合計時間12.00は一致。2番目は案件別集計がA=8.00、B=4.00（実績A=4.00、B=8.00）に入れ替わり、3番目は案件別合計まで一致しても明細2行が異なりました。

**確認の順序:** 元表を独立保存→列対応を先に確定→型・IDを照合→必要に応じ案件別集計を再計算→明細の正しさも別に照合。案件別集計はPython標準の `Decimal` やSQLでも可能です。[対象IDごとの値照合の架空例](../../guides/number-attribution.md)も参照してください。整形ツール・無料ID検査は用途の正しさ、明細金額や合計、実行・購入の承認を検証する機能ではありません。実務の短縮時間や独立したAI/人間の評価は未測定です。


[公式商品ページ（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B)

English: synthetic examples of typed CSV-to-JSON conversion, preserving string IDs and decimal strings. Invalid rows withhold all record output. No paid executable or hosted MCP service in this repository.
