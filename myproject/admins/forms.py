from django import forms
from registration.models import CustomUser,Courses


class DateWidget(forms.DateInput):
    input_type='date'

class Edit_studentform(forms.ModelForm):
    class Meta:
        model=CustomUser
        fields=['username','email','dob','age','place','profile_image'] 
        labels = {
            'username': '',
            'email': '',
            'dob': 'Date of Birth',
            'age': '',
            'place': '',
            'profile_image': '',
        }
        widgets={
            'dob': DateWidget(attrs={'class':'form-control','placeholder':'DOB'}),
            'username': forms.TextInput(attrs={'class': 'form-control','placeholder':'Username'}),
            'email':    forms.EmailInput(attrs={'class': 'form-control','placeholder':'Email'}),
            'age':      forms.NumberInput(attrs={'class': 'form-control', 'placeholder':'Enter age'}),
            'place':    forms.TextInput(attrs={'class': 'form-control','placeholder':'place'}),
            'profile_image': forms.FileInput(attrs={'class': 'form-control'}),
        }

class CourseForm(forms.ModelForm):
    class Meta:
        model=Courses
        fields=['name','description','duration','image','tutorial_video']

        widgets={
            'name':forms.TextInput(attrs={'class':'form-control','placeholder':'Course Name'}),
            'description':forms.Textarea(attrs={'class':'form-control','placeholder':'Course Description'}),
            'duration':forms.TextInput(attrs={'class':'form-control','placeholder':'Course Duration'}),
            'image':forms.ClearableFileInput(attrs={'class':'form-control'}),
            'tutorial_video':forms.ClearableFileInput(attrs={'class':'form-control'}),
        }