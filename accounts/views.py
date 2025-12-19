from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from .forms import RegistroForm, LoginForm

def register_view(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "¡Registro exitoso! Ya puedes iniciar sesión.")
            return redirect("accounts:login")
        else:
            messages.error(request, "Revisa los campos marcados.")
    else:
        form = RegistroForm()
    return render(request, "accounts/register.html", {"form": form})

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, "Has iniciado sesión correctamente.")
            return redirect("core:home")
        else:
            messages.error(request, "No fue posible iniciar sesión. Revisa los mensajes.")
    else:
        form = LoginForm(request)
    return render(request, "accounts/login.html", {"form": form})

@login_required
def logout_view(request):
    auth_logout(request)
    messages.info(request, "Has cerrado sesión.")
    return redirect("accounts:login")
