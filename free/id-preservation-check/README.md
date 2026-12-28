# CSV→JSON ID保持チェック / ID preservation check (free)

CSV→JSONの変換後に、指定した1つのID列が文字列のまま、順序も含めて原文と一致しているか点検する無料のローカルCLIです。例: 商品ID `0001` が数値 `1` に変化していないか。販売用の実行コードを抜き出したものではなく、独立して作成した限定ツールです。

## すぐ試す（架空データ）

Python 3.10以上想定、追加ライブラリ不要。[無料CLI v1.0.0の正式リリース](https://github.com/rise-lab-digital/rise-lab-digital/releases/tag/id-preservation-check-v1.0.0) から取得できます。コードを確認してから、同じフォルダで実行します。

```sh
python3 check_ids.py --demo match
python3 check_ids.py --demo review
```

実測結果（Linux Python 3.12）:

```json
{"version":"1.0.0","status":"MATCH","csv_rows":2,"json_rows":2,"issues":[],"approval_granted":false}
```

```json
{"version":"1.0.0","status":"REVIEW","csv_rows":2,"json_rows":2,"issues":[{"code":"JSON_ID_NOT_STRING","side":"json","row":1},{"code":"ID_CHANGED_OR_REORDERED","side":"both","row":2}],"approval_granted":false}
```

## ファイル指定をそのまま試す（架空3行）

内蔵デモではなく、同じ[入力CSV](examples/ids.csv)から変換した[正常JSON](examples/converted_match.json)と[数値化・順序変更の負例JSON](examples/converted_review.json)を使い、AIが実際にファイルを渡す手順を試せます。`check_ids.py`と`examples/`を同じフォルダに取得してから実行してください。

```sh
python3 check_ids.py --csv examples/ids.csv --json examples/converted_match.json --csv-column item_id --json-field id
python3 check_ids.py --csv examples/ids.csv --json examples/converted_review.json --csv-column item_id --json-field id
```

Linux Python 3.12で正常例はMATCH・終了コード0、負例はREVIEW・終了コード1（1行目ID数値化、2・3行目のID不一致または順序変更）。両出力は公開のJSON Schemaに適合しました。数量列は検査対象外、結果は承認ではありません。ファイルは架空データです。

## 自分のファイルを照合する

```sh
python3 check_ids.py --csv before.csv --json after.json --csv-column 商品ID --json-field item_id
```

CSVはヘッダーありUTF-8（BOM可）、JSONはオブジェクトの単一配列。どちらも最大128 KiB、データ行最大200、CSV最大40列、ID最大128文字。IDは空ではなく、一意で順序も維持される用途を想定。重複や行の並び替えが意図的な場合はREVIEWになります。ID値やファイル名は結果に出しません（ただし利用者のAI実行環境等が入力・引数を処理する点に注意）。入力のファイルは変更しません。通信・データ送信・購入や承認を行う機能はありません。

- 終了コード0: MATCH（指定1列の検査条件と一致）
- 終了コード1: REVIEW（要確認）
- 終了コード2: INVALID_INPUT（入力エラー）
- MATCHは変換全体の正しさ・安全性・正式承認を意味しません。ID以外の型・値の変化、事実、金額、Unicode正規化、機密情報は評価しません。
- 動作検証：2026-12-26の[クラウド自動検証](https://github.com/rise-lab-digital/rise-lab-digital/actions/runs/51894286843)では、UbuntuおよびWindowsの回帰試験・架空ケース評価が成功。macOSジョブは取消（未確認）。物理PC・個別AIアプリは未検証。無料CLIのみの結果であり、有料商品の動作や購入・配信を保証しません。ローカルCLIのみ。MCPレジストリ掲載・ホストAPIなし。
- [機械可読仕様](tool.json) / [出力JSON Schema](output.schema.json)
- テスト: `python3 -m unittest -v`（29件実測合格）。利用者の環境でも再実行できます。

### 上限に達したら / Input limits

| 結果の `error` | 意味 | 次の操作 |
| --- | --- | --- |
| `INPUT_TOO_LARGE` | CSVまたはJSONが128 KiBを超えた | 検査未実施として保留し、必要な範囲の抽出や独立した全件照合を検討する |
| `TOO_MANY_ROWS` | CSVまたはJSONのデータ行が200行を超えた | 検査未実施として保留し、全レコードを漏れなく照合できる方法を選ぶ |

どちらも `INVALID_INPUT`（終了コード2、`approval_granted: false`）で、問題がないという意味ではありません。2026-12-28、公開v1.0.0コードのLinuxローカル架空テストでは、200行・128 KiBちょうどの正常例はMATCH、201行・128 KiB超過は上記のエラーで停止しました。サイズだけを削る・分割して一部の結果を全件合格扱いすることは避けてください。

変換自体や複数列・型の指定が必要なら、末尾の[有料ツールとの使い分け](#より広い型指定変換が必要な場合)も確認できます。各有料品は独立したツールで、この無料IDチェッカーの上限解除版とは限りません。対応範囲・サイズ・条件を確認し、無料手段で足りれば購入不要です。購入や自動実行を許可する通知ではありません。

## AIエージェントから呼び出す（Python標準ライブラリのみ）

非0の終了コード1は検査上のREVIEWであり、CLIの失敗とは区別します。実行前にスクリプトと入力経路を確認し、任意の外部コマンドや未承認ファイルを渡さないでください。以下は架空デモ用の最小ラッパーで、5秒で打ち切り、終了コードとJSON判定の整合を確認します。全JSON Schema検証の代わりではありません。結果を正式承認に変えたり、自動で外部送信したりしません。

```python
import json
import subprocess
import sys

# Trusted, reviewed script and fictional fixtures; run from its own directory.
def run_check(args):
    cmd = [sys.executable, "check_ids.py", *args]
    try:
        p = subprocess.run(cmd, capture_output=True, text=True,
                           encoding="utf-8", timeout=5, check=False)
        output = json.loads(p.stdout)
        expected = {0: "MATCH", 1: "REVIEW", 2: "INVALID_INPUT"}
        if (not isinstance(output, dict)
            or expected.get(p.returncode) != output.get("status")
            or output.get("status") not in expected.values()
            or output.get("approval_granted") is not False):
            return "UNVERIFIED"
        return output["status"]
    except (OSError, UnicodeError, subprocess.TimeoutExpired, ValueError):
        return "UNVERIFIED"

print(run_check(["--demo", "match"]))   # MATCH
print(run_check(["--demo", "review"]))  # REVIEW
```

Linux Python 3.12.16・公開コードと同じGit blobで実測：正常MATCH、異常REVIEW、引数不足INVALID_INPUT、無効なデモ指定UNVERIFIED。エラー時は自動再試行や操作をせず確認へ進めます。上記ラッパー自体は他OS・個別AIクライアント未検証です。`MATCH` は承認ではなく、指定IDのみの照合結果です。

## 20件の架空ケースで再現評価する / Reproducible fixture evaluation

[ケースJSONL](cases.jsonl) と [評価スクリプト](run_evaluation.py) を同じフォルダに保存し、内容を確認して次を実行します。

```sh
python3 run_evaluation.py
```

公開CLI v1.0.0 に対して、先頭ゼロ、数値へのキャスト、順序、重複、欠落、空値、大文字小文字、前後空白・全角半角などを含む20件を、個別の一時ファイルで実行します。Linux Python 3.12で期待結果（MATCH 5件、REVIEW 15件）、指摘コードの集合、終了コードが20/20件一致。評価コマンドは全件一致で0、不一致で1、フィクスチャ不正で2を返します。期待結果を1件変更する負例では終了1・不一致1件を確認済み。別途20件とも公開の出力JSON Schemaに適合することを検証しました。

JSONLの `id`, `csv_text`, `candidate_json`, `csv_column`, `json_field`, `expected_status`, `expected_issue_codes` を参照できるため、AIも自分の変換結果を点検する前に、固定の期待値と検査の振る舞いを評価できます。検査用のデータは架空で、既存の無料サンプル利用条件と同じです。有料版のコードや実データは含みません。独立したAI・人間による評価ではなく、他の項目や変換全体の正しさは保証しません。外部送信・購入・承認を行いません。

English: 20 synthetic, pre-labeled local fixtures for the free checker; 5 MATCH and 15 REVIEW, all expected states, issue-code sets and exit codes matched on Linux Python 3.12. Not an independent benchmark, approval or general correctness guarantee.

## 利用条件

この独立した無料CLIは個人・業務で無償実行・評価できます。販売用商品のコード・配信ファイル・ライセンスは含みません。本サンプルの権利はRISE LAB Digitalに留保され、再販売・再配布・改変配布の追加許諾を付与するものではありません（GitHubの利用規約に基づく利用を妨げません）。現場のデータ管理・承認は利用者が行ってください。

## より広い型指定変換が必要な場合

無料版は**既存の変換結果を1項目だけ照合**し、変換自体はしません。複数列の対応表、整数・小数・日付・真偽値等の型付き変換とレコード出力が必要なら、独立した有料製品の仕様を比較できます。

- [AIデータ整形ツール（買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B?utm_source=github&utm_medium=referral&utm_campaign=free_id_check) — 現行版と対応環境・制約を購入前にご確認ください。無料版だけで足りる場合は購入不要です。
- [有料版の実行済み架空例](../../examples/data-normalize/README.md)
- [AI出力後チェック4点セット](https://rise-lab-digital.myshopify.com/products/ai%E5%87%BA%E5%8A%9B%E5%BE%8C%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF4%E7%82%B9%E3%82%BB%E3%83%83%E3%83%88-%E8%AD%B0%E4%BA%8B%E9%8C%B2-csv%E5%A4%89%E6%9B%B4-%E5%BC%95%E7%94%A8-%E7%B4%8D%E5%93%81zip%E7%85%A7%E5%90%88?utm_source=github&utm_medium=referral&utm_campaign=free_id_check) — 変換後の報告文・CSVの許可外変更・引用・納品ZIPなど、別種類の検査も必要な場合の選択肢。ID保持専用の上限解除版や統合MCPではありません。

AIが利用者になる場合でも、購入には人の承認または明示的な事前委任と予算が必要です。自動購入は未検証です。

English: Free independent read-only CLI to check whether a single unique ID field was preserved exactly as an ordered sequence of strings after CSV-to-JSON conversion. No network operations, paid code, conversion, purchase or approval functions. See tool.json, output.schema.json and test_check_ids.py. No external dependencies; Linux and Windows cloud regression and fixture tests passed on 2026-12-26 (see linked workflow). macOS was cancelled; physical PCs and individual AI clients remain unverified.
