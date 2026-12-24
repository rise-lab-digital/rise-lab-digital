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

ARCHIVED_ONLYは旧版を根拠として使用する許可ではありません。最新版の判定、内容の真偽・承認、意味検索、PDF/Wordの直接解析、外部送信は行いません。機密資料をAIクライアントに渡す前に利用条件を確認してください。Linux Python 3.12およびMCP SDK 1.29.0で確認、他OS・個別AIアプリ・実購入配信未確認。

[製品ページ（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-03-ai%E8%B3%87%E6%96%99%E6%A4%9C%E7%B4%A2-%E6%A0%B9%E6%8B%A0%E3%83%8A%E3%83%93-%E7%8F%BE%E8%A1%8C%E7%89%88%E3%81%A8%E6%97%A7%E7%89%88%E3%82%92%E5%88%86%E3%81%91%E3%81%A6%E8%A9%B2%E5%BD%93%E8%A1%8C%E3%82%92%E6%A4%9C%E7%B4%A2)
