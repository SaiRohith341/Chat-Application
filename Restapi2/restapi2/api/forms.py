from django import forms


class Register(forms.Form):
    name=forms.CharField()
    age=forms.CharField()
    email=forms.EmailField()
    
    