from .models import user 

from django import forms



class UserForm(forms.ModelForm):
    class Meta:
        model=user
        fields=['username','email','password']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Username'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter Email'}),
            'password': forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter Password'}),
        }

        labels = {
            'username': 'Username',

            'email': 'Email',  
            
            'password': 'Password',}
        
    