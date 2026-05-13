from django import forms

from .models import TourPackage


class TourForm(forms.ModelForm):

    class Meta:

        model = TourPackage

        fields = [
            'title',
            'location',
            'description',
            'price',
            'duration',
            'image'
        ]