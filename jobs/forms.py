from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from .models import Job


# Custom registration form that extends Django's built-in UserCreationForm.
# UserCreationForm automatically handles password hashing and password validation rules.
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, help_text='Enter a valid email address.')
    first_name = forms.CharField(max_length=100, required=True)
    last_name = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap 5 'form-control' class to every input field for clean styling.
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


# Styled login form using Django's built-in AuthenticationForm.
class UserLoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


# ModelForm automatically builds HTML form fields from the Job model.
class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'job_title',
            'company_name',
            'location',
            'job_type',
            'salary',
            'job_description',
        ]
        widgets = {
            'job_title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Junior Python Developer',
            }),
            'company_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., TechNova Solutions',
            }),
            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., Bengaluru, India / Remote',
            }),
            'job_type': forms.Select(attrs={
                'class': 'form-select',
            }),
            'salary': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g., 4 - 6 LPA',
            }),
            'job_description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Describe responsibilities, required skills, and qualifications...',
            }),
        }
