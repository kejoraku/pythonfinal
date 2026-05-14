from django import forms
from django.utils.text import slugify
from .models import Page

class PageForm(forms.ModelForm):
    slug = forms.CharField(
        max_length=200,
        required=False,
        help_text='El slug se generará automáticamente a partir del título si no lo ingresas o si es inválido.',
    )

    class Meta:
        model = Page
        fields = ['title', 'slug', 'content', 'image']

    def clean_slug(self):
        raw_slug = self.cleaned_data.get('slug', '')
        title = self.cleaned_data.get('title', '')
        slug = slugify(raw_slug or title)
        if not slug:
            raise forms.ValidationError('Introduce un título o slug válido.')
        original_slug = slug
        count = 1
        while Page.objects.filter(slug=slug).exists():
            slug = f'{original_slug}-{count}'
            count += 1
        return slug