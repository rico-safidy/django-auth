from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .forms import RegisterForm, LoginForm

User = get_user_model()


class RegisterFormTest(TestCase):
    def test_register_form_valid(self):
        data = {
            "email": "john@example.com",
            "username": "john",
            "first_name": "John",
            "last_name": "Doe",
            "password1": "StrongPassword123",
            "password2": "StrongPassword123",
        }
        form = RegisterForm(data=data)
        self.assertTrue(form.is_valid())
        user = form.save()
        self.assertEqual(user.email, "john@example.com")
        self.assertTrue(user.check_password("StrongPassword123"))
        self.assertTrue(hasattr(user, "profile"))

    def test_register_form_password_mismatch(self):
        data = {
            "email": "mismatch@example.com",
            "username": "mismatch",
            "first_name": "John",
            "last_name": "Doe",
            "password1": "StrongPassword123",
            "password2": "WrongPassword1234",
        }
        form = RegisterForm(data=data)
        self.assertFalse(form.is_valid())


class LoginFormTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="login@example.com",
            username="login_test",
            password="StrongPassword123",
        )

    def test_login_form_valid(self):
        data = {
            "email": "login@example.com",
            "password": "StrongPassword123",
        }
        form = LoginForm(data=data)
        self.assertTrue(form.is_valid())
        self.assertEqual(form.user, self.user)

    def test_login_form_invalid_password(self):
        data = {
            "email": "login@example.com",
            "password": "WrongPassword123",
        }
        form = LoginForm(data=data)
        self.assertFalse(form.is_valid())

    def test_login_form_unknown_email(self):
        data = {"email": "unknown@example.com", "password": "StrongPassword123"}

        form = LoginForm(data=data)
        self.assertFalse(form.is_valid())


class LogoutViewTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            email="logout@example.com",
            username="logout_test",
            password="StrongPassword123",
        )

    def test_logout_requires_post(self):
        response = self.client.get(reverse("logout"))

        self.assertEqual(response.status_code, 405)

    def test_post_logs_out_authenticated_user(self):
        self.client.force_login(self.user)

        response = self.client.post(reverse("logout"))

        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_logout_requires_csrf_token(self):
        csrf_client = self.client_class(enforce_csrf_checks=True)
        csrf_client.force_login(self.user)

        response = csrf_client.post(reverse("logout"))

        self.assertEqual(response.status_code, 403)
