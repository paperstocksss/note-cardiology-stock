#!/usr/bin/env python3
"""Generate latest/index.html from latest/meta.json and latest/article.md for GitHub Pages."""
import html
import json
import os

repo_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
latest_dir = os.path.join(repo_dir, "latest")

with open(os.path.join(latest_dir, "meta.json"), encoding="utf-8") as f:
    meta = json.load(f)

with open(os.path.join(latest_dir, "article.md"), encoding="utf-8") as f:
    article_md = f.read()

stock_id = html.escape(meta.get("stock_id", ""))
title = html.escape(meta.get("title_recommended", ""))
hashtags = html.escape(" ".join(meta.get("hashtags", [])))
journal = html.escape(meta.get("paper", {}).get("journal", ""))
doi = html.escape(meta.get("paper", {}).get("doi", ""))
article_escaped = html.escape(article_md)

page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Latest Note Stock: {stock_id}</title>
  <style>
    body {{ font-family: -apple-system, BlinkMacSystemFont, "Hiragino Sans", sans-serif; max-width: 860px; margin: 24px auto; padding: 0 16px; line-height: 1.7; color: #1f2937; }}
    .card {{ border: 1px solid #e5e7eb; border-radius: 12px; padding: 20px; margin-bottom: 20px; background: #fff; }}
    img.eyecatch {{ width: 100%; height: auto; border-radius: 8px; display: block; margin: 12px 0; }}
    .btn {{ display: inline-block; padding: 10px 16px; background: #1e3a5f; color: #fff; text-decoration: none; border-radius: 8px; font-weight: 600; }}
    pre {{ background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 8px; padding: 16px; white-space: pre-wrap; word-break: break-word; font-size: 14px; }}
    .meta {{ color: #4b5563; font-size: 14px; }}
  </style>
</head>
<body>
  <h1>最新ストック記事（note投稿用）</h1>
  <div class="card">
    <div class="meta">
      <div><strong>stock_id:</strong> <code id="stock-id">{stock_id}</code></div>
      <div><strong>掲載誌 / DOI:</strong> {journal} / {doi}</div>
    </div>
    <h2>見出し画像（eyecatch.jpg）</h2>
    <img class="eyecatch" src="eyecatch.jpg" alt="note見出し画像" />
    <p><a class="btn" href="eyecatch.jpg" download="eyecatch.jpg">見出し画像（eyecatch.jpg）をダウンロード</a></p>
  </div>

  <div class="card">
    <h2>タイトル</h2>
    <pre id="title">{title}</pre>
    <h2>ハッシュタグ</h2>
    <pre id="hashtags">{hashtags}</pre>
  </div>

  <div class="card">
    <h2>本文（article.md）</h2>
    <pre id="article-body">{article_escaped}</pre>
  </div>
</body>
</html>
"""

with open(os.path.join(latest_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(page)

print("Generated latest/index.html for", meta.get("stock_id"))
