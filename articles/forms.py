from django import forms
from .models import Article
class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ("title", "subtitle", "category", "cover_image", "content", "status")
        widgets = {"content": forms.Textarea(attrs={"rows": 16, "placeholder": "Write your story..."})}
