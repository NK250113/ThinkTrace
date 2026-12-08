# 実装内容
- 開発・実装におけるルールや方針を定義する文書

## レイヤー構成
### 基本構成
```text
ThinkTrace/
├── backend/
├── frontend/
├── docs/
│
├── README.md
├── LICENSE
└── THIRD-PARTY-LICENSES
```
- backend/, frontend/：後述
- docs/：本アプリのドキュメントを配置
- README.md：本アプリの概要と各ドキュメントへのリンクなどを掲載
- LICENCE：本アプリ自体のライセンス表示
- THIRD-PARTY-LICENSES

### バックエンド構成
```text
backend/
├── app/
│   ├── feature/
│   │   ├── users/
│   │   │   ├── routes.py
│   │   │   ├── schemas.py
│   │   │   ├── deps.py
│   │   │   ├── service.py
│   │   │   ├── repository.py
│   │   │   └── exceptions.py
│   │   │
│   │   ├── auth/
│   │   ├── think/
│   │   └── trace/
│   │
│   ├── core/
│   │   ├── schemas/
│   │   │   └── error.py
│   │   │   └── security.py
│   │   ├── database.py
│   │   ├── models.py
│   │   ├── config.py
│   │   ├── security.py
│   │   └── responses.py
│   │
│   ├── main.py
│   └── __init__.py
│
├── tests/
│   ├── test_users.py
│   └── test_auth.py
│   ├── test_memo.py
│   └── test_trace.py
│
├── requirements.txt
├── pyproject.toml
├── .env
└── Dockerfile
```
#### app
- アプリの処理を定義する
- 実行時はmain.pyを呼び出し

##### feature
- この中で機能ごとにAPIを定義する
- authでは認証を、usersでは他のユーザ関連の処理を定義
- 他はWebのルーティングに合わせて命名、分割
- usersの中身は以下の通り
  - routes.py：APIの受信と送信をする窓口
  - service.py：routes.pyから呼ばれる、API処理においてビジネスロジックを担当
  - repository.py：service.pyから呼ばれる、DBの操作を担当
  - schemas.py：主にここで使うデータ構造を定義
  - exceptions.py：ここで使う独自エラーを定義
  - deps.py：依存関係があればここに定義、不正な実行を自動的に排除する
- 今回はusersを例に書いたが、他も同様の内部構成になっている

##### core
- アプリ全体で使う処理を記述
- 中は以下の通り
  - database.py：データベースとの接続や設定を行う
  - models.py：DBで使うデータ構造をクラスで定義
  - config.py：.envを読み込んでPythonで使えるようにする
  - security.py：セキュリティ関連の一般的な処理を定義
  - schemas/security.py：この処理で使うデータ型を定義
  - exception_handler.py：featureで定義したエラーをエラーハンドラに登録
  - schemas/error.py：共通のエラー型を定義
  - responses.py：FastAPIのレスポンス定義を簡略化する

#### tests
- 各APIのテストを記述
- 内容は~/docs/tests.mdに別記

#### その他
- alembic/, alembic.ini：Pythonで定義したDB構成をSQLで構築し直す
- requirements.txt：必要ライブラリの一覧
- pyproject.toml：プロジェクトの環境を記述
- .env：外部公開しない秘密情報・設定

### フロントエンド構成
```text
frontend
├── public/
│
├── src/
│   ├── api/
│   │   ├── generated.ts
│   │   ├── client.ts
│   │   └── auth.ts
│   │
│   ├── app/
│   │   ├── 各種フォルダ/
│   │   ├── page.ts
│   │   ├── layout.ts
│   │   └── globals.css
│   │
│   ├── shared/
│   │   ├── components/
│   │   ├── hooks.ts
│   │   ├── service.ts
│   │   └── utils.ts
│   │
│   └── feature/
│       ├── main/
│       ├── auth/
│       └── editor/
│
├── lib/
│   ├── utils/
│   ├── yjs/
│   └── hocuspocus/
│
├── package.json
└── next.config.ts
```
#### api
- APIとの連携について記述
- generated.ts：バックエンドでの型定義などを自動で翻訳
- client.ts：APIがどこにあるかなどを記載
- auth.ts：権限を扱うAPIの操作はここで定義

#### app
- ルーティングと画面構成を定義
- layout.tsとglobals.cssが全体に適応される
- 各所のpage.ts：ページの構成を定義

#### src
- アプリの処理を定義する
##### shared
- アプリ全体で使う処理を記述
- 中は以下の通り
  - components/使用する部品を定義
  - hooks.ts：componentsでのハンドラなどの処理を定義
  - service.ts：axiosを用いてAPIを呼び出す
  - utils.ts：この流れと関係のない一般的な処理

##### feature
- この中で機能ごとに実装
- 似た機能を持つものごとに区分
- 中身は基本的にsharedと同じ
- editorは特殊な構造になっている
  - 作成後に追加

##### lib
- コンポーネントと関係のない処理
- yjs/, hocuspocus/：YjsやHocuspocusの処理

## コーディングルール
- 各ファイルの責務は上記の構成に従う
- APIの送受信で使うデータはスキーマを定義する
  - バリデーションチェックもそこで実施
- エラーハンドリングはフレームワークを利用し自作しない

## 設定管理
- 環境依存の設定値は.envファイルに書き、Gitリポジトリにコミットしない
- この値はソースコードに直接記述しない
- テスト用の設定なども.test.envなどを作成し管理する