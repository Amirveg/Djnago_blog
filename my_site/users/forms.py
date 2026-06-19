from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import PasswordChangeForm


class userform(forms.Form):
    user = forms.CharField(widget=forms.TextInput(attrs={'class':'input_form', 'placeholder':'Введите имя'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input_form','placeholder':'Пароль'}))



    # def clean_password(self):
    #     password = self.cleaned_data['password']

    



class register_form(forms.ModelForm):
    password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input_form','placeholder':'Повторите пароль'}))


    class Meta:
        model = User
        fields = ('email','username','password','password2')
        labels ={
            'password':'кодовое слово'
        }
        widgets = {
            'email':forms.TextInput(attrs={'class':'input_form', 'placeholder':'Почта'}),
            'username':forms.TextInput(attrs={'class':'input_form', 'placeholder':'Имя'}),
            'password':forms.PasswordInput(attrs={'class':'input_form', 'placeholder':'Пароль'}),
            
        }
        
    def clean_password2(self):
        if self.cleaned_data['password'] != self.cleaned_data['password2']:
            raise forms.ValidationError('Повторите еще раз')
        return self.cleaned_data['password']
    


class profile_user(forms.ModelForm):
    my_email = forms.CharField(disabled=True, required=False, widget=forms.TextInput(attrs={'class':'input_form'}))
    
       

    class Meta:
        model = User
        fields = ('username','my_email')
        widgets = {
            'username':forms.TextInput(attrs={'class':'input_form'}),
        }
 

    def clean_username(self):
        if 1 == False:
            raise forms.ValidationError('all right')
        return self.cleaned_data['username']
        


class passwordchangeform(PasswordChangeForm):
    old_password = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input_form'}))
    new_password1 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input_form'}))
    new_password2 = forms.CharField(widget=forms.PasswordInput(attrs={'class':'input_form'}))
    
  