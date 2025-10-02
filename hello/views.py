from django.shortcuts import render
from .forms import HelloForm

def index(request):
    if request.method == 'POST':
        form = HelloForm(request.POST)
        if form.is_valid():
            # クリーンデータを取得
            cleaned_data = form.cleaned_data
            # 入力データの保持
            context = {
                "title": "こんにちはフォーム",
                "message": "送信されました",
                "form": form,
                "data": cleaned_data,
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
