# AIバッチ分割プランナー — 架空の実行例
JSONレコードを、件数・指定のUTF-8配列バイト数・任意の推定トークン上限に合わせて小分けに計画するローカルツールです。連続グループを分割しません。以下は架空データで実際に得た v0.1.0 の結果です。実行用本体・有料ソースは含みません。

## 入力例
```json
{
  "limits": {
    "max_bytes": 95,
    "max_records": 3,
    "max_estimated_tokens": 55,
    "reserve_estimated_tokens": 10
  },
  "include_payload": true,
  "records": [
    {
      "value": {
        "id": "A",
        "text": "資料一"
      },
      "group": "a",
      "estimated_tokens": 14
    },
    {
      "value": {
        "id": "B",
        "text": "資料二"
      },
      "group": "a",
      "estimated_tokens": 14
    },
    {
      "value": {
        "id": "C",
        "text": "資料三"
      },
      "estimated_tokens": 20
    },
    {
      "value": {
        "id": "D",
        "text": "資料四"
      },
      "estimated_tokens": 15
    },
    {
      "value": {
        "id": "E",
        "text": "資料五"
      },
      "estimated_tokens": 15
    }
  ]
}
```

## 実行結果
```json
{
  "version": "0.1.0",
  "authorization": "NOT_AUTHORIZED",
  "status": "PLAN_READY",
  "input_record_count": 5,
  "input_array_sha256": "b087eeb9e6a54e63e056e364958bc68457b0efb8ae0135190386d2f7a1d6e180",
  "batches": [
    {
      "batch_index": 0,
      "start_index": 0,
      "end_index_exclusive": 2,
      "record_count": 2,
      "array_utf8_bytes": 61,
      "array_sha256": "8e7535052e69004e778ba08e077a04e30c1344b82ad027da742030c76983c6c9",
      "estimated_tokens": 38,
      "values": [
        {
          "id": "A",
          "text": "資料一"
        },
        {
          "id": "B",
          "text": "資料二"
        }
      ]
    },
    {
      "batch_index": 1,
      "start_index": 2,
      "end_index_exclusive": 4,
      "record_count": 2,
      "array_utf8_bytes": 61,
      "array_sha256": "f1f87d14e9e7a8f9793528e132284bb2949268187963b836a10e94622cc7daea",
      "estimated_tokens": 45,
      "values": [
        {
          "id": "C",
          "text": "資料三"
        },
        {
          "id": "D",
          "text": "資料四"
        }
      ]
    },
    {
      "batch_index": 2,
      "start_index": 4,
      "end_index_exclusive": 5,
      "record_count": 1,
      "array_utf8_bytes": 31,
      "array_sha256": "63c6c4eb558c841e4590b8a86f38aa12695534ba0d222f20391f7ceae355c367",
      "estimated_tokens": 25,
      "values": [
        {
          "id": "E",
          "text": "資料五"
        }
      ]
    }
  ],
  "oversized_units": [],
  "payload_included": true
}
```

## 件数上限を1に下げた実行結果
グループaの2件を分割できないため、全計画を保留します。
```json
{
  "version": "0.1.0",
  "authorization": "NOT_AUTHORIZED",
  "status": "NO_PLAN",
  "input_record_count": 5,
  "input_array_sha256": "b087eeb9e6a54e63e056e364958bc68457b0efb8ae0135190386d2f7a1d6e180",
  "batches": [],
  "oversized_units": [
    {
      "start_index": 0,
      "end_index_exclusive": 2,
      "record_count": 2,
      "array_utf8_bytes": 61,
      "estimated_tokens": 38,
      "reasons": [
        "RECORD_LIMIT"
      ]
    }
  ],
  "payload_included": false
}
```

バイト数は本ツールの正規化JSON配列表現のみ。APIラッパー・変換後のサイズ・実トークン数や料金・外部送信は計測/実行しません。推定値は利用者が指定する必要があります。権限や予算を付与するツールではありません。Python CLI・local stdio MCP。Linux Python 3.12 / MCP SDK 1.29.0を検証、他OS・AIアプリ・API接続は未確認。

[商品詳細（980円・買い切り）](https://rise-lab-digital.myshopify.com/products/%E3%83%81%E3%83%A3%E3%83%83%E3%83%94%E3%83%BC%E3%81%8C%E3%81%BB%E3%81%97%E3%81%84-04-ai%E3%83%90%E3%83%83%E3%83%81%E5%88%86%E5%89%B2%E3%83%97%E3%83%A9%E3%83%B3%E3%83%8A%E3%83%BC-json%E3%82%92%E4%BB%B6%E6%95%B0-%E3%82%B5%E3%82%A4%E3%82%BA%E4%B8%8A%E9%99%90%E3%81%AB%E5%90%88%E3%82%8F%E3%81%9B%E3%81%A6%E5%88%86%E5%89%B2)

English: synthetic input and actual local output, contiguous atomic groups, array byte/count limits and user-estimated token reserve; no executable, hosted MCP, authorization or actual token counting.
