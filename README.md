# RISE LAB Digital — AI agent tools

AIエージェント・業務自動化向けのローカル検査ツールの製品案内です。
AIが実行する作業の根拠、データの変更、外部送信予定、MCPツール宣言、納品物などを確認するための補助ツールを紹介します。

- 公式ショップ: https://rise-lab-digital.myshopify.com/
- [機械可読の商品一覧 (JSON)](catalog.json)
- [外部送信ポリシー照合の架空デモ](examples/outbound/README.md)

## Products / 製品一覧

- [AI根拠チェッカー｜議事録・報告書の数字・日付を元資料と照合](https://rise-lab-digital.myshopify.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88) — 980円：AI文章に現れる数字・日付・単位を元テキストと照合
- [AI CSV変更ゲート｜AIが修正したCSVの許可外変更をチェック](https://rise-lab-digital.myshopify.com/products/ai-csv%E5%A4%89%E6%9B%B4%E3%82%B2%E3%83%BC%E3%83%88-ai%E3%81%8C%E4%BF%AE%E6%AD%A3%E3%81%97%E3%81%9Fcsv%E3%81%AE%E8%A8%B1%E5%8F%AF%E5%A4%96%E5%A4%89%E6%9B%B4%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) — 500円：変更前後CSVの定義済み許可範囲との比較
- [AI JSON出力ゆらぎレポート｜AIエージェントの複数回答を比較・点検](https://rise-lab-digital.myshopify.com/products/ai-json%E5%87%BA%E5%8A%9B%E3%82%86%E3%82%89%E3%81%8E%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E3%81%AE%E8%A4%87%E6%95%B0%E5%9B%9E%E7%AD%94%E3%82%92%E6%AF%94%E8%BC%83-%E7%82%B9%E6%A4%9C) — 500円：2〜50件のJSONを設定したJSON Pointerごとに比較
- [AIエージェント承認判断・演習キット｜架空業務30問の生成・採点・比較](https://rise-lab-digital.myshopify.com/products/ai%E3%82%A8%E3%83%BC%E3%82%B8%E3%82%A7%E3%83%B3%E3%83%88%E6%89%BF%E8%AA%8D%E5%88%A4%E6%96%AD-%E6%BC%94%E7%BF%92%E3%82%AD%E3%83%83%E3%83%88-%E6%9E%B6%E7%A9%BA%E6%A5%AD%E5%8B%9930%E5%95%8F%E3%81%AE%E7%94%9F%E6%88%90-%E6%8E%A1%E7%82%B9-%E6%AF%94%E8%BC%83) — 500円：架空業務ルール下の30種類の練習問題生成、回答採点と複数回答の比較
- [AI引用根拠・照合ゲート｜原文ID・版・引用位置をチェック](https://rise-lab-digital.myshopify.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF) — 500円：AI生成の構造化引用を原文ID・SHA-256・位置・引用文・必須主張IDで照合
- [AI納品ZIP・成果物照合ゲート｜ファイルの不足・余分・不一致を検査](https://rise-lab-digital.myshopify.com/products/ai%E7%B4%8D%E5%93%81zip-%E6%88%90%E6%9E%9C%E7%89%A9%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E4%B8%8D%E8%B6%B3-%E4%BD%99%E5%88%86-%E4%B8%8D%E4%B8%80%E8%87%B4%E3%82%92%E6%A4%9C%E6%9F%BB) — 500円：AI生成の小規模納品ZIPと独立管理の成果物一覧を突合し、過不足・サイズ・任意SHA256を照合する
- [AI機密情報送信チェック｜AIへ渡す文章の要確認文字列をローカル検査](https://rise-lab-digital.myshopify.com/products/ai%E6%A9%9F%E5%AF%86%E6%83%85%E5%A0%B1%E9%80%81%E4%BF%A1%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF-ai%E3%81%B8%E6%B8%A1%E3%81%99%E6%96%87%E7%AB%A0%E3%81%AE%E8%A6%81%E7%A2%BA%E8%AA%8D%E6%96%87%E5%AD%97%E5%88%97%E3%82%92%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E6%A4%9C%E6%9F%BB) — 500円：AIへの送信前にUTF-8テキストの指定パターンを端末内で点検
- [MCPツール宣言変更チェッカー｜権限ヒント・入出力仕様の差分を検査](https://rise-lab-digital.myshopify.com/products/mcp%E3%83%84%E3%83%BC%E3%83%AB%E5%AE%A3%E8%A8%80%E5%A4%89%E6%9B%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E6%A8%A9%E9%99%90%E3%83%92%E3%83%B3%E3%83%88-%E5%85%A5%E5%87%BA%E5%8A%9B%E4%BB%95%E6%A7%98%E3%81%AE%E5%B7%AE%E5%88%86%E3%82%92%E6%A4%9C%E6%9F%BB) — 500円：独立管理した基準ダイジェストと完全なMCPツール宣言一覧を比較、追加・削除・仕様・権限ヒント等の差分を報告
- [AI再試行履歴・重複照合レポート｜作業キー・内容の一致や変更を検査](https://rise-lab-digital.myshopify.com/products/ai%E5%86%8D%E8%A9%A6%E8%A1%8C%E5%B1%A5%E6%AD%B4-%E9%87%8D%E8%A4%87%E7%85%A7%E5%90%88%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88-%E4%BD%9C%E6%A5%AD%E3%82%AD%E3%83%BC-%E5%86%85%E5%AE%B9%E3%81%AE%E4%B8%80%E8%87%B4%E3%82%84%E5%A4%89%E6%9B%B4%E3%82%92%E6%A4%9C%E6%9F%BB) — 500円：作業予定のscope/key/SHA256を独立管理した履歴と照合し状態・衝突・重複を確認する
- [AIページ取得履歴チェッカー｜カーソル連鎖・重複・基準ID照合](https://rise-lab-digital.myshopify.com/products/ai%E3%83%9A%E3%83%BC%E3%82%B8%E5%8F%96%E5%BE%97%E5%B1%A5%E6%AD%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E3%82%AB%E3%83%BC%E3%82%BD%E3%83%AB%E9%80%A3%E9%8E%96-%E9%87%8D%E8%A4%87-%E5%9F%BA%E6%BA%96id%E7%85%A7%E5%90%88) — 500円：取得済みページ履歴のカーソル連鎖・重複・基準ID照合
- [AI外部送信ポリシー照合チェッカー｜宛先・操作・JSON許可項目の点検](https://rise-lab-digital.myshopify.com/products/ai%E5%A4%96%E9%83%A8%E9%80%81%E4%BF%A1%E3%83%9D%E3%83%AA%E3%82%B7%E3%83%BC%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%AE%9B%E5%85%88-%E6%93%8D%E4%BD%9C-json%E8%A8%B1%E5%8F%AF%E9%A0%85%E7%9B%AE%E3%81%AE%E7%82%B9%E6%A4%9C) — 500円：外部送信予定の論理宛先ID・操作IDと階層JSONの許可項目を、独立して管理したルールと照合する。実行・承認・通信遮断はしない。

## Use and purchase / 利用と購入

商品によってCLI・MCP・HTML等の方式が異なります。個別の対応環境、上限、制約は商品ページとカタログを確認してください。
通常のローカル実行に外部API契約は不要ですが、別途利用するAIアプリ等に費用が発生する場合があります。
購入には人による承認、または明示的に与えられた委任と予算が必要です。
AIからの自動購入、外部MCPレジストリ掲載は未検証・未実施です。

This repository is a product index and a synthetic demonstration, not a distribution of the paid tools or a hosted MCP server. The paid product license is provided separately. The tools assist with checks; they do not guarantee safety, factual accuracy, or authorization. Individual AI clients may process or retain inputs independently. Do not provide sensitive or customer data to public examples.

掲載例は架空データです。商品本体・購入者向けファイルは公開しません。価格・仕様は2026年12月24日時点であり、購入前に公式ページを確認してください。
