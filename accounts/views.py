from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import user_passes_test
from django.views.decorators.http import require_POST
from .forms import RegisterForm, LoginForm

anonymous_required = user_passes_test(
    lambda user: not user.is_authenticated,
    login_url="home",
    redirect_field_name=None,
)


def home(request):
    return render(request, "accounts/index.html")


@anonymous_required
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "accounts/register.html", {"form": form})


@anonymous_required
def login_view(request):
    if request.method == "POST":
        form = LoginForm(data=request.POST, request=request)

        if form.is_valid():
            user = form.user
            login(request, user)

            return redirect("home")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)
    return redirect("home")
