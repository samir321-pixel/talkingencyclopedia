from django import forms
from .models import Commented


class CommentForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={'class': 'text'}))
    comment = forms.CharField(
        widget=forms.Textarea(attrs={'rows': '4', 'cols': 29, 'placeholder': 'Add a Comment....'}))

    class Meta:
        model = Commented
        fields = ('name', 'comment')
