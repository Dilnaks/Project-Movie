# forms.py
from django import forms
from .models import Category, Movie

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['name']

class MovieForm(forms.ModelForm):
    class Meta:
        model=Movie
        fields = '__all__'
