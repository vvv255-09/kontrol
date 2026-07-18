from django import forms
from .models import Note


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'text', 'is_important']


class SearchForm(forms.Form):
    query = forms.CharField(max_length=200, label='Поиск по заголовку')