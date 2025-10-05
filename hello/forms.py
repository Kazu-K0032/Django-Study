from django import forms

class HelloForm(forms.Form):
    name = forms.CharField(
        label='名前',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'お名前を入力してください'})
    )
    mail = forms.EmailField(
        label='メールアドレス',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'メールアドレスを入力してください'})
    )
    age = forms.IntegerField(
        label='年齢',
        min_value=0,
        max_value=120,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': '年齢を入力してください'})
    )
    birthday = forms.DateField(
        label='生年月日',
        widget=forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        required=False
    )
    contact_time = forms.TimeField(
        label='希望連絡時刻',
        widget=forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
        required=False
    )
    event_start = forms.DateTimeField(
        label='イベント開始日時',
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local', 'class': 'form-control'}),
        required=False,
        help_text='有効な日付と時刻を入力してください（例: 2025-10-05 20:00）'
    )

class SessionForm(forms.Form):
    session = forms.CharField(label="session", required=False, \
        widget=forms.TextInput(attrs={"class": "form-control"}))
