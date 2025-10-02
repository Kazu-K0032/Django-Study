# Django-Study

Django 学習用リポジトリ

## 機能紹介

- Helloフォームページ (`/hello/`)
  - 入力フォーム（名前・メール・年齢・生年月日・希望連絡時刻・イベント開始日時）を `hello.forms.HelloForm` で提供


## セットアップ手順

### 1 仮想環境の作成と有効化

```bash
python3 -m venv .venv
source .venv/bin/activate
```

仮想環境が有効か簡易確認:

```bash
which python
python -V
```

（任意・推奨）pip を最新化します。

```bash
python -m pip install -U pip setuptools wheel
```

### 2 必要なライブラリのインストール（`requirements.txt` 使用）

このプロジェクトの依存関係は `requirements.txt` に定義されています。以下で一括インストールします。

```bash
python -m pip install -r requirements.txt
```

### 3 データベース初期化（マイグレーション）

```bash
python manage.py migrate
```

### 4 開発サーバーの起動

```bash
python manage.py runserver 0.0.0.0:8000
```

ブラウザで `http://127.0.0.1:8000/` にアクセスしてください。
（WSL2 を利用している場合、Windows 側のブラウザから `http://localhost:8000/` にアクセスできます。）

### 5 終了/後片付け

- サーバー停止: 実行ターミナルで `Ctrl + C`
- 仮想環境の無効化:

```bash
deactivate
```
