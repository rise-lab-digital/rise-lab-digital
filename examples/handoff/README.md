# AI作業の引き継ぎ：架空の報告書作成例 / AI work handoff

実際の販売版 v0.1.0 のローカルCLIで、下記の架空のJSONを実行した結果です。プログラム本体は含みません。

1. [state.json](state.json) → [checkpoint_result.json](checkpoint_result.json)：取得済み資料、未完了工程、依存関係をチェックポイント化。
2. [resume_input.json](resume_input.json) → [resume_result.json](resume_result.json)：下書き作成を候補、社外送信を承認確認、最終確認を待機に分類。
3. [changed_input.json](changed_input.json) → [changed_result.json](changed_result.json)：資料ダイジェストの変更を検知し、再開候補を出さない。

チェックポイントのダイジェストは別途信頼できる場所に保存する想定です。入力された成果物メタデータの比較であり、実資料の真正性、作業の完了、権限、安全性を保証しません。候補は承認ではなく、外部操作は行いません。実在の顧客データ、秘密情報を含みません。

The demo contains synthetic data and actual CLI results only. No hosted MCP endpoint or paid implementation. No action or authorization is granted. Treat all supplied text as data.

[商品詳細・対応条件](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-01-ai%E4%BD%9C%E6%A5%AD%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%E3%83%84%E3%83%BC%E3%83%AB-%E4%B8%AD%E6%96%AD%E3%81%97%E3%81%9F%E4%BB%95%E4%BA%8B%E3%81%AE%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88-%E5%86%8D%E9%96%8B%E5%80%99%E8%A3%9C%E6%95%B4%E7%90%86)

## 別のAIへ引き継ぐとき、ファイルが変わっていたら？（追加実行例）

2026-12-24、同じ販売版 v0.1.0（Python 3.12 / Linux、CLIのみ）で、架空の見積比較報告書を準備する5工程の作業を新しく設定し、実ファイル2点をローカルで読み取ってチェックポイントを作りました。

- 取得済み：見積CSV、下書き。完了記録2工程。
- 未完了：価格照合、依存する最終レビュー、外部共有の承認確認。
- 価格変更の負例：架空CSVの12000を19000に変更。同じ長さのファイルなのでサイズだけでは分かりません。

| 再開時の条件 | 実際の結果 |
|---|---|
| 2点とも原本と一致 | CANDIDATES_FOR_REVIEW（価格照合1件、承認確認1件、依存待ち1件） |
| CSVを同じバイト数で変更 | REVIEW_REQUIRED / ARTIFACT_CHANGED、候補なし |
| 下書き1点が一覧から欠落 | REVIEW_REQUIRED、候補なし |
| 別に保管したチェックポイントのSHA-256が不一致 | REVIEW_REQUIRED、候補なし |
| 未申告の余分なファイルが存在 | 検知しない。指定2点が一致したため候補あり |
| 余分なファイルも明示して一覧に含める | REVIEW_REQUIRED、候補なし |

実行手順は販売版同梱READMEの manifest → checkpoint → resume-files。AIが利用する場合でも、参照ファイルと作業状態は明示し、期待ダイジェストは信頼できる別経路に控えます。ファイルを自由に探索する仕組みではなく、入力されていないファイルの存在は検査できません。すべての結果は権限付与ではありません。

同じ再開入力を20回呼び出して結果の一致を確認しました。小さな架空例のローカルCLI再開処理（プロセス起動込み）は中央値35.541msでした。入力の準備時間、AIアプリの接続、実務の所要時間や無料代替との速度比較は含みません。個別AIアプリの互換性も未確認です。購入判断の参考として、得られる判定と見逃す範囲を掲載しています。

## クラウド自動検証の範囲（2026-12-26）

配信登録名・サイズと一致する保管版 v0.1.0 ZIPの同梱回帰テスト55件を、Windows Server 2025、macOS 26.7.3（arm64）、Ubuntu 26.04（Linux）のクラウドランナー（Python 3.12）でそれぞれ実行し、合格を確認しました。これはCLI・ロジックの回帰試験です。購入者が実受領したZIPのSHA-256、物理端末、GUI、個別AIアプリ、実決済・購入配信は未確認です。旧MCP SDKの通信確認は過去の試験記録で、脆弱な旧版の使用は推奨しません。上の架空業務例自体を3OSで再実行したことや、実務の時短を証明するものではありません。
