from django import forms
from django.utils import timezone
from .models import FoundItem

class ItemForm(forms.ModelForm):
    consent = forms.BooleanField(label='I agree to publish this contact email and item information.')
    class Meta:
        model = FoundItem
        fields = ['name', 'category', 'description', 'location', 'date', 'image', 'contact']
        widgets = {'date': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d')}
    def clean_date(self):
        date = self.cleaned_data['date']
        if date > timezone.localdate():
            raise forms.ValidationError('Date cannot be in the future.')
        return date
    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image and image.size > 5 * 1024 * 1024:
            raise forms.ValidationError('Image must be under 5 MB.')
        return image
