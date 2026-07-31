from django import forms
from .models import clip, ContactMessage


class ClipForm(forms.ModelForm):
    class Meta:
        model = clip
        fields = ['title', 'language', 'category', 'media_type', 'media_file',
                  'transcript', 'translation', 'contributor_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['language'].empty_label = 'Select a language'
        self.fields['category'].choices = [('', 'Select a category')] + list(self.fields['category'].choices)[1:]
        self.fields['media_type'].choices = [('', 'Select media type')] + list(self.fields['media_type'].choices)[1:]


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'message']