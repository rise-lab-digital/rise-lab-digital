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

[公式商品ページ（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B)

English: synthetic examples of typed CSV-to-JSON conversion, preserving string IDs and decimal strings. Invalid rows withhold all record output. No paid executable or hosted MCP service in this repository.
