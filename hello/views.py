from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings
from .forms import HelloForm

def index(request):
    if request.method == 'POST':
        form = HelloForm(request.POST)
        if form.is_valid():
            # クリーンデータを取得
            cleaned_data = form.cleaned_data
            
            # メール送信
            try:
                send_mail(
                    subject=f'フォーム送信: {cleaned_data["name"]}さんからのお問い合わせ',
                    message=f'''
お名前: {cleaned_data["name"]}
メールアドレス: {cleaned_data["mail"]}
年齢: {cleaned_data["age"]}歳
生年月日: {cleaned_data["birthday"] or "未入力"}
希望連絡時刻: {cleaned_data["contact_time"] or "未入力"}
イベント開始日時: {cleaned_data["event_start"] or "未入力"}

このメールはDjango学習用アプリから自動送信されました。
                    ''',
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[cleaned_data["mail"]],  # 入力されたメールアドレスに送信
                    fail_silently=False,
                )
                email_sent = True
                email_message = "メールを送信しました。"
            except Exception as e:
                email_sent = False
                email_message = f"メール送信に失敗しました: {str(e)}"
            
            # 入力データの保持
            context = {
                "title": "こんにちはフォーム",
                "message": f"送信されました。{email_message}",
                "form": form,
                "data": cleaned_data,
                "email_sent": email_sent,
            }
            return render(request, 'hello/index.html', {'data': context})
    else:
        form = HelloForm()

    context = {
        'title': 'こんにちはフォーム',
        'message': '以下のフォームに入力してください。',
        'form': form,
    }
    return render(request, 'hello/index.html', context)
