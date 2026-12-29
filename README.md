# note-cardiology-stock

循環器内科医向け note.com 論文解説記事の自動生産ストック（出荷前在庫）リポジトリです。
個人のGoogleドライブとは完全に分離されており、note公開用の記事本文・見出し画像・メタデータのみを格納しています。

## 投稿AI（Muse等）向け・読み取り方法（ログイン不要）

1. まずインデックスJSONを取得します：
   - `https://raw.githubusercontent.com/paperstocksss/note-cardiology-stock/main/index.json`
2. `latest_stock_id`（または指定日の `stock_id`）に対応する各URLから素材を取得します：
   - `meta_url`（`meta.json`：推奨タイトル・ハッシュタグ・X告知文・論文情報）
   - `article_url`（`article.md`：note本文そのまま貼り付け用・表崩れなし）
   - `eyecatch_url`（`eyecatch.jpg`：16:9のnote見出し画像）

## ストック一覧

| 日付 (JST) | テーマ | 掲載誌 | 論文・タイトル | 素材フォルダ |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-29 | 心房細動×コーヒー | JAMA | DECAF試験：「不整脈があるならコーヒーは禁止」はもう古い？ | [stock/2026-12-29_jama_decaf_coffee_afib](./stock/2026-12-29_jama_decaf_coffee_afib) |
| 2026-12-30 | 運動習慣×高血圧・糖尿病・循環器予防 | Circulation | 週末まとめ運動（約9万人解析）：264疾患リスク低下＆毎日運動と差なし | [stock/2026-12-30_circulation_weekend_warrior_cvd](./stock/2026-12-30_circulation_weekend_warrior_cvd) |
