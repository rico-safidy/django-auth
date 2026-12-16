from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .forms import StyledPasswordResetForm, StyledSetPasswordForm

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("profile/edit/", views.profile_edit_view, name="profile_edit"),
    path(
        "password-reset/",
        views.anonymous_required(
            auth_views.PasswordResetView.as_view(
                form_class=StyledPasswordResetForm,
                template_name="accounts/password/password_reset_form.html",
                email_template_name="accounts/password/password_reset_email.html",
                subject_template_name="accounts/password/password_reset_subject.txt",
            )
        ),
        name="password_reset",
    ),
    path(
        "password-reset/done/",
        views.anonymous_required(
            auth_views.PasswordResetDoneView.as_view(
                template_name="accounts/password/password_reset_done.html",
            )
        ),
        name="password_reset_done",
    ),
    path(
        "reset/<uidb64>/<token>/",
        views.anonymous_required(
            auth_views.PasswordResetConfirmView.as_view(
                form_class=StyledSetPasswordForm,
                template_name="accounts/password/password_reset_confirm.html",
            )
        ),
        name="password_reset_confirm",
    ),
    path(
        "reset/done/",
        views.anonymous_required(
            auth_views.PasswordResetCompleteView.as_view(
                template_name="accounts/password/password_reset_complete.html",
            )
        ),
        name="password_reset_complete",
    ),
]
