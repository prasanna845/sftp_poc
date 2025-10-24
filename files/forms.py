# files/forms.py
from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Document
from django.contrib.auth.models import User

class SignupForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "password1", "password2"]

class DocumentForm(forms.ModelForm):
    class Meta:
        model = Document
        fields = ["file"]
