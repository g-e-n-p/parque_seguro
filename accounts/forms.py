from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.core.validators import EmailValidator
from django.contrib.auth import authenticate

class RegistroForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        label="Correo",
        validators=[EmailValidator(message="Ingresa un correo válido (debe incluir '@' y '.')")]
    )
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        labels = {
            "username": "Nombre de usuario",
            "email": "Correo",
            "password1": "Contraseña",
            "password2": "Repite tu contraseña",
        }
    def clean_username(self):
        username = (self.cleaned_data.get("username") or "").strip()
        if not username:
            raise forms.ValidationError("El nombre de usuario es obligatorio.")
        if User.objects.filter(username__iexact=username).exists():
            raise forms.ValidationError("El nombre de usuario ya está registrado.")
        return username
    def clean_email(self):
        email = (self.cleaned_data.get("email") or "").strip()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Este correo ya está registrado.")
        if "@" not in email:
            raise forms.ValidationError("El correo debe contener '@'.")
        dominio = email.split("@")[-1]
        if "." not in dominio:
            raise forms.ValidationError("El correo debe contener un dominio válido con '.'.")
        return email

class LoginForm(AuthenticationForm):
    username = forms.CharField(label="Usuario")
    password = forms.CharField(label="Contraseña", widget=forms.PasswordInput)
    def clean(self):
        username = (self.cleaned_data.get("username") or "").strip()
        password = self.cleaned_data.get("password")
        if not username or not password:
            raise forms.ValidationError("Debes ingresar usuario y contraseña.")
        try:
            user_obj = User.objects.get(username__iexact=username)
        except User.DoesNotExist:
            raise forms.ValidationError("Usuario no existente.")
        user = authenticate(self.request, username=user_obj.username, password=password)
        if user is None:
            raise forms.ValidationError("Contraseña incorrecta.")
        self.confirm_login_allowed(user)
        self.user_cache = user
        return self.cleaned_data
