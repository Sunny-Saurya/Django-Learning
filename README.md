# Django-Learning

A Django project for learning and practicing Django features.

## Run locally

From the project directory, create and activate a virtual environment, then
install Django:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install Django==6.1.3
```

Set a local secret key in the shell before starting the development server:

```powershell
$env:DJANGO_SECRET_KEY = "replace-this-with-a-random-local-key"
python manage.py migrate
python manage.py runserver
```

The site is available at http://127.0.0.1:8000/.
