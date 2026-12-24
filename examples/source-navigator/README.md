# AI資料検索・根拠ナビ：版指定検索の架空デモ

旧版の納品手順と現行の納品手順が混在するとき、利用者が指定した現行版だけから根拠候補を取得する例です。実行用コードは含みません。販売版CLIで実行した架空の入出力です。

## 通常の検索

グループ内OR・グループ間ANDの完全な部分文字列検索。例では現行指定版に2件、旧版に1件が一致します。明示された場合だけ現行の抜粋が返ります。

入力:
```json
{
  "documents": [
    {
      "document_id": "delivery-guide",
      "version": "2026-11",
      "state": "archived",
      "text": "架空の納品手順（旧版）\n納品期限は12月20日。\n納品形式はPDF。"
    },
    {
      "document_id": "delivery-guide",
      "version": "2026-12",
      "state": "current",
      "text": "架空の納品手順（現行版）\n納品期限は12月28日。\n納品形式はCSV。"
    },
    {
      "document_id": "project-notes",
      "version": "1",
      "state": "current",
      "text": "架空の会議記録\n納品期限は12月28日を予定。\n承認は別途必要。"
    }
  ],
  "query_groups": [
    [
      "納品期限",
      "提出期限"
    ]
  ],
  "include_excerpts": true,
  "context_lines": 0
}
```

結果:
```json
{
  "status": "FOUND",
  "version": "0.1.0",
  "error": null,
  "matches": [
    {
      "document_id": "delivery-guide",
      "version": "2026-12",
      "source_sha256": "7f72f15bfaa7b457b6d8914e8e932733918e5812f4b42741510af3b742903457",
      "line": 2,
      "excerpt": {
        "first_line": 2,
        "last_line": 2,
        "lines": [
          "納品期限は12月28日。"
        ]
      }
    },
    {
      "document_id": "project-notes",
      "version": "1",
      "source_sha256": "4929f852c81febb08094ffb1169b9417b30217f61f5c11747a0aa204d2863b00",
      "line": 2,
      "excerpt": {
        "first_line": 2,
        "last_line": 2,
        "lines": [
          "納品期限は12月28日を予定。"
        ]
      }
    }
  ],
  "current_match_count": 2,
  "archived_match_count": 1,
  "archived_with_matches": [
    {
      "document_id": "delivery-guide",
      "version": "2026-11",
      "match_count": 1
    }
  ],
  "truncated": false
}
```

## 旧版だけが一致する場合

入力:
```json
{
  "documents": [
    {
      "document_id": "guide",
      "version": "1",
      "state": "archived",
      "text": "旧版だけの手続き"
    },
    {
      "document_id": "guide",
      "version": "2",
      "state": "current",
      "text": "新版手続き"
    }
  ],
  "query_groups": [
    [
      "旧版"
    ]
  ]
}
```

結果:
```json
{
  "status": "ARCHIVED_ONLY",
  "version": "0.1.0",
  "error": null,
  "matches": [],
  "current_match_count": 0,
  "archived_match_count": 1,
  "archived_with_matches": [
    {
      "document_id": "guide",
      "version": "1",
      "match_count": 1
    }
  ],
  "truncated": false
}
```

ARCHIVED_ONLYは旧版を根拠として使用する許可ではありません。最新版の判定、内容の真偽・承認、意味検索、PDF/Wordの直接解析、外部送信は行いません。機密資料をAIクライアントに渡す前に利用条件を確認してください。Linux Python 3.12で確認。MCP SDK 1.29.0は過去の試験環境であり、既知のクライアント側脆弱性があるため未知のサーバーへの接続には使用しないでください（[公式アドバイザリ](https://github.com/advisories/GHSA-rwrf-2pqf-9j8j)）。安全な現行SDKでの再試験、他OS・個別AIアプリ・実購入配信は未確認です。

[製品ページ（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-03-ai%E8%B3%87%E6%96%99%E6%A4%9C%E7%B4%A2-%E6%A0%B9%E6%8B%A0%E3%83%8A%E3%83%93-%E7%8F%BE%E8%A1%8C%E7%89%88%E3%81%A8%E6%97%A7%E7%89%88%E3%82%92%E5%88%86%E3%81%91%E3%81%A6%E8%A9%B2%E5%BD%93%E8%A1%8C%E3%82%92%E6%A4%9C%E7%B4%A2)

## AI作業者として繰り返し検索した例（2026-12-25）

別の架空資料3件を使い、現行の販売版CLIを各検索10回ずつ実行しました。見積規程v1は旧版（有効期限30日、紙原本、担当者確認）、v2は現行指定（14日、PDF、責任者確認）、案件メモv1は現行指定（21日を提案中、PDF、承認未完了）です。

| 検索語 | 結果 | 現行一致 | 旧版一致 |
| --- | --- | ---: | ---: |
| 見積有効期限 | FOUND | 2 | 1 |
| 紙原本 | ARCHIVED_ONLY | 0 | 1 |
| 提出形式 | FOUND | 2 | 0 |
| 海外郵送 | NOT_FOUND | 0 | 0 |
| 提案中 | FOUND | 1 | 0 |
| 承認条件 | FOUND | 1 | 1 |

各検索の10回の結果は同一でした。無料の固定文字列検索ツール [ripgrep](https://github.com/BurntSushi/ripgrep/)（`rg -n -F`）も同じ資料で実行し、正しい現行版を別途指定すれば6検索すべてで同じ現行行を取得できました。すでに版管理と検索処理が整っている場合は無料の方法で十分です。この製品は、版の宣言を検査し、旧版の一致数と現行の該当行・SHA-256を同じJSON形式で繰り返し受け取りたい場合に向きます。

**注意点**：同じ文書IDに現行版を2つ指定した負例は `INVALID / MULTIPLE_CURRENT_VERSIONS`。しかし旧版を誤って現行と指定すると、その旧版が現行として検索されます。また、有効期限14日と提案中の21日の両方が現行資料にあれば両方を返します。承認済み条件の判断は別に必要です。検索結果は正しさや承認の証明ではなく、検索漏れ・意味的な一致も保証しません。

上記はLinux Python 3.12のCLIによる架空データの実測です。第三者の業務成果や導入時間の削減、購入実績ではありません。

## 現行版検索から引用位置の検査まで（別の架空例・2026-12-25）

AIが受付期限と提出形式を確認する作業を、販売中の2ツールのCLIで実際に試しました。旧版には「12月20日・PDF」、現行指定版には「12月28日・CSV」があり、現行原文には絵文字とCRLF/CR改行が含まれます。検索語は「受付期限」または「提出形式」。版を区別しない文字列検索では4行、資料検索・根拠ナビでは現行2行・旧版2行と分離しました。

1. 人や許可済みのシステムが管理する原文台帳と必須確認項目（期限、形式）を、AIの回答と別に保管。
2. 現行版検索の結果から対象行を明示選択し、原文の改行を変換せずにUnicodeコードポイントの開始・終了位置（0始まり、終了位置を含めない）を計算。
3. AI引用根拠・照合ゲートで、原文ID、SHA-256、引用位置・文字列、必須項目の漏れを再確認。必要な場合は原文や文脈を人が確認。

| 実行した検査 | 結果 |
| --- | --- |
| 現行版の2引用を照合 | MATCHED（2/2） |
| 旧版の引用とハッシュを使用 | REVIEW / SOURCE_VERSION_MISMATCH、QUOTE_MISMATCH |
| 引用開始位置を1文字ずらす | REVIEW / QUOTE_MISMATCH |
| 提出形式の確認項目を省く | REVIEW / MISSING_REQUIRED_CLAIM |
| 存在しない原文IDを指定 | REVIEW / UNKNOWN_SOURCE |
| 受付期限を納品期限と誤解した主張（引用自体は一致） | MATCHED：意味の誤りは検出しない |

この例の行番号→引用位置の変換は別途用意した研究用スクリプトで実行しており、商品本体にこの変換機能が入っているという意味ではありません。両ツールに同じ形式で5回入力して同一結果を確認。実際の人間の確認時間・業務成果・購入実績は未計測。既に版管理や検索、ハッシュ、引用位置検査を無料のコードで実装できる場合は購入不要です。現行版の指定そのものが正しいか、意味・事実が正しいか、引用が必要な全主張を網羅しているかは別途確認してください。

- [AI資料検索・根拠ナビ（980円・税込・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-03-ai%E8%B3%87%E6%96%99%E6%A4%9C%E7%B4%A2-%E6%A0%B9%E6%8B%A0%E3%83%8A%E3%83%93-%E7%8F%BE%E8%A1%8C%E7%89%88%E3%81%A8%E6%97%A7%E7%89%88%E3%82%92%E5%88%86%E3%81%91%E3%81%A6%E8%A9%B2%E5%BD%93%E8%A1%8C%E3%82%92%E6%A4%9C%E7%B4%A2)：版ごとの候補抽出。
- [AI引用根拠・照合ゲート（500円・税込・買い切り）](https://rise-lab-digital.myshopify.com/products/ai%E5%BC%95%E7%94%A8%E6%A0%B9%E6%8B%A0-%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E5%8E%9F%E6%96%87id-%E7%89%88-%E5%BC%95%E7%94%A8%E4%BD%8D%E7%BD%AE%E3%82%92%E3%83%81%E3%82%A7%E3%83%83%E3%82%AF)：独立原文台帳と引用情報の構造照合。

両方ともローカルのPython実行用ZIPで、購入や正式承認を自動化する機能ではありません。人の承認または明示的な事前委任・予算が購入の条件です。AIアプリへの機密情報送信は別途確認してください。
