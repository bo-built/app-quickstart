from django.conf import settings
from django import forms


class LoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address',
            'autocomplete': 'off',
            'required': True,
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your password',
            'autocomplete': 'off',
            'required': True,
        })
    )


class RegistrationEmailForm(forms.Form):
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.first_name',
        })
    )

    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.last_name',
        })
    )

    email = forms.EmailField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.email',
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter a password',
            'autocomplete': 'off',
            'minlength': settings.APP_USER_SETTINGS['password_min_length'],
            'maxlength': 75,
            'required': True,
            'x-model': 'registerData.password',
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your password',
            'autocomplete': 'off',
            'minlength': settings.APP_USER_SETTINGS['password_min_length'],
            'maxlength': 75,
            'required': True,
            'x-model': 'registerData.confirm_password',
        })
    )


class RegistrationUsernameForm(forms.Form):
    first_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your first name',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.first_name',
        })
    )

    last_name = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your last name',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.last_name',
        })
    )

    email = forms.EmailField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your email address',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.email',
        })
    )

    username = forms.CharField(
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter your username - this is how you will be seen by others',
            'autocomplete': 'off',
            'required': True,
            'x-model': 'registerData.username',
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Enter a password',
            'autocomplete': 'off',
            'minlength': settings.APP_USER_SETTINGS['password_min_length'],
            'maxlength': 75,
            'required': True,
            'x-model': 'registerData.password',
        })
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirm your password',
            'autocomplete': 'off',
            'minlength': settings.APP_USER_SETTINGS['password_min_length'],
            'maxlength': 75,
            'required': True,
            'x-model': 'registerData.confirm_password',
        })
    )
