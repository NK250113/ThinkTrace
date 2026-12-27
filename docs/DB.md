# データベース設計
- 構築するデータベースの設計を定義する文書

## ER図
<picture>
    <source media="(prefers-color-scheme: dark)" srcset="diagrams/ERDiagram_dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="diagrams/ERDiagram_light.svg">
    <img alt="ER図" src="diagrams/ERDiagram_light.svg">
</picture>

## テーブル設計
### users
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| id | UUID | ✕ | ✕ | ─ | 主キー |
| password | VARCHAR(255) | ◯ | ✕ | ─ | ハッシュ化したパスワード |
| name | VARCHAR(20) | ◯ | ✕ | ─ | 表示用のユーザ名 |
| email | VARCHAR(255) | ✕ | ✕ | 正しい形式 | メールアドレス、招待時IDとしても使用 |

- 主キー：id

### notes
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| id | UUID | ✕ | ✕ | ─ | 主キー |
| author_id | UUID | ◯ | ✕ | users.idに存在 | オーナーユーザの外部キー |
| name | VARCHAR(100) | ◯ | ✕ | ─ | ノートの名前 |
| contens | JSONB | ◯ | ✕ | ─ | 最新のノートの状況 |
| common_auth | ENUM | ◯ | ✕ | ─ | 第三者の権限 |
| created_at | DATETIME | ◯ | ✕ | ─ | 作成日時(表示用) |
| updated_at | DATETIME | ◯ | ✕ | ─ | 最新のコミット日時 |

- id
- インデックス：user_id
- authは閲覧者、編集者、管理者などから選択

### commits
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| id | UUID | ✕ | ✕ | ─ | 主キー |
| note_id | UUID | ◯ | ✕ | notes.idに存在 | コミットされたノートの外部キー |
| name | VARCHAR(100) | ◯ | ✕ | ─ | コミット名 |
| diff | JSONB | ◯ | ✕ | ─ | 一つ新しいコミットとの差分 |
| created_at | DATETIME | ◯ | ✕ | ─ | 作成日時(表示用) |

- 主キー：id

### tags
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| id | UUID | ✕ | ✕ | ─ | 主キー |
| tag | VARCHAR(50) | ✕ | ✕ | ─ | 存在する全てのタグ |

- 主キー：id
- タグは重複が多いかと思いメモリ削減のため別テーブルで保存

### pub_tags
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| note_id | UUID | ◯ | ✕ | notes.idに存在 | タグが付けられるノートの外部キー |
| tag_id | UUID | ◯ | ✕ | tags.idに存在 | タグの外部キー |

- 主キー：note_id

### priv_tags
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| user_id | UUID | ◯ | ✕ | users.idに存在 | 秘匿タグを付けたユーザの外部キー |
| note_id | UUID | ◯ | ✕ | notes.idに存在 | ノートの外部キー |
| tag_id | UUID | ◯ | ✕ | tags.idに存在 | タグの外部キー |

- 主キー：user_id, note_id

### guests
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| user_id | UUID | ◯ | ✕ | users.idに存在 | 招待されたユーザの外部キー |
| note_id | UUID | ◯ | ✕ | notes.idに存在 | noteの外部キー |
| auth_type | ENUM | ◯ | ✕ | ─ | 与えられた権限 |

- 主キー：note_id, user_id
- インデックス：user_id
- auth_typeは閲覧者、編集者、管理者などから選択

### settings
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| user_id | UUID | ✕ | ✕ | users.idに存在 | ユーザの外部キー |
| language | ENUM | ◯ | ◯ | ─ | 言語を何にするか |
| dark_mode | boolean | ◯ | ✕ | ─ | ダークモードか |
| color | CHAR(6) | ◯ | ✕ | 数字かA-Fまでの6文字 | アクセントカラー |

- 主キー：user_id

### refresh_token
| カラム名 | データ型 | 重複 | NULL | 条件 | 説明 |
| ------- | ------- | ---- | ---- | ---- | ---- |
| id | UUID | ✕ | ✕ | ─ | 主キー |
| user_id | UUID | ✕ | ✕ | users.idに存在 | ユーザの外部キー |
| session_id | UUID | ◯ | ◯ | ─ | セッションごとのID |
| token | VARCHAR(255) | ◯ | ◯ | ─ | リフレッシュトークンのハッシュ |
| created_at | TIMESTAMP | ◯ | ✕ | ─ | 作成日時 |
| updated_at | TIMESTAMP | ◯ | ✕ | ─ | 更新日時 |
| revoked_at | TIMESTAMP | ◯ | ◯ | ─ | 失効日時 |
