from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm, LoginForm


def home(request):
    return render(request, "accounts/index.html")


def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        form = LoginForm(data=request.POST, request=request)

        if form.is_valid():
            user = form.user
            login(request, user)

            return redirect("profile")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})
