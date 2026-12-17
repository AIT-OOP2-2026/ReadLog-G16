# アプリ名: Read Log

> アプリ名は、プロジェクトの顔でもあるので、適切な命名を行ってください。

---

概要:
> 概要には、このアプリで何ができるのかを簡潔に書きましょう。

読んだ本を記録するアプリケーション

読んだ本のジャンル、読んだ本のタイトル、読者の年齢、読者の性別を登録しこれらのデータを分析することで同年代の人がどんな本を読んでいるのか、最近よく読まれている本などを表示する。

## アピールポイント

この部分に、発表に替わる内容を書きます。
アプリケーション動作のサンプル動画などを貼り付けられると良いです。
※動画の貼り付けは、GIFアニメーションなどでも可です。

## 動作条件: require

> 動作に必要な条件を書いてください。

```bash
python 3.14 or higher

# python lib
Flask==3.1.3
peewee==4.5.3
```

## 使い方: usage

> このリポジトリのアプリを動作させるために行う手順を詳細に書いてください。

```bash
$ python app.py
# Try accessing "http://localhost:8080" in your browser.
```

## 決め事

### ファイル構成
```text
webapp-G16/
├── app.py                  # アプリ全体の起動・Blueprint登録
├── models/                 # データベースのテーブル定義（Peewee）
│   ├── __init__.py         # モデルの初期化・DBテーブル作成
│   ├── db.py               # SQLiteデータベース接続設定
│   ├── user.py             # 読者モデル：名前・年齢・性別
│   ├── book.py             # 本モデル：タイトル・ジャンル
│   └── log.py              # 読書記録モデル：読者・本・記録日時
├── routes/                 # 各画面のURLルーティング・処理
│   ├── __init__.py         # Blueprintのまとめ
│   ├── user.py             # 読者の表示・登録・編集処理
│   ├── book.py             # 本の表示・登録・編集処理
│   └── log.py              # 読書記録の表示・登録・編集処理
├── templates/              # HTMLテンプレート
│   ├── index.html          # トップページ
│   ├── user_list.html      # 読者一覧画面
│   ├── user_add.html       # 読者登録画面
│   ├── user_edit.html      # 読者編集画面
│   ├── book_list.html      # 本一覧画面
│   ├── book_add.html       # 本登録画面
│   ├── book_edit.html      # 本編集画面
│   ├── log_list.html       # 読書記録一覧画面
│   ├── log_add.html        # 読書記録登録画面
│   └── log_edit.html       # 読書記録編集画面
└── static/                 # CSSなどの静的ファイル
    └── base-style.css      # 共通スタイルシート
```

### ブランチの切り方
- 作業ブランチ feature/K99999-機能名
- README等編集 docs/K99999-readmeとか
- バグ修正　fix/K99999-バグ名

### 内容
- 本を記録する
- 登録内容：ジャンル、タイトル、年齢、性別

### 担当
表示担当（K25045 一覧・トップ画面）
HTML（templates/）:
index.html
log_list.html
book_list.html
user_list.html
ルート処理（routes/）:
log.py、book.py、user.py の中にある 一覧表示（list など） の処理

登録担当（K25043 新規作成・フォーム送信）
HTML（templates/）:
order_add.html
product_add.html
user_add.html
ルート処理（routes/）:
order.py、product.py、user.py の中にある 新規追加（add など、GET表示＋POST登録） の処理

編集担当（K25067 既存データの変更・保存）
HTML（templates/）:
order_edit.html
product_edit.html
user_edit.html
ルート処理（routes/）:
order.py、product.py、user.py の中にある 編集（edit など、GET表示＋POST更新） の処理

