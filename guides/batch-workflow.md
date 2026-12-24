# AIエージェントのバッチ処理が途中で止まったとき：JSON分割・再開・結果復元
English summary: a practical, non-executing guide for preparing typed input, planning batches, recording work checkpoints and reconciling out-of-order results. The linked samples are actual standalone CLI demonstrations using fictional data, not an end-to-end integration or hosted API.

100件の資料をAIに処理してもらう途中で止まったとき、残りをどうやって再開するか。返答が順不同だったら、どの結果を採用するか。件数が合うだけでは、同じIDを二度処理したことや別のIDの欠落はわかりません。

## 1. 処理する前に正解の基準を独立管理する

- 期待するIDと依頼順序を保存する。先頭ゼロのあるIDは文字列として扱う。
- 入力の版、必要な列・型、許可済み操作、処理上限を決める。
- 失敗・未回答・重複があるときの保留条件を決める。外部送信や再試行の許可は別に記録する。

[型を指定してCSVからJSONへ変換する実行例](../examples/data-normalize/README.md) は、ID `0001` と小数 `125.00` がそのまま保持される例、日付などが不正なら全件保留する例です。

## 2. AIに渡す前に小分けを計画する

[バッチ分割の実行例](../examples/batch-planner/README.md) では、5件を連続グループを保ったまま2件、2件、1件に分けています。件数上限1に変更すると、そのグループを分けられないため全計画を保留します。

配列のバイト数は実際に送るAPI全体のサイズではありません。トークン見積もりや外部費用、送信先の許可は別途確認します。計画完了は送信承認ではありません。

## 3. 中断時は実施済み・未実施・不明を切り分ける

正常に受領した結果、エラー、送信したか不明な処理を区別し、入力版、期待IDと受領ID、状態を独立保存します。不明な操作は再試行しません。

[引き継ぎの実行例](../examples/handoff/README.md) では、架空の報告書の下書きは再開候補、社外送信は承認確認、最終確認は待機として区別します。資料ダイジェストが変わった例では再開候補が出ません。

## 4. 受領した結果を元の期待ID順で照合する

[バッチ結果復元の実行例](../examples/batch-restore/README.md) は、期待順A→B→Cに対してC→A→Bの順に受領する例です。Bが失敗した別例ではHOLDとなり、部分出力を採用しません。結果の中身の正確さは別の点検が必要です。

## どの工程だけ改善したいか

| 作業 | 無料確認例 | 買い切りの商品（必要な工程だけ） |
|---|---|---|
| CSVの型や先頭ゼロを保つ | [正常・異常](../examples/data-normalize/README.md) | [02 AIデータ整形ツール・980円](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B) |
| JSONの件数やバイト数で分割 | [計画・保留](../examples/batch-planner/README.md) | [04 AIバッチ分割プランナー・980円](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-04-ai%E3%83%90%E3%83%83%E3%83%81%E5%88%86%E5%89%B2%E3%83%97%E3%83%A9%E3%83%B3%E3%83%8A%E3%83%BC-json%E3%82%92%E4%BB%B6%E6%95%B0-%E3%82%B5%E3%82%A4%E3%82%BA%E4%B8%8A%E9%99%90%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E5%88%86%E5%89%B2) |
| 中断時の確認・再開候補を整理 | [正常・資料変更](../examples/handoff/README.md) | [01 AI作業引き継ぎツール・980円](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-01-ai%E4%BD%9C%E6%A5%AD%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%E3%83%84%E3%83%BC%E3%83%AB-%E4%B8%AD%E6%96%AD%E3%81%97%E3%81%9F%E4%BB%95%E4%BA%8B%E3%81%AE%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88-%E5%86%8D%E9%96%8B%E5%80%99%E8%A3%9C%E6%95%B4%E7%90%86) |
| 順不同・不足した結果を照合 | [READY・HOLD](../examples/batch-restore/README.md) | [05 AIバッチ結果復元ツール・980円](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-05-ai%E3%83%90%E3%83%83%E3%83%81%E7%B5%90%E6%9E%9C%E5%BE%A9%E5%85%83%E3%83%84%E3%83%BC%E3%83%AB-id%E3%81%A7%E7%85%A7%E5%90%88%E3%81%97%E5%85%83%E3%81%AE%E9%A0%86%E7%95%AA%E3%81%AB%E6%88%BB%E3%81%99) |

例は各ツールの個別実行結果で、四つが自動連携するパッケージではありません。入力の受け渡し・基準データ・依頼の正しさ・実行許可は利用者が管理する必要があります。すべて揃える必要はありません。無料サンプルは実行用本体ではありません。

AIは利用者、人または会社は導入者・購入承認者です。AIの購入は明示された委任と予算が必要であり、自動購入は未検証です。個別の環境・制約・価格（2026-12-24時点）はリンク先と[公開カタログ](../catalog.json)を確認してください。
