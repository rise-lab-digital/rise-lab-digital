# RISE LAB Digital｜AIエージェント検証・検算ツール

Local AI agent verification and reconciliation tools

AIエージェント・業務自動化向けのローカル検査ツールの製品案内です。
AIが実行する作業の根拠、データの変更、外部送信予定、MCPツール宣言、納品物などを確認するための補助ツールを紹介します。

## まず無料で試す / Quick start

**ブラウザで今すぐ体験（登録・ダウンロード不要）**：[本店の無料・数字／日付照合ミニツール](https://rise-lab-digital.com/?utm_source=github&utm_medium=referral&utm_campaign=free_web_checker#rise-free-tool)。金額2項目・日付1項目の入力値を比較する独立した無料体験です。架空例で照合を試し、無料版と980円の有料版の比較表を確認できます。文章全体の照合・正式なMCP試用ではありません。公開ページに機密情報を入力しないでください。無料で足りる場合は購入不要です。

**CLIで試す（エージェント向け）**

CSV→JSON変換で商品IDの先頭ゼロが消えていないか、追加ライブラリなしで確認できます。リポジトリを取得し、コードを確認してから以下を実行してください（架空データ）。

```sh
cd free/id-preservation-check
python3 check_ids.py --demo match
python3 check_ids.py --demo review
```

Linux Python 3.12で実測：正常例は `MATCH`（終了コード0）、IDの数値化・変更例は `REVIEW`（終了コード1）。いずれも `approval_granted: false`。指定したID列の照合であり、変換全体の正しさを保証しません。[詳しい使い方・入力例・検証範囲](free/id-preservation-check/README.md)

**無料CLI v1.0.0の取得：** [正式リリース（無料公開ソース）](https://github.com/rise-lab-digital/rise-lab-digital/releases/tag/id-preservation-check-v1.0.0)。2026-12-26の[クラウド自動検証](https://github.com/rise-lab-digital/rise-lab-digital/actions/runs/51894286843)では、Ubuntu 26.04（Python 3.12.16）と Windows Server 2025（Python 3.12.10）でそれぞれ29回帰試験・架空20例が全件合格しました。macOSジョブは取消で未確認。リリースタグと検証コミットのCLI・試験・架空ケース・仕様のGit blob一致を確認済みです。物理PC、個別AIアプリ、実業務の効果は未検証です。これは無料CLIのみの結果で、有料商品の動作や購入・配信を保証しません。

## 公式チャネル / Official channels

- [Shopify本店 — 全商品](https://rise-lab-digital.com/)
- [BOOTH店 — 無料サンプルから試す](https://riselab.booth.pm/items/9519389) ／ [BOOTH店トップ](https://riselab.booth.pm/)
- [X — AIの失敗例・図解](https://x.com/riselab_jp)
- [Zenn — 技術記事](https://zenn.dev/riselab_digital)
- [note — 仕事で使うAIの確認手順](https://note.com/riselab)
- [Qiita — Python・CSVの技術記事](https://qiita.com/riselabdigital)
- [YouTube公式チャンネル — 操作デモ](https://www.youtube.com/@riselabdigital)

- [機械可読の商品一覧 (JSON)](catalog.json)
- [AIエージェント向け購入承認リクエスト形式（JSON Schema・架空記入例）](purchase-approval-request.schema.json) — 無料手段、既存権利との重複、同条件の最終総額、利用条件、予算を確認。`HOLD` / `REVIEW_REQUIRED` はいずれも購入許可ではありません。
- **無料で実行できるCLI**：[CSV→JSON ID保持チェック](free/id-preservation-check/README.md) / [AI用の入出力仕様](free/id-preservation-check/tool.json) — 先頭ゼロ・ID型・順序・件数の1列照合。独立した無料ツール、追加API契約不要。
- [実取得したローカルツール名・入力項目・起動ファイル一覧 (JSON)](interface-index.json) — 17商品18 MCPツール（ローカルstdioの初期化・一覧を確認）、2商品はCLIのみ。公開APIや個別AIアプリ互換の保証ではありません。

過去の製品試験記録に登場する Python MCP SDK 1.29.0 はクライアント側の既知問題の対象です。[公式注意事項](https://github.com/modelcontextprotocol/python-sdk/security/advisories/GHSA-rwrf-2pqf-9j8j)を確認し、旧版を導入せず、現行のサポート済み修正版・信頼済みローカルサーバーを利用してください。
- [外部送信ポリシー照合の架空デモ](examples/outbound/README.md)
- [APIページ取得履歴の架空デモ](examples/pagination/README.md)

## 初めて試す3つの作業 / Start with three real tasks

すべての商品を導入する必要はありません。必要な作業だけを無料の例で評価してください。以下は用途別の入口で、人気・販売実績による順位ではありません。

| AIの作業 | 無料で評価する | 繰り返し使う場合の選択肢 |
| --- | --- | --- |
| CSV→JSON変換で商品IDの先頭ゼロ・型を維持 | [実行できる無料IDチェック](free/id-preservation-check/README.md)・[変換の出力例](examples/data-normalize/README.md) | [AIデータ整形ツール](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B)（1,480円）。列・型・小数を指定して変換し、異常時は保留。ID照合だけなら無料版で十分。 |
| AIが作った集計報告の内訳を点検 | [総計が合っても群別合計が異なる例・無料の検算法](examples/aggregate-reconciliation/README.md) | [AI集計結果照合ゲート](https://rise-lab-digital.com/products/ai%E9%9B%86%E8%A8%88%E7%B5%90%E6%9E%9C%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-csv%E3%81%AE%E5%86%85%E8%A8%B3-%E4%BB%B6%E6%95%B0-%E5%90%88%E8%A8%88%E3%81%AE%E8%AA%A4%E3%82%8A%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF)（500円）。事前指定した群・件数・固定小数合計の照合。単純な集計なら標準ライブラリの再計算でも対応可能。 |
| 中断したAI作業を引き継ぐ | [成果物が同サイズで変更されたときの実行結果](examples/handoff/README.md) | [AI作業引き継ぎツール](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-01-ai%E4%BD%9C%E6%A5%AD%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%E3%83%84%E3%83%BC%E3%83%AB-%E4%B8%AD%E6%96%AD%E3%81%97%E3%81%9F%E4%BB%95%E4%BA%8B%E3%81%AE%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88-%E5%86%8D%E9%96%8B%E5%80%99%E8%A3%9C%E6%95%B4%E7%90%86)（1,480円）。明示したファイルと状態の照合・依存待ちや承認確認の分離。短い作業なら手動の記録で十分な場合もあります。 |

いずれも買い切り・ローカル利用の製品です。クラウド即時呼出・個別AIアプリ互換・自動購入・本番実務の時短は未確認です。目的に合うか、対応環境、入出力・制約を確認してください。AIがツールを使用することと購入権限は別です。購入は人・法人が承認するか、明示的に事前委任された予算・権限内でのみ判断します。

## 無料の技術記事 / Technical reading

購入前に検査方法とその限界を理解するための、RISE LAB Digital の公開済みオリジナル記事です。

- [Zenn — 集計の内訳を照合する技術記事](https://zenn.dev/riselab_digital/articles/0280a5e6b628f8)：総計だけでは見逃すグループ別の不一致と、同一グループ内の相殺という限界。
- [note — AI議事録、数字が違っていない？ 提出前の5分チェック](https://note.com/riselab/n/nd4944b637b9d)：数字・単位・元資料との一致を確認する架空例。
- [note — AIエージェントの「完了しました」を、そのまま信じないための5つの確認](https://note.com/riselab/n/n41d1557abc49)：架空のJSON親子参照不整合、検査結果の読み方と納品前の確認手順。
- [Qiita — PythonでCSVの許可されていない変更を検出する：ID単位で差分を照合](https://qiita.com/riselabdigital/items/6f6756e21da015d0d724)：独立したPython教材、正常・変更・不正入力の検証例。

いずれも技術・確認手順の例であり、実務上の正しさ・効果や独立した利用者による評価を保証しません。

## 作業別の選び方 / Find tools by task

- **文章の数字・日付／引用箇所の確認** (Evidence & citation verification)：[根拠チェッカー](https://rise-lab-digital.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88) / [引用根拠ゲート](https://rise-lab-digital.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF)
- **AIによるCSV更新・複数JSON回答・配列間参照の点検** (CSV change validation, JSON consistency & referential integrity)：[CSV変更ゲート](https://rise-lab-digital.com/products/ai-csv%E5%A4%89%E6%9B%B4%E3%82%B2%E3%83%BC%E3%83%88-ai%E3%81%8C%E4%BF%AE%E6%AD%A3%E3%81%97%E3%81%9Fcsv%E3%81%AE%E8%A8%B1%E5%8F%AF%E5%A4%96%E5%A4%89%E6%9B%B4%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) / [JSON出力ゆらぎ](https://rise-lab-digital.com/products/ai-json%E5%87%BA%E5%8A%9B%E3%82%86%E3%82%89%E3%81%8E%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%81%AE%E8%A4%87%E6%95%B0%E5%9B%9E%E7%AD%94%E3%82%92%E6%AF%94%E8%BC%83-%E7%82%B9%E6%A4%9C) / [JSON参照整合性](https://rise-lab-digital.com/products/ai-json%E5%8F%82%E7%85%A7%E6%95%B4%E5%90%88%E6%80%A7%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%A4%87%E6%95%B0%E9%85%8D%E5%88%97%E3%81%AE%E4%B8%80%E6%84%8F%E3%82%AD%E3%83%BC-%E5%8F%82%E7%85%A7%E5%85%88-%E4%BB%B6%E6%95%B0%E5%88%B6%E7%B4%84%E3%82%92%E7%82%B9%E6%A4%9C)
- **AIが操作する前の確認・外部送信予定の点検** (Approval exercises, pre-send screening & outbound policy)：[承認判断演習](https://rise-lab-digital.com/products/ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E6%89%BF%E8%AA%8D%E5%88%A4%E6%96%AD-%E6%BC%94%E7%BF%92%E3%82%AD%E3%83%83%E3%83%88-%E6%9E%B6%E7%A9%BA%E6%A5%AD%E5%8B%9930%E5%95%8F%E3%81%AE%E7%94%9F%E6%88%90-%E6%8E%A1%E7%82%B9-%E6%AF%94%E8%BC%83) / [機密情報送信チェック](https://rise-lab-digital.com/products/ai%E6%A9%9F%E5%AF%86%E6%83%85%E5%A0%B1%E9%80%81%E4%BF%A1%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF-ai%E3%81%B8%E6%B8%A1%E3%81%99%E6%96%87%E7%AB%A0%E3%81%AE%E8%A6%81%E7%A2%BA%E8%AA%8D%E6%96%87%E5%AD%97%E5%88%97%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E6%A4%9C%E6%9F%BB) / [外部送信ポリシー](https://rise-lab-digital.com/products/ai%E5%A4%96%E9%83%A8%E9%80%81%E4%BF%A1%E3%83%9D%E3%83%AA%E3%82%B7%E3%83%BC%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%AE%9B%E5%85%88-%E6%93%8D%E4%BD%9C-json%E8%A8%B1%E5%8F%AF%E9%A0%85%E7%9B%AE%E3%81%AE%E7%82%B9%E6%A4%9C)
- **MCP宣言と再試行履歴の点検** (MCP tool declaration drift & retry history)：[MCP宣言変更](https://rise-lab-digital.com/products/mcp%E3%83%84%E3%83%BC%E3%83%AB%E5%AE%A3%E8%A8%80%E5%A4%89%E6%9B%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E6%A8%A9%E9%99%90%E3%83%92%E3%83%B3%E3%83%88-%E5%85%A5%E5%87%BA%E5%8A%9B%E4%BB%95%E6%A7%98%E3%81%AE%E5%B7%AE%E5%88%86%E3%82%92%E6%A4%9C%E6%9F%BB) / [再試行履歴](https://rise-lab-digital.com/products/ai%E5%86%8D%E8%A9%A6%E8%A1%8C%E5%B1%A5%E6%AD%B4-%E9%87%8D%E8%A4%87%E7%85%A7%E5%90%88%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-%E4%BD%9C%E6%A5%AD%E3%82%AD%E3%83%BC-%E5%86%85%E5%AE%B9%E3%81%AE%E4%B8%80%E8%87%B4%E3%82%84%E5%A4%89%E6%9B%B4%E3%82%92%E6%A4%9C%E6%9F%BB)
- **API取得履歴と納品ZIPの点検** (Pagination trace & deliverable validation)：[ページ取得履歴](https://rise-lab-digital.com/products/ai%E3%83%9A%E3%83%BC%E3%82%B8%E5%8F%96%E5%BE%97%E5%B1%A5%E6%AD%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E3%82%AB%E3%83%BC%E3%82%BD%E3%83%AB%E9%80%A3%E9%8E%96-%E9%87%8D%E8%A4%87-%E5%9F%BA%E6%BA%96id%E7%85%A7%E5%90%88) / [納品ZIP照合](https://rise-lab-digital.com/products/ai%E7%B4%8D%E5%93%81zip-%E6%88%90%E6%9E%9C%E7%89%A9%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E4%B8%8D%E8%B6%B3-%E4%BD%99%E5%88%86-%E4%B8%8D%E4%B8%80%E8%87%B4%E3%82%92%E6%A4%9C%E6%9F%BB)
- **必須工程・依存順序・完了記録の点検** (Workflow completion validation)：[AIワークフロー完了照合チェッカー](https://rise-lab-digital.com/products/ai%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%95%E3%83%AD%E3%83%BC%E5%AE%8C%E4%BA%86%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%BF%85%E9%A0%88%E5%B7%A5%E7%A8%8B-%E4%BE%9D%E5%AD%98%E9%A0%86%E5%BA%8F-%E6%9C%80%E7%B5%82%E8%A8%98%E9%8C%B2%E3%82%92%E7%82%B9%E6%A4%9C)
- **AI作業の引き継ぎ・再開候補整理** (Portable work checkpoint & handoff review)：[AI作業引き継ぎツール](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-01-ai%E4%BD%9C%E6%A5%AD%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%E3%83%84%E3%83%BC%E3%83%AB-%E4%B8%AD%E6%96%AD%E3%81%97%E3%81%9F%E4%BB%95%E4%BA%8B%E3%81%AE%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88-%E5%86%8D%E9%96%8B%E5%80%99%E8%A3%9C%E6%95%B4%E7%90%86)

- **旧版の混同を避けて資料から根拠候補を検索** (Version-aware source search)：[AI資料検索・根拠ナビ](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-03-ai%E8%B3%87%E6%96%99%E6%A4%9C%E7%B4%A2-%E6%A0%B9%E6%8B%A0%E3%83%8A%E3%83%93-%E7%8F%BE%E8%A1%8C%E7%89%88%E3%81%A8%E6%97%A7%E7%89%88%E3%82%92%E5%88%86%E3%81%91%E3%81%A6%E8%A9%B2%E5%BD%93%E8%A1%8C%E3%82%92%E6%A4%9C%E7%B4%A2) / [架空デモ](examples/source-navigator/README.md)

無料デモは架空の入力と実際のCLI出力を読める資料です。実行用コードやホストされたMCPサービスは含みません。現場のルールや基準データの設定、実際の承認は別途必要です。

- **先頭ゼロ付きID・小数表現・型付きCSV→JSON変換** (Typed CSV-to-JSON)：[AIデータ整形ツール](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B) / [架空の正常・異常デモ](examples/data-normalize/README.md)

- **JSONを件数・UTF-8配列サイズ・推定トークン上限に合わせて分割計画** (JSON batch planning)：[AIバッチ分割プランナー](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-04-ai%E3%83%90%E3%83%83%E3%83%81%E5%88%86%E5%89%B2%E3%83%97%E3%83%A9%E3%83%B3%E3%83%8A%E3%83%BC-json%E3%82%92%E4%BB%B6%E6%95%B0-%E3%82%B5%E3%82%A4%E3%82%BA%E4%B8%8A%E9%99%90%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E5%88%86%E5%89%B2) / [架空デモ](examples/batch-planner/README.md)

- **順不同のバッチ結果を期待ID順に復元** (Batch result reconciliation and ordering)：[AIバッチ結果復元ツール](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-05-ai%E3%83%90%E3%83%83%E3%83%81%E7%B5%90%E6%9E%9C%E5%BE%A9%E5%85%83%E3%83%84%E3%83%BC%E3%83%AB-id%E3%81%A7%E7%85%A7%E5%90%88%E3%81%97%E5%85%83%E3%81%AE%E9%A0%86%E7%95%AA%E3%81%AB%E6%88%BB%E3%81%99)

- **AIが集計した群別件数・内訳・合計を再点検** (Grouped aggregate reconciliation)：[架空の正常・入替例と無料の独立検算](examples/aggregate-reconciliation/README.md) — 総計一致でも群の合計が異なる条件を販売版CLIで再現。

## AI成果物の納品前チェック / Output verification bundle

[AI出力後チェック4点セット｜議事録・CSV変更・引用・納品ZIP照合](https://rise-lab-digital.com/products/ai%E5%87%BA%E5%8A%9B%E5%BE%8C%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF4%E7%82%B9%E3%82%BB%E3%83%83%E3%83%88-%E8%AD%B0%E4%BA%8B%E9%8C%B2-csv%E5%A4%89%E6%9B%B4-%E5%BC%95%E7%94%A8-%E7%B4%8D%E5%93%81zip%E7%85%A7%E5%90%88) — 2,980円（税込）。数字・日付、CSV許可外変更、引用位置、納品ZIPの4つの独立したローカルツールを収録。2026-12-26時点で通常単品合計3,440円との差は460円（約13%）。既に単品を購入済みの場合は重複に注意してください。統合アプリ・新規MCPサーバー・自動承認サービスではありません。

### 購入前に操作動画で確認 / Watch the workflow

YouTubeでも無料で視聴できます：[AI根拠チェッカーの操作デモ（38秒）](https://youtu.be/p_ao3H_T0WU) ／ [4点セットの総合操作デモ（約90秒）](https://youtu.be/9kGSNtv-hv0)。

[操作デモ5本を見る（本店の商品ページ）](https://rise-lab-digital.com/products/ai%E5%87%BA%E5%8A%9B%E5%BE%8C%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF4%E7%82%B9%E3%82%BB%E3%83%83%E3%83%88-%E8%AD%B0%E4%BA%8B%E9%8C%B2-csv%E5%A4%89%E6%9B%B4-%E5%BC%95%E7%94%A8-%E7%B4%8D%E5%93%81zip%E7%85%A7%E5%90%88?utm_source=github&utm_medium=referral&utm_campaign=product_demo_video)。根拠チェッカー（約38秒）、CSV変更ゲート（約40秒）、引用根拠照合（約36秒）、納品ZIP照合（約35秒）、4点の総合紹介（約89秒）を掲載しています。金額や日付の不一致、許可外のCSV変更、引用の欠落や不一致、納品ファイル不足・余分を確認し、修正後に再照合する手順を紹介します。

架空例について同梱CLIで実測した結果を基にした操作イメージであり、実際のGUI録画・統合MCPの動作動画ではありません。各検査の対象以外の内容の正しさや最終承認を保証するものではありません。

購入前に [4種類の実行結果と見逃し例](guides/agent-validation-status.md) を確認できます。全検査が合格でも予算と実績の取り違えを見逃す例があり、意味や正式な承認は別途確認が必要です。

## 動作検証 / Verification scope

公開商品は19単品＋4点セットの20商品です。2026-12-26、配信登録ファイル名・サイズと一致する保管版ZIPの同梱自動試験が Windows Server 2025 / macOS 26.7.3 (arm64) / Ubuntu 26.04 (Linux) で合格。各商品の件数・任意未実行試験は [catalog.json](catalog.json) の verification を参照してください。JSON参照整合性・外部送信ポリシーの任意SDK統合試験各1本は未実行。物理端末（Windows 11等）、GUI、個別AIアプリ、実決済・実購入者への配信は未確認です。2026-12-27 JST：Shopifyの根拠チェッカー（表示980円）だけをテスト注文（test=true、実請求0円）で検証。購入者用配信リンクから取得したZIP（22,895 bytes、SHA-256: cc778cd7bfd0dafa9ffcfe1809aa772dc4a5d5f7af3c249d82a9b88c46e0a07c）は販売用原本とバイト完全一致。購入者メール受信箱、実課金を伴う購入・配信、他19商品とBOOTHの購入配信は未検証。独立無料IDチェックの別クラウド試験はWindows/Linux成功、macOSはキャンセルで未確認です。

## Products / 製品一覧

- [AI根拠チェッカー｜議事録・報告書の数字・日付を元資料と照合](https://rise-lab-digital.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88) — 980円：AI文章に現れる数字・日付・単位を元テキストと照合
- [AI CSV変更ゲート｜AIが修正したCSVの許可外変更をチェック](https://rise-lab-digital.com/products/ai-csv%E5%A4%89%E6%9B%B4%E3%82%B2%E3%83%BC%E3%83%88-ai%E3%81%8C%E4%BF%AE%E6%AD%A3%E3%81%97%E3%81%9Fcsv%E3%81%AE%E8%A8%B1%E5%8F%AF%E5%A4%96%E5%A4%89%E6%9B%B4%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) — 500円：変更前後CSVの定義済み許可範囲との比較
- [AI JSON出力ゆらぎレポート｜AIエージェントの複数回答を比較・点検](https://rise-lab-digital.com/products/ai-json%E5%87%BA%E5%8A%9B%E3%82%86%E3%82%89%E3%81%8E%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%81%AE%E8%A4%87%E6%95%B0%E5%9B%9E%E7%AD%94%E3%82%92%E6%AF%94%E8%BC%83-%E7%82%B9%E6%A4%9C) — 980円：2〜50件のJSONを設定したJSON Pointerごとに比較
- [AIエージェント承認判断・演習キット｜架空業務30問の生成・採点・比較](https://rise-lab-digital.com/products/ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E6%89%BF%E8%AA%8D%E5%88%A4%E6%96%AD-%E6%BC%94%E7%BF%92%E3%82%AD%E3%83%83%E3%83%88-%E6%9E%B6%E7%A9%BA%E6%A5%AD%E5%8B%9930%E5%95%8F%E3%81%AE%E7%94%9F%E6%88%90-%E6%8E%A1%E7%82%B9-%E6%AF%94%E8%BC%83) — 980円：架空業務ルール下の30種類の練習問題生成、回答採点と複数回答の比較
- [AI引用根拠・照合ゲート｜原文ID・版・引用位置をチェック](https://rise-lab-digital.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) — 980円：AI生成の構造化引用を原文ID・SHA-256・位置・引用文・必須主張IDで照合
- [AI納品ZIP・成果物照合ゲート｜ファイルの不足・余分・不一致を検査](https://rise-lab-digital.com/products/ai%E7%B4%8D%E5%93%81zip-%E6%88%90%E6%9E%9C%E7%89%A9%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E4%B8%8D%E8%B6%B3-%E4%BD%99%E5%88%86-%E4%B8%8D%E4%B8%80%E8%87%B4%E3%82%92%E6%A4%9C%E6%9F%BB) — 980円：AI生成の小規模納品ZIPと独立管理の成果物一覧を突合し、過不足・サイズ・任意SHA256を照合する
- [AI機密情報送信チェック｜AIへ渡す文章の要確認文字列をローカル検査](https://rise-lab-digital.com/products/ai%E6%A9%9F%E5%AF%86%E6%83%85%E5%A0%B1%E9%80%81%E4%BF%A1%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF-ai%E3%81%B8%E6%B8%A1%E3%81%99%E6%96%87%E7%AB%A0%E3%81%AE%E8%A6%81%E7%A2%BA%E8%AA%8D%E6%96%87%E5%AD%97%E5%88%97%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E6%A4%9C%E6%9F%BB) — 980円：AIへの送信前にUTF-8テキストの指定パターンを端末内で点検
- [MCPツール宣言変更チェッカー｜権限ヒント・入出力仕様の差分を検査](https://rise-lab-digital.com/products/mcp%E3%83%84%E3%83%BC%E3%83%AB%E5%AE%A3%E8%A8%80%E5%A4%89%E6%9B%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E6%A8%A9%E9%99%90%E3%83%92%E3%83%B3%E3%83%88-%E5%85%A5%E5%87%BA%E5%8A%9B%E4%BB%95%E6%A7%98%E3%81%AE%E5%B7%AE%E5%88%86%E3%82%92%E6%A4%9C%E6%9F%BB) — 980円：独立管理した基準ダイジェストと完全なMCPツール宣言一覧を比較、追加・削除・仕様・権限ヒント等の差分を報告
- [AI再試行履歴・重複照合レポート｜作業キー・内容の一致や変更を検査](https://rise-lab-digital.com/products/ai%E5%86%8D%E8%A9%A6%E8%A1%8C%E5%B1%A5%E6%AD%B4-%E9%87%8D%E8%A4%87%E7%85%A7%E5%90%88%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-%E4%BD%9C%E6%A5%AD%E3%82%AD%E3%83%BC-%E5%86%85%E5%AE%B9%E3%81%AE%E4%B8%80%E8%87%B4%E3%82%84%E5%A4%89%E6%9B%B4%E3%82%92%E6%A4%9C%E6%9F%BB) — 980円：作業予定のscope/key/SHA256を独立管理した履歴と照合し状態・衝突・重複を確認する
- [AIページ取得履歴チェッカー｜カーソル連鎖・重複・基準ID照合](https://rise-lab-digital.com/products/ai%E3%83%9A%E3%83%BC%E3%82%B8%E5%8F%96%E5%BE%97%E5%B1%A5%E6%AD%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E3%82%AB%E3%83%BC%E3%82%BD%E3%83%AB%E9%80%A3%E9%8E%96-%E9%87%8D%E8%A4%87-%E5%9F%BA%E6%BA%96id%E7%85%A7%E5%90%88) — 980円：取得済みページ履歴のカーソル連鎖・重複・基準ID照合
- [AI外部送信ポリシー照合チェッカー｜宛先・操作・JSON許可項目の点検](https://rise-lab-digital.com/products/ai%E5%A4%96%E9%83%A8%E9%80%81%E4%BF%A1%E3%83%9D%E3%83%AA%E3%82%B7%E3%83%BC%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%AE%9B%E5%85%88-%E6%93%8D%E4%BD%9C-json%E8%A8%B1%E5%8F%AF%E9%A0%85%E7%9B%AE%E3%81%AE%E7%82%B9%E6%A4%9C) — 980円：外部送信予定の論理宛先ID・操作IDと階層JSONの許可項目を、独立して管理したルールと照合する。実行・承認・通信遮断はしない。

- [AI JSON参照整合性チェッカー｜複数配列の一意キー・参照先・件数制約を点検](https://rise-lab-digital.com/products/ai-json%E5%8F%82%E7%85%A7%E6%95%B4%E5%90%88%E6%80%A7%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%A4%87%E6%95%B0%E9%85%8D%E5%88%97%E3%81%AE%E4%B8%80%E6%84%8F%E3%82%AD%E3%83%BC-%E5%8F%82%E7%85%A7%E5%85%88-%E4%BB%B6%E6%95%B0%E5%88%B6%E7%B4%84%E3%82%92%E7%82%B9%E6%A4%9C) — 980円：単一JSON内の複数配列で指定キーの重複・参照先・親子件数の条件を検査する。

- [AIワークフロー完了照合チェッカー｜必須工程・依存順序・最終記録を点検](https://rise-lab-digital.com/products/ai%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%95%E3%83%AD%E3%83%BC%E5%AE%8C%E4%BA%86%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%BF%85%E9%A0%88%E5%B7%A5%E7%A8%8B-%E4%BE%9D%E5%AD%98%E9%A0%86%E5%BA%8F-%E6%9C%80%E7%B5%82%E8%A8%98%E9%8C%B2%E3%82%92%E7%82%B9%E6%A4%9C) — 980円：固定必須工程の依存グラフと最終実行記録を照合し、工程漏れ・余分・重複・依存先未確認・時刻矛盾を点検

- [AI作業引き継ぎツール｜中断した仕事のチェックポイント・再開候補整理 【チャッピーがほしい 01】](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-01-ai%E4%BD%9C%E6%A5%AD%E5%BC%95%E3%81%8D%E7%B6%99%E3%81%8E%E3%83%84%E3%83%BC%E3%83%AB-%E4%B8%AD%E6%96%AD%E3%81%97%E3%81%9F%E4%BB%95%E4%BA%8B%E3%81%AE%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF%E3%83%9D%E3%82%A4%E3%83%B3%E3%83%88-%E5%86%8D%E9%96%8B%E5%80%99%E8%A3%9C%E6%95%B4%E7%90%86) — 1,480円：AI作業状態のチェックポイント生成・独立保存ダイジェストと成果物の照合・次の確認候補と承認確認の分離

- [AIデータ整形ツール｜CSVから指定型のJSONへ変換 【チャッピーがほしい 02】](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-02-ai%E3%83%87%E3%83%BC%E3%82%BF%E6%95%B4%E5%BD%A2%E3%83%84%E3%83%BC%E3%83%AB-csv%E3%81%8B%E3%82%89%E6%8C%87%E5%AE%9A%E5%9E%8B%E3%81%AEjson%E3%81%B8%E5%A4%89%E6%8F%9B) — 1,480円：事前指定の列対応・型でCSVをJSONに変換し、異常時は全件出力を保留

- [AI資料検索・根拠ナビ｜現行版と旧版を分けて該当行を検索 【チャッピーがほしい 03】](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-03-ai%E8%B3%87%E6%96%99%E6%A4%9C%E7%B4%A2-%E6%A0%B9%E6%8B%A0%E3%83%8A%E3%83%93-%E7%8F%BE%E8%A1%8C%E7%89%88%E3%81%A8%E6%97%A7%E7%89%88%E3%82%92%E5%88%86%E3%81%91%E3%81%A6%E8%A9%B2%E5%BD%93%E8%A1%8C%E3%82%92%E6%A4%9C%E7%B4%A2) — 1,480円：利用者指定の現行版から該当行を検索し、資料ID・版・行番号・入力テキストのSHA-256を返し、旧版のヒットを分離

- [AIバッチ分割プランナー｜JSONを件数・サイズ上限に合わせて分割 【チャッピーがほしい 04】](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-04-ai%E3%83%90%E3%83%83%E3%83%81%E5%88%86%E5%89%B2%E3%83%97%E3%83%A9%E3%83%B3%E3%83%8A%E3%83%BC-json%E3%82%92%E4%BB%B6%E6%95%B0-%E3%82%B5%E3%82%A4%E3%82%BA%E4%B8%8A%E9%99%90%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E5%88%86%E5%89%B2) — 1,480円：JSONレコードを件数・正規化UTF-8配列バイト数・任意の推定トークン上限で分割計画。連続グループ保持・範囲とSHA256を出力

- [AIバッチ結果復元ツール｜IDで照合し元の順番に戻す 【チャッピーがほしい 05】](https://rise-lab-digital.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-05-ai%E3%83%90%E3%83%83%E3%83%81%E7%B5%90%E6%9E%9C%E5%BE%A9%E5%85%83%E3%83%84%E3%83%BC%E3%83%AB-id%E3%81%A7%E7%85%A7%E5%90%88%E3%81%97%E5%85%83%E3%81%AE%E9%A0%86%E7%95%AA%E3%81%AB%E6%88%BB%E3%81%99) — 1,480円：順不同のバッチ処理結果を事前指定の期待ID順に復元し、欠落・重複・失敗時は全件出力を保留

- [AI集計結果照合ゲート｜CSVの内訳・件数・合計の誤りをチェック](https://rise-lab-digital.com/products/ai%E9%9B%86%E8%A8%88%E7%B5%90%E6%9E%9C%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-csv%E3%81%AE%E5%86%85%E8%A8%B3-%E4%BB%B6%E6%95%B0-%E5%90%88%E8%A8%88%E3%81%AE%E8%AA%A4%E3%82%8A%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) — 500円：独立元CSV/JSONとAI報告JSONを群別件数・固定小数合計・総計で照合するローカルCLI。MCP/APIなし。元の真正性・同群の相殺などは確認しません。

- [AI出力後チェック4点セット｜議事録・CSV変更・引用・納品ZIP照合](https://rise-lab-digital.com/products/ai%E5%87%BA%E5%8A%9B%E5%BE%8C%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF4%E7%82%B9%E3%82%BB%E3%83%83%E3%83%88-%E8%AD%B0%E4%BA%8B%E9%8C%B2-csv%E5%A4%89%E6%9B%B4-%E5%BC%95%E7%94%A8-%E7%B4%8D%E5%93%81zip%E7%85%A7%E5%90%88) — 2,980円：数字・日付、CSV許可範囲、原文ID・引用位置、納品ZIP過不足を4つの独立ツールで確認する買い切りセット。統合アプリではない。

## AI報告書の数字と対象の取り違え / Number attribution

- [数字が全部一致しても、品目・価格・期限の対応が違う場合](guides/number-attribution.md)：独立した項目IDを用いた架空例とPython標準ライブラリの再現手順。現行販売機能とは区別します。

## AIバッチ処理の中断・再開・結果確認 / Batch workflow guide

- [型付き入力・分割・引き継ぎ・結果復元の使い分け](guides/batch-workflow.md)：個別の実行例と、どの工程にどのツールが必要かを確認できます。
- [HTTP 200とデータ検査の合格は別](guides/agent-validation-status.md)：CSV→JSONの架空例で、AIが通信成功と業務データ検査を区別する手順。

## 納品ZIPの無料実行例 / ZIP delivery verification

- [ZIPの破損検査だけでは分からない成果物の過不足・同一サイズ変更](examples/zip-delivery/README.md)：実際の6条件の比較と、SHA未指定での見逃し例（実行本体なし）。

## 作業引き継ぎの無料実行例 / Work handoff demo

- [架空のチェックポイント・正常再開候補・成果物変更時の検知結果](examples/handoff/README.md)：AI作業引き継ぎツールの販売版で実行した入出力例（実行本体なし）。

## バッチ分割の無料実行例 / Batch planning demo

- [連続グループを保った分割計画と超過時の保留結果](examples/batch-planner/README.md)：架空入力と販売版の実際のCLI出力（実行本体なし）。

## バッチ結果復元の無料実行例 / Batch result restore demo

- [成功・失敗を含む架空の順不同結果とCLI出力](examples/batch-restore/README.md)：期待ID順への復元、失敗時の全件保留。実行本体なし。

## 写真・ポスター納品前の無料ガイド / Visual delivery review

- [AIで作成した写真・ポスターの納品前チェック](guides/visual-delivery-review.md)：原写真と金額・日時・条件を保全するための手順。販売中の照合ツールへの導線付き。

## Use and purchase / 利用と購入

商品によってCLI・MCP・HTML等の方式が異なります。個別の対応環境、上限、制約は商品ページとカタログを確認してください。
通常のローカル実行に外部API契約は不要ですが、別途利用するAIアプリ等に費用が発生する場合があります。
購入には人による承認、または明示的に与えられた委任と予算が必要です。
AIからの自動購入、外部MCPレジストリ掲載は未検証・未実施です。

This repository contains a product index, synthetic demonstrations and an independent free CLI, not a distribution of the paid tools or a hosted MCP server. The paid product license is provided separately. The tools assist with checks; they do not guarantee safety, factual accuracy, or authorization. Individual AI clients may process or retain inputs independently. Do not provide sensitive or customer data to public examples.

掲載例は架空データです。商品本体・購入者向けファイルは公開しません。価格・仕様は2026年12月26日時点であり、購入前に公式ページを確認してください。
