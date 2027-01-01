# note-cardiology-stock

循環器内科医向け note.com 論文解説記事の自動生産ストック（出荷前在庫）リポジトリです。
個人のGoogleドライブとは完全に分離されており、note公開用の記事本文・見出し画像・メタデータのみを格納しています。

## 投稿AI（Muse等）向け・最新1記事の固定URL（ログイン不要・誤認防止用）

`latest/` フォルダには**常に最新の1記事だけ**が入ります（毎朝7時に上書き更新）。

- メタ情報（タイトル・ハッシュタグ・stock_id）：`https://raw.githubusercontent.com/paperstocksss/note-cardiology-stock/main/latest/meta.json`
- 本文（noteそのまま貼り付け用）：`https://raw.githubusercontent.com/paperstocksss/note-cardiology-stock/main/latest/article.md`
- 見出し画像（16:9 JPG）：`https://raw.githubusercontent.com/paperstocksss/note-cardiology-stock/main/latest/eyecatch.jpg`

※過去の全ストック履歴は `index.json` および `stock/` フォルダに保存されています。

## ストック一覧（新しい順）

| 日付 (JST) | テーマ | 掲載誌 | 論文・タイトル | 素材フォルダ |
| :--- | :--- | :--- | :--- | :--- |
| 2027-01-02 | 心不全（HFpEF）×GLP-1/GIP受容体作動薬 | JAMA | 肥満・糖尿病合併HFpEF（約9.8万人解析）：セマグルチド42%減（HR 0.58）・チルゼパチド58%減（HR 0.42）・直接比較は有意差なし（HR 0.86） | [stock/2027-01-02_jama_hfpef_semaglutide_tirzepatide](./stock/2027-01-02_jama_hfpef_semaglutide_tirzepatide) |
| 2027-01-01 | 予防循環器×帯状疱疹ワクチン | European Heart Journal | 帯状疱疹ワクチン×心血管予防（127万人解析）：全体23%減（HR 0.77）・MACE/心不全26%減・最大8年持続 | [stock/2027-01-01_ehj_zoster_vaccine_cvd](./stock/2027-01-01_ehj_zoster_vaccine_cvd) |
| 2026-12-31 | 高血圧×降圧薬の服用タイミング（朝vs就寝前） | JAMA | BedMed試験（3,357人RCT）：朝vs就寝前で心血管イベント・安全性とも差なし（aHR 0.96） | [stock/2026-12-31_jama_bedmed_bp_timing](./stock/2026-12-31_jama_bedmed_bp_timing) |
| 2026-12-30 | 食事・減塩（代替塩）×脳卒中再発・死亡予防 | JAMA Cardiology | SSaSS試験（1.5万人RCT）：代替塩で脳卒中再発14%減・脳出血30%減・全死亡12%減 | [stock/2026-12-30_jamacardio_salt_substitute_stroke](./stock/2026-12-30_jamacardio_salt_substitute_stroke) |
| 2026-12-30 | 運動習慣×高血圧・糖尿病・循環器予防 | Circulation | 週末まとめ運動（約9万人解析）：264疾患リスク低下＆毎日運動と差なし | [stock/2026-12-30_circulation_weekend_warrior_cvd](./stock/2026-12-30_circulation_weekend_warrior_cvd) |
| 2026-12-29 | 心房細動×コーヒー | JAMA | DECAF試験：「不整脈があるならコーヒーは禁止」はもう古い？ | [stock/2026-12-29_jama_decaf_coffee_afib](./stock/2026-12-29_jama_decaf_coffee_afib) |
