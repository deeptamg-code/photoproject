# insert form from django

from django import forms
# お問い合わせフォーム用のフォーム定義を開始
class ContactForm(forms.Form):
    # どのフィールドにどんな情報を入れてもらうか？
    # それぞれの形にちゃんと整うこと
    name = forms.CharField(label='お名前')
    email = forms.EmailField(label = ' メールアドレス')
    title = forms.CharField(label = '件名')
    message = forms.CharField(label = ' メッセージ',widget=forms.Textarea)#　more than one paragraph in other way all text parameter 


    # make a constructer
    def __init__(self,*args,**kwargs):
        # 継承元のコンストラクタが可変長引数うを受け入れる仕様なので、送っておく
    
        super().__init__(*args,**kwargs)

        # 名フォームの内容をhtmlに橋渡しさせるの下準備
        self.fields['name'].widget.attrs['placeholder'] = 'お名前を入力してください'
        self.fields['name'].widget.attrs['class'] = 'form-control'

        self.fields['email'].widget.attrs['placeholder'] = 'メールアドレスを入力してください'
        self.fields['email'].widget.attrs['class'] = 'form-control'

        self.fields['title'].widget.attrs['placeholder'] = 'タイトルを入力してください'
        self.fields['title'].widget.attrs['class'] = 'form-control'

        self.fields['message'].widget.attrs['placeholder'] = 'メッセージを入力してください'
        self.fields['message'].widget.attrs['class'] = 'form-control'