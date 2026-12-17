# Django Auth

An authentication application built with Django. It provides registration, standard and Google sign-in, profile management, and password reset by email.

## Features

- Sign-up with first name, last name, username, email, and password.
- Sign-in with email and password.
- Google sign-in and registration using OAuth 2.0 (django-allauth).
- Sign-out via a CSRF-protected POST request, with a confirmation message.
- Profile editing for authenticated users: avatar, first name, last name, username, and bio.
- Password reset email and password change through a secure link.
- Custom user model based on `AbstractUser`, with a unique email address used to sign in.
- Avatar uploads stored in `media/profiles/` during development.
- Styled interface using Tailwind CSS and DaisyUI.

## Requirements

- Python 3.14 (with `venv` and `pip`)
- MySQL Server
- Node.js and npm (for Tailwind development)
- A Google Cloud OAuth client of type **Web application** to enable Google sign-in
- Mailpit (optional, for receiving emails locally)

## Installation

From the repository root:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Install the Python dependencies used by the project:

```bash
python -m pip install "Django==6.1.4" "django-allauth[socialaccount]==65.23.1" "django-tailwind==4.6.0" "mysqlclient==2.3.2" "Pillow==13.0.0" "python-dotenv==1.2.4"
```

`django-allauth[socialaccount]` also installs the dependencies required for social providers, including OAuth.

Then install the theme dependencies:

```bash
cd theme/static_src
npm install
cd ../..
```

## Configuration

Create a `.env` file in the repository root. Never commit this file: it contains credentials, and `.env` is ignored by Git.

```dotenv
DB_NAME=database_name
DB_USER=mysql_user
DB_PASSWORD=mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306

GOOGLE_CLIENT_ID=google_client_id
GOOGLE_CLIENT_SECRET=google_client_secret

EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=127.0.0.1
EMAIL_PORT=1025
EMAIL_HOST_USER=
EMAIL_HOST_PASSWORD=
EMAIL_USE_TLS=False
EMAIL_USE_SSL=False
DEFAULT_FROM_EMAIL=webmaster@localhost
```

In Google Cloud Console, configure the authorized redirect URIs for your OAuth client. For the development server at `127.0.0.1:8000`, use:

```text
http://127.0.0.1:8000/accounts/google/login/callback/
```

If you browse the site at `localhost:8000`, also add:

```text
http://localhost:8000/accounts/google/login/callback/
```

For password reset emails, set the Django Site domain to the local host you use, such as `127.0.0.1:8000`. Mailpit usually listens for SMTP on `127.0.0.1:1025` and displays messages in its web interface (often `http://127.0.0.1:8025`).

## Database and startup

Create the MySQL database specified in `.env`, then apply migrations:

```bash
python manage.py migrate
python manage.py createsuperuser
```

Run Django and Tailwind in two terminals from the repository root:

```bash
python manage.py runserver
```

```bash
python manage.py tailwind start
```

Then open `http://127.0.0.1:8000/`. The sign-in page is at `/login/`, the profile page at `/profile/edit/`, and the Django admin at `/admin/`.

## Main Python dependencies

| Package | Purpose | Installation |
| --- | --- | --- |
| Django | Web framework and authentication | `python -m pip install "Django==6.1.4"` |
| django-allauth | Google social authentication | `python -m pip install "django-allauth[socialaccount]==65.23.1"` |
| django-tailwind | Tailwind integration for Django | `python -m pip install "django-tailwind==4.6.0"` |
| mysqlclient | MySQL database connection | `python -m pip install "mysqlclient==2.3.2"` |
| Pillow | Profile image processing | `python -m pip install "Pillow==13.0.0"` |
| python-dotenv | Load the `.env` file | `python -m pip install "python-dotenv==1.2.4"` |

The versions above match the development environment when this README was written. Tailwind CSS and DaisyUI are managed with npm in `theme/static_src/package.json`.
