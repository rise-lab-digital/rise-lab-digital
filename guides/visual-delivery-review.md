# AIで作成した写真・ポスターの納品前チェック / Visual delivery review

AIで画像を作り直すだけでは、価格・日時・予約条件が変わったり、実際の商品写真が別の画像になったりする場合があります。修正前に確認基準を固定し、修正後も同じ基準で確認すると、何を見直すべきか明確になります。

## 作成・修正の手順

1. 目的（実物紹介、イメージ画像、イベント案内など）を明記する。実物紹介には許諾のある実際の写真を使用し、原本を変更せず保存する。
2. 掲載必須の事実を原資料から抜き出す。金額、日付・時刻、対象商品、予約の締切、条件を区別する。
3. ポスターでは価格、必要条件、読み順、余白、背景との対比、文字の大きさを確認する。写真では光・色・意図しない反復・現物との一致を確認する。意図的な影や規則的な模様を機械的に欠陥と決めつけない。
4. 修正内容を指定する。文字・レイアウトの修正で済む場合は元写真を再生成しない。生成した画像は実物を撮った写真として扱わない。
5. 元資料と修正後の文字を照合し、原本と出力ファイルを分離して保存する。最終表示を人が確認する。数値一致やハッシュ一致だけでは正しさを保証できない。

## 実務例（すべて架空）

イベント案内：参加費980円、12月28日14時開始、予約は前日19時まで。文字を読みやすくしながら、金額や予約条件を勝手に変更しない。内容ごとに確認し、写真を使用する場合は原写真と照合する。

## 関連する販売中のローカルツール

- [AI根拠チェッカー](https://rise-lab-digital.myshopify.com/products/ai%E6%A0%B9%E6%8B%A0%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E8%AD%B0%E4%BA%8B%E9%8C%B2-%E5%A0%B1%E5%91%8A%E6%9B%B8%E3%81%AE%E6%95%B0%E5%AD%97-%E6%97%A5%E4%BB%98%E3%82%92%E5%85%83%E8%B3%87%E6%96%99%E3%81%A8%E7%85%A7%E5%90%88)：原資料とテキストの数字・日付を照合（画像やPDFから自動OCRする機能ではありません）。
- [AI納品ZIP・成果物照合ゲート](https://rise-lab-digital.myshopify.com/products/ai%E7%B4%8D%E5%93%81zip-%E6%88%90%E6%9E%9C%E7%89%A9%E7%85%A7%E5%90%88%E3%82%B2%E3%83%BC%E3%83%88-%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E4%B8%8D%E8%B6%B3-%E4%BD%99%E5%88%86-%E4%B8%8D%E4%B8%80%E8%87%B4%E3%82%92%E6%A4%9C%E6%9F%BB)：独立管理した納品一覧とファイルの過不足・サイズ・指定SHA256を確認。
- [AIワークフロー完了照合チェッカー](https://rise-lab-digital.myshopify.com/products/ai%E3%83%AF%E3%83%BC%E3%82%AF%E3%83%95%E3%83%AD%E3%83%BC%E5%AE%8C%E4%BA%86%E7%85%A7%E5%90%88%E3%83%81%E3%82%A7%E3%83%83%E3%82%AB%E3%83%BC-%E5%BF%85%E9%A0%88%E5%B7%A5%E7%A8%8B-%E4%BE%9D%E5%AD%98%E9%A0%86%E5%BA%8F-%E6%9C%80%E7%B5%82%E8%A8%98%E9%8C%B2%E3%82%92%E7%82%B9%E6%A4%9C)：必須工程と最終記録を照合。

いずれも画像編集・生成、自然さ判定、法的保証、購入権限の付与は行いません。購入・外部送信は人の承認または明示的な委任範囲で行ってください。各商品の対応環境や仕様は最新の商品ページで確認してください。

[商品一覧](https://rise-lab-digital.myshopify.com/collections/all)

English summary: Preserve authorized source photos; fix layout and text without changing prices, dates, or terms. Compare against independent source facts and a delivery checklist. The linked tools support checks on structured text, file manifests, and workflow records, not OCR or image generation.
