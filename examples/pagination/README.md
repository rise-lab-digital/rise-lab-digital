# Cursor pagination trace — synthetic example / 架空のページ取得履歴

APIから取得したデータをAIエージェントが集計する前に、カーソルの連鎖、重複、独立した基準IDとの差を点検する例です。

- input.json: 架空IDと架空カーソルのみ。基準IDはA・B・C、取得はA・B・B・D。ユニーク件数はどちらも3件ですが、内容は一致しません。
- result.json: 販売用パッケージ v0.1.0 のCLIを Linux Python 3.12.16 でこの入力に実行した実出力。REVIEW・終了1。重複、基準ID欠落、余分なIDが各1件。実APIに接続していません。

独立した基準がなければ取得漏れを見逃す可能性があります。結果は実データの完全性・正しさ・承認を保証しません。入力は機密情報や本物のアクセストークンを含まないものにしてください。AIクライアントのログ・送信はローカルツールの制御外です。

有料版: [AIページ取得履歴チェッカー](https://rise-lab-digital.myshopify.com/products/ai%E3%83%9A%E3%83%BC%E3%82%B8%E5%8F%96%E5%BE%97%E5%B1%A5%E6%AD%B4%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E3%82%AB%E3%83%BC%E3%82%BD%E3%83%AB%E9%80%A3%E9%8E%96-%E9%87%8D%E8%A4%87-%E5%9F%BA%E6%BA%96id%E7%85%A7%E5%90%88)（確認時500円、正式なストア表示に従います）。Python CLI・ローカルstdio MCP・サンプル・仕様書。購入は人の承認または明示的事前委任と予算内に限ります。

English: a sanitized fictional two-page trace showing duplicate, missing and unexpected IDs despite equal unique counts. Actual local CLI output, no network calls. This free example is not the paid executable or a completeness guarantee. Specific client compatibility and automated purchase are unverified.
