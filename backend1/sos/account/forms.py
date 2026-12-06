# # account/forms.py
#
# from django import forms
# from .models import EmergencyContact
#
# class EmergencyContactForm(forms.ModelForm):
#     class Meta:
#         model = EmergencyContact
#         fields = ['name', 'phone']
#         widgets = {
#             'name': forms.TextInput(attrs={
#                 'placeholder': 'Enter Name',
#                 'class': 'form-input'
#             }),
#             'phone': forms.TextInput(attrs={
#                 'placeholder': 'Enter Phone Number',
#                 'class': 'form-input'
#             }),
#         }
from django import forms
from .models import EmergencyContact

class EmergencyContactForm(forms.ModelForm):
    class Meta:
        model = EmergencyContact
        fields = ['name', 'phone']
        widgets = {
            'name': forms.TextInput(attrs={
                'placeholder': 'Enter Name',
                'class': 'form-input'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter Phone Number',
                'class': 'form-input'
            }),
        }
