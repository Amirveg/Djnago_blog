from django import forms
from .models import test



class first_form(forms.ModelForm):
    
    class Meta:
        model = test
        fields = ('title','name')
        widgets = {
        'title': forms.TextInput(attrs={'class':'input_form', 'placeholder':'Названия поста'}),     
        'name': forms.Textarea(attrs={'class':'input_text', 'placeholder': 'Контент'}),
}
        



# class newform(forms.Form):
#     name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={'class':'input_form','placeholder':'Названия поста'}))
#     contents = forms.CharField(max_length=100, widget=forms.TextInput(attrs={'class':'input_form','placeholder':'Ваш пост'}))
#     creator = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class':'input_form','placeholder':'Автор'}))





  





