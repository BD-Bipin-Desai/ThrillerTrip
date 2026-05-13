from django import forms

from .models import ContactInquiry


class ContactForm(forms.ModelForm):

    class Meta:

        model = ContactInquiry

        fields = [
            'name',
            'email',
            'subject',
            'message'
        ]

        widgets = {

            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your full name'
                }
            ),

            'email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your email'
                }
            ),

            'subject': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter subject'
                }
            ),

            'message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Write your message...',
                    'rows': 5
                }
            )

        }