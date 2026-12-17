from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.decorators.http import require_POST
from .forms import LoginForm, ProfileDetailsForm, ProfileUserForm, RegisterForm
from django.contrib import messages

anonymous_required = user_passes_test(
    lambda user: not user.is_authenticated,
    login_url="home",
    redirect_field_name=None,
)


def home(request):
    return render(request, "accounts/index.html")


@login_required
def profile_edit_view(request):
    if request.method == "POST":
        user_form = ProfileUserForm(request.POST, instance=request.user)
        profile_form = ProfileDetailsForm(
            request.POST, request.FILES, instance=request.user.profile
        )
        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, "Your profile has been updated.")
            return redirect("profile_edit")
    else:
        user_form = ProfileUserForm(instance=request.user)
        profile_form = ProfileDetailsForm(instance=request.user.profile)

    return render(
        request,
        "accounts/profile/edit.html",
        {"user_form": user_form, "profile_form": profile_form},
    )


@anonymous_required
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(request, "You have been registered successfully.")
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

            messages.success(request, "You are now logged in.")
            return redirect("home")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {"form": form})


@require_POST
def logout_view(request):
    logout(request)

    messages.success(request, "You are now logged out.")
    return redirect("home")
