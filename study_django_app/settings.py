"""
study_django_appプロジェクトのDjango設定。

Django 5.1.4を使用して 'django-admin startproject' によって生成されました。

このファイルに関する詳細情報は、以下を参照してください:
https://docs.djangoproject.com/en/5.1/topics/settings/

設定とその値の完全な一覧については、以下を参照してください:
https://docs.djangoproject.com/en/5.1/ref/settings/
"""

from pathlib import Path
import os
from dotenv import load_dotenv

# プロジェクト内のパスを以下のように構築します: BASE_DIR / 'サブディレクトリ'。
BASE_DIR = Path(__file__).resolve().parent.parent

# .envファイルを読み込み
load_dotenv(BASE_DIR / '.env')


# 開発のための簡易設定 - 本番環境には適していません
# 以下を参照してください: https://docs.djangoproject.com/en/5.1/howto/deployment/checklist/

# セキュリティ警告: 本番環境では使用するシークレットキーを秘密にしてください！
SECRET_KEY = "django-insecure-u80w!f_gz1))j3ap8mep+v*-_2_b)p0q%zw@5+u(+5n@2vf0lu"

# セキュリティ警告: 本番環境ではDEBUGをオンにしないでください！
DEBUG = True

ALLOWED_HOSTS = []


# アプリケーション定義

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "hello",
    'widget_tweaks',
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "study_django_app.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "study_django_app.wsgi.application"


# データベース
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}


# パスワード検証
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]


# 国際化
# https://docs.djangoproject.com/en/5.1/topics/i18n/

LANGUAGE_CODE = "en-us"

TIME_ZONE = "UTC"

USE_I18N = True

USE_TZ = True


# 静的ファイル (CSS, JavaScript, 画像)
# https://docs.djangoproject.com/en/5.1/howto/static-files/

STATIC_URL = "static/"

# デフォルトのプライマリキーのフィールドタイプ
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# メール設定
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'  # Gmailを使用する場合
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.getenv('EMAIL_HOST_USER')  # 環境変数から取得
EMAIL_HOST_PASSWORD = os.getenv('EMAIL_HOST_PASSWORD')  # 環境変数から取得
DEFAULT_FROM_EMAIL = os.getenv('DEFAULT_FROM_EMAIL')  # 環境変数から取得
