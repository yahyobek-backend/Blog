from django import forms
from django.forms import ModelForm
from .models import Article, Tag

class ArticleForm(ModelForm):
    tags_str = forms.CharField(
        label="Teglar (vergul bilan ajrating)",
        required=False,
        widget=forms.Textarea(attrs={'rows': 3})
    )

    class Meta:
        model = Article
        fields = ['title', 'context', 'slug']  # slug qo'shdik
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'context': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'slug': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def clean_slug(self):
        slug = self.cleaned_data.get('slug')
        if not slug:  # Agar slug bo'sh bo'lsa, avtomatik yangilaydi
            from django.utils.text import slugify
            title = self.cleaned_data.get('title')
            slug = slugify(title, allow_unicode=True)
        return slug