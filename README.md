# Lark API Reference Scraper

Lark Open PlatformのAPIリファレンスドキュメントをスクレイピングしてMarkdown形式で保存するツールです。取得したMarkdownファイルはClaude Codeのlibrary-mcpと統合することで、プログラム開発時にLark APIリファレンスを簡単に検索・参照できます。

## 特徴

- **包括的な収集**: Larkの全APIドキュメント（31セクション、291ページ）を自動収集
- **Markdown変換**: HTML→Markdown自動変換
- **メタデータ付与**: タイトル、URL、セクション、更新日をYAML frontmatterとして保存
- **Claude Code統合**: library-mcpでClaude Codeから直接検索可能
- **再実行対応**: 既存ファイルスキップ機能で重複を防止
- **エラーハンドリング**: 自動リトライ、進捗ログ出力

## 取得済みデータ

このリポジトリには既に**291ページ**のLark APIリファレンスが含まれています：

```text
docs/
├── client-api/              (80ページ)
├── developer-guides/        (16ページ)
├── mcp/                     (8ページ)
└── server-api-*/           (26セクション、195ページ)
    ├── server-api-lark-card/
    ├── server-api-messaging/
    ├── server-api-contacts/
    ├── server-api-calendar/
    ├── server-api-group-chat/
    └── ...
```

## Claude Codeでの使い方

### 1. library-mcpの統合

既にこのプロジェクトではlibrary-mcpが設定済みです。以下のコマンドで確認できます：

```bash
claude mcp list
```

`library-mcp: ✓ Connected` と表示されていれば使用可能です。

### 2. API検索方法

Claude CodeのチャットでLark APIについて質問すると、library-mcpが自動的にドキュメントを検索します：

**例：**

- 「Larkでメッセージを送信するAPIは？」
- 「カレンダーイベントを作成する方法を教えて」
- 「グループチャットのAPIパラメータを確認したい」

### 3. Markdownファイルの構造

各ファイルには以下のメタデータが含まれています：

```markdown
---
title: Get user_access_token
url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/authentication-management/access-token/get-user-access-token
section: server-api-calendar
last_updated: Last updated on 2025-06-09
---

# Get user_access_token

OAuth token API for acquiring the `user_access_token`...

## Request

HTTP Method: POST
HTTP URL: https://open.larksuite.com/open-apis/authen/v2/oauth/token
...
```

## スクレイピングの再実行

最新のドキュメントを取得したい場合：

### セットアップ

```bash
# 依存パッケージのインストール
pip install -r requirements.txt

# Playwrightブラウザのインストール
playwright install chromium
```

### 実行方法

```bash
# Phase 1: URL収集（既存URLを避けて新規URLのみ収集）
python scraper_phase1_resume.py

# Phase 2: 新規URLのみスクレイピング
python scraper_phase2_new.py
```

**オプション：**

```bash
# 全ドキュメントを最初から取得（既存ファイルは自動スキップ）
python scraper.py --skip-existing

# ブラウザを表示して実行（デバッグ用）
python scraper.py --no-headless
```

## 設定ファイル (config.yaml)

```yaml
settings:
  page_load_timeout: 10000    # ページ読み込みタイムアウト (ms)
  request_delay: 1.0           # リクエスト間隔 (秒) - サーバー負荷軽減
  max_retries: 3               # 最大リトライ回数
  skip_existing: true          # 既存ファイルをスキップ（重複防止）
  headless: true               # ヘッドレスモード
  output_dir: docs             # 出力ディレクトリ
```

## 追加のAPIドキュメント取得方法

library-mcpで検索しても必要な情報が見つからない場合、以下の手順で追加でスクレイピングできます：

### 1. 不足しているセクションを特定

Claude Codeで検索しても見つからないAPIがある場合、[Lark Open Platform](https://open.larksuite.com/document/)で該当ドキュメントを確認します。

### 2. config.yamlにセクションを追加

不足しているAPIのエントリーポイントURLを`config.yaml`に追加します：

```yaml
base_urls:
  # 既存のセクション...

  # 新規追加するセクション
  - url: https://open.larksuite.com/document/[パス]
    section: server-api-[セクション名]
```

**例（Bitable APIを追加した場合）:**

```yaml
  # Server API - Bitable (Base)
  - url: https://open.larksuite.com/document/uAjLw4CM/ukTMukTMukTM/reference/bitable-v1/app-table-record/create
    section: server-api-bitable
```

### 3. 新規URLを収集（Phase 1）

既存のURLを避けて新規URLのみを収集します：

```bash
python scraper_phase1_resume.py
```

これにより`url_list_new.json`に新規URLのみが保存されます。

### 4. 新規URLをスクレイピング（Phase 2）

```bash
python scraper_phase2_new.py
```

新規URLのみがスクレイピングされ、`docs/`ディレクトリに保存されます。

### 5. 結果確認

```bash
# 新規セクションのファイルを確認
ls -la docs/server-api-[セクション名]/

# library-mcpの接続を確認
claude mcp list
```

library-mcpは自動的に新しいファイルをインデックスするため、再起動不要です。

### よくある追加セクション例

- **Bitable (Base)** - データベース/テーブル操作（既に追加済み✅）
- **Drive** - ファイル管理
- **Wiki** - ナレッジベース
- **Search** - 検索機能
- **Sheets** - スプレッドシート操作

## トラブルシューティング

### library-mcpが接続できない

```bash
# library-mcpを再追加
claude mcp add library-mcp -- uv --directory /tmp/library-mcp run main.py /Users/[ユーザー名]/Desktop/project/lark-apireference/docs
```

### Playwrightのインストールエラー

```bash
# ブラウザの再インストール
playwright install --force chromium
```

### コンテンツが取得できない

- `--no-headless` オプションでブラウザを表示して動作確認
- `config.yaml` の `page_load_timeout` を増やす
- ネットワーク接続を確認

## ファイル構成

- `scraper.py` - メインスクレイパー（フルスクレイピング）
- `scraper_phase1_resume.py` - URL収集のみ（重複回避）
- `scraper_phase2.py` - 既存URLリストからスクレイピング
- `scraper_phase2_new.py` - 新規URLのみスクレイピング
- `config.yaml` - スクレイパー設定
- `url_list.json` - 収集済みURL（313個）
- `docs/` - 取得済みMarkdownファイル（291個）

## 技術仕様

- **スクレイピング**: Playwright（動的コンテンツ対応）
- **HTML→Markdown変換**: html2text
- **ナビゲーション除去**: BeautifulSoup4でクリーンアップ
- **検索統合**: library-mcp（Claude Code MCP server）

## 注意事項

- このツールは個人的な学習・開発用途を想定しています
- スクレイピングの頻度には注意し、Larkのサーバーに過度な負荷をかけないでください
- `config.yaml` の `request_delay` を適切に設定してください（推奨: 1秒以上）
- 取得したLarkのドキュメントはLarkの利用規約に従ってください

## ライセンス

このツールはMITライセンスで提供されます。ただし、取得したLarkのドキュメントはLarkの利用規約に従ってください。

## 統計情報

- **総ページ数**: 311個（Base追加後）
- **総URL数**: 335個
- **セクション数**: 32個（Bitable含む）
- **最終更新日**: 2025-10-29

### 取得済みセクション一覧

- Client API (80ページ)
- Developer Guides (16ページ)
- Server API - 26セクション (195ページ)
  - Messaging, Calendar, Contacts, Tasks, Bitable, etc.
- MCP (8ページ)
