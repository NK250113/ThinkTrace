# API設計
- 提供するAPIの種類やルールを定義する文書

## API一覧
| メソッド | エンドポイント | 内容 |
| --- | --- | --- |
| POST | /api/auth/resister | ユーザ情報を仮登録 |
| POST | /api/auth/resister/verify | 本人確認をして登録 |
| POST | /api/auth/resister/resend | 本人確認メールを再送信 |
| POST | /api/auth/unresister | 登録を解除する |
| POST | /api/auth/login | ログインする |
| POST | /api/auth/logout | ログアウトする |
| POST | /api/auth/refresh | アクセストークンのリフレッシュ |
| POST | /api/auth/email/change | メールアドレスの仮変更 |
| POST | /api/auth/email/verify | アドレス変更確定用メールを送信 |
| POST | /api/auth/password/forgot | パスワード変更メールを送信 |
| POST | /api/auth/password/reset | パスワードを変更 |
| GET | /api/auth/me | ユーザの認証関連情報を取得 |
| GET | /api/users/me | ユーザの基本的な情報を取得 |
| PATCH | /api/users/name/change | ユーザ名を変更 |
| GET | /api/users/setting | ユーザ設定を取得 |
| PATCH | /api/users/setting | 設定を変更 |
| GET | /api/note/{id} | 特定のノートを取得 |
| PATCH | /api/note | ノートの情報を変更 |
| POST | /api/note | ノートを作成 |
| DELETE | /api/note | ノートを削除 |
| GET | /api/note/commit | ノートのコミット一覧を取得 |
| POST | /api/note/commit | ノートをコミット |
| GET | /api/note/search | タグでAND検索して、その中で自身が関係するノートを全て取得 |
| GET | /api/tag | 特定のノートに付いたタグを全て取得 |
| POST | /api/tag | ノートにタグを付与 |
| DELETE | /api/tag | ノートからタグを削除 |
| GET | /api/privtags | ノートに付いた自身の秘匿タグを全て取得 |
| POST | /api/privtags | ノートに秘匿タグを付与 |
| DELETE | /api/privtags | ノートから秘匿タグを削除 |
| GET | /api/tag/all-tags | 指定した複数のノートで使われているタグを全て取得 |
| GET | /api/diff | 特定の2地点での状態と差分を取得 |

## 認証・認可の仕組み
- 基本的に全てのAPIは依存関係によるユーザ認証を行う
- JWTを用いたトークン方式で認証する
- ユーザ登録やメールアドレス変更の際は内容を入力してから本人確認メールを送信する
- パスワード変更は変更用リンクをメールで送信する