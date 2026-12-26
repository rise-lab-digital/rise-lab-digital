# AIが作った報告書の数量が入れ替わる失敗を確認する方法

数字が元資料に全部登場することと、**正しい対象・条件に結び付いていること**は別です。AIに見積・議事録・在庫集計を作ってもらったとき、品目の名称と数量、通常価格と特別価格、期限と対象手続などの取り違えは、数字の一覧だけでは見逃す場合があります。

## 架空の2品目で比較する

| 独立した基準 | 正常な報告 | 取り違えた報告 |
|---|---|---|
| item-A: 12個 | 12個 | 15個 |
| item-B: 15個 | 15個 | 12個 |

どちらの報告にも12と15が一度ずつ登場します。数字集合・出現数の照合だけでは正常例と取り違え例を区別できません。項目IDごとに基準を独立管理して照合します。

## Python標準ライブラリだけで再現する

この例は架空データの比較であり、販売用コードではありません。入力の自動抽出・単位変換・複合条件・重複ID検証などを扱わない短い説明用例です。実行に外部サービスは不要です。

```python
from collections import Counter

source = {"item-A": "12個", "item-B": "15個"}
reports = {
    "normal": {"item-A": "12個", "item-B": "15個"},
    "swapped": {"item-A": "15個", "item-B": "12個"},
    "missing": {"item-A": "12個"},
    "extra": {"item-A": "12個", "item-B": "15個", "item-C": "8個"},
}

for label, report in reports.items():
    same_values = Counter(source.values()) == Counter(report.values())
    missing = sorted(source.keys() - report.keys())
    extra = sorted(report.keys() - source.keys())
    changed = sorted(k for k in source.keys() & report.keys()
                     if source[k] != report[k])
    print(label, same_values, missing, extra, changed)
```

Linux Python 3.12で実際に実行した結果：

```text
normal True [] [] []
swapped True [] [] ['item-A', 'item-B']
missing False ['item-B'] [] []
extra False [] ['item-C'] []
```

左からケース名、値だけの一致、欠落、余分、値変更です。swappedは値だけならTrueですが、項目ごとには2件変更されています。実業務では以下を別途確認します。

1. AIが報告を作る前に、承認済み資料から項目IDと単位/有効期間を含む値を独立して確定する。
2. AIが出した報告を、別経路で同じ項目IDに対応付ける。IDの誤対応・両側での欠落・既に誤った基準は点検が必要。
3. 数値表記、通貨・単位、丸め、対象期間の許容規則を先に定義する。この小例は文字列の完全一致のみ。
4. 欠落・余分・相違があれば原資料・実際の引用箇所まで戻って確認する。一致しても意味・事実・正式承認を保証しない。

## CSVからJSONに変換した後も、集計だけでは見つからない誤り（2026-12-26追加）

独立した架空元CSVを保持し、型指定でJSONへ変換してから、群別報告を元CSVと照合する手順を実行しました。例は工数（時間、小数4桁）、負数は訂正分です。

| 受付ID（文字列） | 班 | 工数 |
|---|---|---:|
| 000017 | north | 10.0500 |
| 000002 | north | -0.0500 |
| 000310 | south | 20.0000 |
| 000001 | south | 0.0000 |

報告は north 2件・10.0000、south 2件・20.0000、全体4件・30.0000です。型指定による正常変換では4行すべてのIDと小数文字列・日付が独立した標準ライブラリの確認結果に一致しました。そこから意図的にJSON側だけを変えて集計報告を作り、元CSVと照合しました。

| 架空ケース | 群別集計照合の実結果 | 元レコードとの完全一致 |
|---|---|---|
| 正常 | MATCH | 一致 |
| north/south入替（総計30.0000のまま） | REVIEW：群合計不一致2件 | 不一致 |
| 末尾の工数0行を欠落 | REVIEW：群件数・総件数不一致 | 不一致 |
| 同じnorthの2行を9.0500と0.9500に変更 | MATCH（相殺誤差） | 不一致 |
| ID 000017を17に変更 | MATCH（集計には影響なし） | 不一致 |

別の元CSVで日付を2026-02-30にした場合は型指定変換がREVIEWとなり、レコードを返しませんでした。Linux Python 3.12、架空入力、ローカルCLIの実行です。利用すべき確認は目的に応じて異なります。

- 先頭ゼロ・件数・型を保持したか：[無料ID保持チェック](../free/id-preservation-check/README.md) は指定1列の照合に使えます。全列を検証する機能ではありません。
- 群別件数・合計が一致したか：独立元CSVから再計算します。標準Pythonの `csv` と `decimal.Decimal` でも固定仕様なら確認できます。
- 同じ群内の相殺やID変更がないか：承認した対応表で、全行をID単位で比較してください。群別合計のMATCHのみでは不十分です。

この検証ではAIデータ整形ツールとAI集計結果照合ゲートの手動ファイル連携を利用しました。仕様に適合するかは[機械可読カタログ](../catalog.json)で確認できます。自動実行・購入承認・外部送信は行わず、実データでの効果・独立人間評価・工数削減は未測定です。

## 同じ4行で、ID保持・行単位・群別集計を分けて検査する（追加実行）

上の架空元CSVと正常または変更したJSONを使い、実際に3つのローカルCLIを実行しました。独立した対応表（受付ID→id、班→group、工数→hours、確認日→date）に従い、4項目がすべて文字列で余分な項目がない場合だけ比較用CSVを作り、元CSVは変更しません。行単位比較はIDをキーとした全列変更不可・追加削除・順序変更不可の条件です。

| ケース | 無料ID保持 | 行単位CSVゲート | 群別集計 |
|---|---|---|---|
| 正常 | MATCH | ALLOW | MATCH |
| 班入替 | MATCH | BLOCK | REVIEW |
| 群内の相殺誤差 | MATCH | BLOCK | MATCH |
| 0工数行欠落 | REVIEW | BLOCK | REVIEW |
| 000017→文字列17 | REVIEW | BLOCK | MATCH |
| 000017→数値17 | REVIEW | 変換前に拒否 | MATCH |
| 日付だけ変更 | MATCH | BLOCK | MATCH |
| 行を逆順に変更 | REVIEW | BLOCK | MATCH |
| ID重複 | REVIEW | INVALID | MATCH |
| 余分なJSON項目 | MATCH | 変換前に拒否 | MATCH |

Linux Python 3.12、実測10/10ケースが事前期待と一致。比較用CSVへの書き出し前に型と項目集合を検査したため、数値ID・余分な項目の拒否はCSVゲート自体の機能ではありません。ID以外は無料ID保持チェックの対象外です。上表は固定4項目・順序保持・許容変更ゼロの用途に限った実測です。丸めや日付表記の正規化、意図的な変更を伴う場合は、独立した許容条件を先に定める必要があります。

固定仕様だけなら、元CSVの行を文字列として読み込み、対応表で変換したJSONの行と厳密比較する標準Pythonでも十分です。反復するCSV変更検査には、[AI CSV変更ゲート（500円・買い切り）](https://rise-lab-digital.myshopify.com/products/ai-csv%E5%A4%89%E6%9B%B4%E3%82%B2%E3%83%BC%E3%83%88-ai%E3%81%8C%E4%BF%AE%E6%AD%A3%E3%81%97%E3%81%9Fcsv%E3%81%AE%E8%A8%B1%E5%8F%AF%E5%A4%96%E5%A4%89%E6%9B%B4%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF?utm_source=github&utm_medium=referral&utm_campaign=number_attribution) の仕様も比較してください。入出力制約は[機械可読カタログ](../catalog.json)にも掲載しています。群別照合・行照合を組み合わせても、正しい原資料の選定、業務上の意味、実際の承認を代替しません。全一致も確認候補に留め、外部送信や購入は行いません。実業務での時短、他OS、独立評価は未検証です。

## 既存の検査ツールとの使い分け

- [AI根拠チェッカー（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88) は文章の数字・日付・単位を元テキストに照合する補助ツールです。対応環境と制約を商品ページで確認してください。すべての項目対応や文脈上の事実の検証を保証しません。本ガイドの項目ID検査は現行販売品の機能だと主張していません。
- [AI引用根拠・照合ゲート（買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) は指定原文ID・版・引用位置などの構造化引用を照合します。意味の正確さや承認は別途確認が必要です。

この架空例や標準機能で足りる場合、購入は必要ありません。AIが利用する場合でも購入には人の承認または明示事前委任と予算が必要です。自動購入、実務での工数削減、他OS、個別AIクライアントの動作はこの例では検証していません。

English: Literal number membership is not entity-level attribution. These fictional exact-string comparisons show swapped, missing and extra declared item IDs. Verify the authoritative mapping independently; the example neither extracts fields nor grants approval.
