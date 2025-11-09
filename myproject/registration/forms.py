from django import forms
from .models import CustomUser

class DateWidget(forms.DateInput):
    input_type='date'

class UserRegistrationFForm(forms.ModelForm):

    class Meta:
        model=CustomUser
        fields=['username','email','password','dob','age','place','profile_image']
        labels = {
            'username': '',
            'email': '',
            'password': '',
            'dob': 'Date of Birth',
            'age': '',
            'place': '',
            'profile_image': '',
        }

        widgets={
            'dob': DateWidget(attrs={'class':'form-control','placeholder':'DOB'}),
            'username': forms.TextInput(attrs={'class': 'form-control','placeholder':'Username'}),
            'email':    forms.EmailInput(attrs={'class': 'form-control','placeholder':'Email'}),
            'password':  forms.PasswordInput(attrs={'class': 'form-control','placeholder': 'Choose a strong password'}),
            'age':      forms.NumberInput(attrs={'class': 'form-control', 'placeholder':'Enter age'}),
            'place':    forms.TextInput(attrs={'class': 'form-control','placeholder':'place'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-control'}),
        }


class LoginForm(forms.Form):
    username= forms.CharField(max_length=150,label='',widget=forms.TextInput(attrs={
        'class':'form-control',
        'placeholder':'Username'
    }))
    password = forms.CharField(label='',widget=forms.PasswordInput(attrs={
        'class':'form-control',
        'placeholder':'Password'
    }))