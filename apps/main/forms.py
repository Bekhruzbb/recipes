from django import forms
from .models import RecipePost


class RecipeForm(forms.ModelForm):
    class Meta:
        model = RecipePost
        fields = ['title', 'short_description', 'full_description', 'preview']
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'forms_control',
                'placeholder': 'Заголовок для формы: '
            }),
            'short_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Краткое описание: '
            }),
            'full_description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Полное описание: '
            }),
            'preview': forms.FileInput(attrs={
                'class': 'form-control',
                'placeholder': 'Preview'
            })
        }




