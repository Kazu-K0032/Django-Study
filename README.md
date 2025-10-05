# Django-Study

[English](./docs/lang/en.md) | 日本語

Django 学習用リポジトリ

動画制作自動化システムを Django を使って開発したいと思い、事前学習として制作しました。

## 機能紹介

- Hello フォームページ (`/hello/`)
  - 入力フォーム（名前・メール・年齢・生年月日・希望連絡時刻・イベント開始日時）で記載した内容を、環境変数ファイルで設定したアドレス宛てに送信

## 実装 UI(2025.10.05)

<div style="display: flex; flex-wrap: wrap; gap: 16px;">
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="./docs/images/ui-1.png" alt="Helloフォームページ" style="width: 100%;" />
    <figcaption>Helloフォームページ</figcaption>
  </figure>
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="./docs/images/ui-2.png" alt="「送信」ボタン実行後" style="width: 100%;" />
    <figcaption>「送信」ボタン実行後</figcaption>
  </figure>
  <figure style="flex: 1 1 45%; min-width: 250px; margin: 0;">
    <img src="./docs/images/ui-3.png" alt="届いたメール内容" style="width: 100%;" />
    <figcaption>届いたメール内容</figcaption>
  </figure>
</div>

## セットアップ手順

```bash
sudo apt update && sudo apt install -y python3.12-venv
```

### 1 仮想環境の作成と有効化

```bash
python3 -m venv .venv
source .venv/bin/activate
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

### 3 メール設定（メール送信機能を使用する場合）

メール送信機能を使用するには、`study_django_app/settings.py`のメール設定を変更してください。

#### 3.1 Gmail アカウントの準備

1. **Gmail アカウントで 2 段階認証を有効化**

   - Google アカウント設定 → セキュリティ → 2 段階認証プロセス
   - 参考: [Google「2 段階認証プロセスを有効にする」](https://support.google.com/accounts/answer/185839?sjid=16625761633848820473-NC)

2. **アプリパスワードを生成**
   - Google アカウント設定 → セキュリティ → アプリパスワード
   - 「メール」を選択してパスワードを生成
   - 参考: [Google「アプリ パスワードでログインする」](https://support.google.com/accounts/answer/185833?hl=ja)
   - ![アプリ パスワード](./docs/images/setup-1.png)

#### 3.2 環境変数ファイルの設定

1. **`.env.sample`ファイルをコピーして`.env`ファイルを作成**：

   ```bash
   cp .env.sample .env
   ```

2. **`.env`ファイルを編集して実際の値を設定**：

   ```bash
   # .envファイルの内容例
   EMAIL_HOST_USER=your-email@gmail.com
   EMAIL_HOST_PASSWORD=your-app-password
   DEFAULT_FROM_EMAIL=your-email@gmail.com
   ```

**注意**:

- アプリパスワードは 16 文字の文字列（スペースなし）です
- `.env`ファイルは機密情報を含むため、Git にコミットされません
- 実際の値に置き換えてください

### 4 データベース初期化（マイグレーション）

```bash
python manage.py migrate
```

### 5 開発サーバーの起動

```bash
python manage.py runserver 0.0.0.0:8000
```

ブラウザで `http://127.0.0.1:8000/` にアクセスしてください。
（WSL2 を利用している場合、Windows 側のブラウザから `http://localhost:8000/` にアクセスできます。）

## メール送信機能の使用方法

1. **フォームにアクセス**: `http://127.0.0.1:8000/hello/`
2. **フォームに情報を入力**:
   - 名前（必須）
   - メールアドレス（必須）※受信者
   - 年齢（必須）
   - 生年月日（任意）
   - 希望連絡時刻（任意）
   - イベント開始日時（任意）
3. **送信ボタンをクリック**
4. **確認メールが送信される**: 入力したメールアドレスに確認メールが届きます

### 送信されるメール内容

- **件名**: 「フォーム送信: [名前]さんからのお問い合わせ」
- **本文**: 入力されたすべての情報が含まれます

### 6 終了

- サーバー停止: 実行ターミナルで `Ctrl + C`
- 仮想環境の無効化:

```bash
deactivate
```
