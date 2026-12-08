# システムアーキテクチャ
- 使用する技術やその構成について定義する文書

## 技術スタック
### バックエンド
- 言語：Python
- Webフレームワーク：FastAPI
- 実行基盤：uvicorne
- ORM(DB操作)：SQLAlchemy
- 主要ライブラリ：
  - Pydantic
  - alembic
- テストフレームワーク：pytest
- パッケージ管理：pip

### フロントエンド
- 言語：TypeScript
- Webフレームワーク：Next.js
- 同期処理：
  - Yjs
  - 実行基盤：hocuspocus
- 主要ライブラリ：
  - React
  - TipTap
- パッケージ管理：npm

### その他
- データベース：PostgreSQL
- ユーザ認証：JWT
- コンテナ化：Docker

### デプロイ
- バックエンド：FastAPI Cloud
- フロントエンド：Render
- データベース：supabase

## アーキテクチャ図

<picture>
    <source media="(prefers-color-scheme: dark)" srcset="diagrams/architecture_dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="diagrams/architecture_light.svg">
    <img alt="ER図" src="diagrams/architecture_light.svg">
</picture>

## 認証・認可
- JWTを利用したトークンベースの認証方式
- FastAPIで認証処理を行い、発行したJWTを利用して認証が必要なAPIへのアクセスを制御
- Hocuspocusへの接続時にもJWTの検証を行う
- 各ドキュメントでのユーザごとのアクセス権限も検証

## 技術選定理由
### FastAPI
- 最新のバックグラウンド開発手法の学習が目的
- 型安全やAPIドキュメントの自動生成などに魅力を感じ採用

### JWT
- 認証の実装は初めてかつミスが重大問題に発展しうるため間違えられない
- 独自で考えるのは危険と判断し公式リファレンスに掲載されたこの方法を採択

### PostgreSQL
- RDBでのアプリ構築を経験しておくべきと感じた
- シェアの多さと過去の講義での経験が活きるためPostgreSQLを採用

### Next.js / React
- よく使われる手法を学習する目的で選択
- ReactによるコンポーネントベースのUI開発の経験を積みたい

### TipTap
- リッチテキスト編集機能を実装するため
- 今回の機能を実現できる程度に拡張性が高く、ProseMirrorなどに比べ記述量を減らせる

### Yjs / Hocuspocus
- 複数ユーザによる同期編集の実現のため
- TipTapと互換性があるYjsを選択
- Yjsと互換性があり認証を組み込みやすいためhocuspocusを選択
