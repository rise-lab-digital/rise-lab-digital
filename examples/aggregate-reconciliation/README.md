# AI集計結果照合ゲート — 総計が一致しても内訳が違う架空例

AIエージェントに集計を依頼する際、総計だけでなく独立保存した元表からグループごとの件数と合計を再計算するための実例です。掲載例は架空であり、以下は販売版1.0.0のCLIで2026-12-25に再実行・確認した入力と実際のJSON出力です。実行本体・顧客データは公開していません。

## 入力: 元CSV（信頼済み、独立保存）

```csv
item_id,department,quantity,comment
0001,north,12.50,fictional
0002,north,-2.50,fictional
0003,south,20.00,fictional
```

northは12.50と-2.50で10.00（2行）、southは20.00（1行）。総計は30.00。

### 正常な報告JSON

```json
{
  "scale": 2,
  "reported_groups": [
    {
      "group": "north",
      "row_count": 2,
      "total": "10"
    },
    {
      "group": "south",
      "row_count": 1,
      "total": "20"
    }
  ],
  "reported_grand": {
    "row_count": 3,
    "total": "30"
  }
}
```

### 誤りのある報告JSON（群合計を入れ替え）

```json
{
  "scale": 2,
  "reported_groups": [
    {
      "group": "north",
      "row_count": 2,
      "total": "20"
    },
    {
      "group": "south",
      "row_count": 1,
      "total": "10"
    }
  ],
  "reported_grand": {
    "row_count": 3,
    "total": "30"
  }
}
```

商品を利用する際のCLI例（展開した販売版の同梱サンプルで実行。購入前は上記の架空データで一般的な再計算を試せます）：

```sh
python3 aggregate_check.py --source-csv examples/source.csv --report-json examples/report_match.json --id-column item_id --group-column department --amount-column quantity
python3 aggregate_check.py --source-csv examples/source.csv --report-json examples/report_swapped.json --id-column item_id --group-column department --amount-column quantity
```

## 実出力

正常：終了コード0

```json
{"version":"1.0.0","status":"MATCH","approval_granted":false,"counts":{"source_rows":3,"source_groups":2,"reported_groups":2,"issues":0},"issues":[]}
```

誤り：終了コード1

```json
{"version":"1.0.0","status":"REVIEW","approval_granted":false,"counts":{"source_rows":3,"source_groups":2,"reported_groups":2,"issues":2},"issues":[{"code":"GROUP_SUM_MISMATCH","source_group_index":1,"reported_group_index":1},{"code":"GROUP_SUM_MISMATCH","source_group_index":2,"reported_group_index":2}]}
```

元値・ID・群名を結果に含めず、群が出現した順番の位置で差を返します（匿名化保証ではありません）。正しい元CSVと報告JSONを分離し、実行前に集計対象列・単位を確定する必要があります。

## 無料で独立検算する方法

上記の元CSVを `source.csv` として保存し、Pythonの標準ライブラリで下記の架空例の再計算も可能です。

```python
from collections import defaultdict
from decimal import Decimal
import csv

totals = defaultdict(lambda: Decimal("0"))
with open("source.csv", encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        totals[r["department"]] += Decimal(r["quantity"])
print(dict(totals))
```

再計算結果：north=10.00、south=20.00。単純なケースはこの方法で十分なことがあります。この短い例は汎用入力検証や結果JSONの照合を行う販売版の代替ではありません。

## 使い分けと制約

- IDや型は[無料ID保持チェック](../../free/id-preservation-check/README.md)や[AIデータ整形ツール](../data-normalize/README.md)で別に点検。
- 同一群内で2行の値が入れ替わるなど、件数・群合計が全て同じ変更は、この集計ゲート単独では検知できません。元データの真正性・明細・単位・計算定義は別確認が必要です。
- 上記の架空CLI例は2026年12月25日にPython 3.12.16/Linuxで実行確認。別途2026年12月26日、配信登録ファイル名・サイズ（21,144 bytes）と一致する保管販売版1.0.0の同梱自動試験31件が、Windows Server 2025・macOS 26.7.3 (arm64)・Ubuntu 26.04の各クラウド環境（Python 3.12）で合格。購入者が実際に受領したZIPのSHA-256は未確認です。物理端末（Windows 11等）・GUI・個別AIアプリ・実決済・購入配信・独立した利用者評価は未確認。CLIのみ、MCP・API・外部送信・正式承認・自動購入機能なし。人や法人が購入を承認するか、明示的な事前委任と予算のあるAIに限り購入を判断します。

[公式商品ページ（500円・買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E9%9B%86%E8%A8%88%E7%B5%90%E6%9E%9C%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-csv%E3%81%AE%E5%86%85%E8%A8%B3-%E4%BB%B6%E6%95%B0-%E5%90%88%E8%A8%88%E3%81%AE%E8%AA%A4%E3%82%8A%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF?utm_source=github&utm_medium=referral&utm_campaign=ai_verification&utm_content=aggregate_mismatch)

English: Compare independently stored source CSV group counts and decimal sums with an AI report. The sample shows an identical grand total with swapped group totals. Local CLI only. The check does not verify row-level attribution, source truth, permission, or automatic purchase.
