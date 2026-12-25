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

## 既存の検査ツールとの使い分け

- [AI根拠チェッカー（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88) は文章の数字・日付・単位を元テキストに照合する補助ツールです。対応環境と制約を商品ページで確認してください。すべての項目対応や文脈上の事実の検証を保証しません。本ガイドの項目ID検査は現行販売品の機能だと主張していません。
- [AI引用根拠・照合ゲート（500円・買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) は指定原文ID・版・引用位置などの構造化引用を照合します。意味の正確さや承認は別途確認が必要です。

この架空例や標準機能で足りる場合、購入は必要ありません。AIが利用する場合でも購入には人の承認または明示事前委任と予算が必要です。自動購入、実務での工数削減、他OS、個別AIクライアントの動作はこの例では検証していません。

English: Literal number membership is not entity-level attribution. These fictional exact-string comparisons show swapped, missing and extra declared item IDs. Verify the authoritative mapping independently; the example neither extracts fields nor grants approval.
