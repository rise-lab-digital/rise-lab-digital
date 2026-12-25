# AIエージェントのデータ検査：HTTP 200と検査合格を分ける

AIがCSVをJSONへ変換したあと、通信が成功していてもデータが正しいとは限りません。検査結果の状態を別に読み取る必要があります。

## 架空例：商品IDの先頭ゼロ

```csv
商品ID,個数
0001,1
0002,2
```

正しいID保持の例：
```json
[{"item_id":"0001","quantity":1},{"item_id":"0002","quantity":2}]
```

要確認の例（1件目が数字になった）：
```json
[{"item_id":1,"quantity":1},{"item_id":"0002","quantity":2}]
```

同じ独立無料ID検査ロジックを使った非公開のローカルHTTP試作では、両方がHTTP 200でした。正常例は `status: MATCH`、数値化の例は `status: REVIEW` と `JSON_ID_NOT_STRING` を返しました。どちらも `approval_granted: false` です。架空入力のみの実行結果で、外部から呼べる公開APIは現在ありません。

## AIが結果を扱う順番

1. 通信またはCLIの実行結果を確認する。
2. JSONを所定の仕様で検証する。欠落・未知の状態・入力エラーは成功として扱わない。
3. `REVIEW` は該当箇所を確認してから修正・再検査する。失敗を解消するために繰り返し外部APIを呼び続けない。
4. `MATCH` でも確認したのは指定1列のIDの型・順序・重複・件数だけ。数量や価格、利用者の承認は別途確認する。

## 追加契約なしで評価する

- [独立無料CLIと実行方法](../free/id-preservation-check/README.md)
- [CLI入出力仕様と制約](../free/id-preservation-check/tool.json)
- [構造化結果のスキーマ](../free/id-preservation-check/output.schema.json)
- [架空20検証ケース](../free/id-preservation-check/cases.jsonl)

無料CLIでは `0=MATCH`、`1=REVIEW`、`2=INVALID_INPUT`。ローカルファイルへの明示的な許可が必要です。変換機能や外部送信、購入・操作承認を行うツールではありません。

人や法人が導入を承認すること、AIが検査を実行すること、AIが明示的に委任された予算内で購入することは別の権限です。この例は購入・外部APIへの送信を一切必要としません。
