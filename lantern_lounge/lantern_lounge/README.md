# The Lantern Lounge - Week 14: Branded Web Portal

Multi-page Django site where every page extends one shared `base.html`
(`{% extends %}` / `{% block content %}`) and links one static stylesheet
with `{% load static %}` + `{% static 'css/style.css' %}`.

## Run it
```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Test it
```bash
python manage.py test
```

## Where things are
| File | Purpose |
|------|---------|
| `config/settings.py` | `INSTALLED_APPS`, template `DIRS`, `STATIC_URL`, `STATICFILES_DIRS` |
| `templates/base.html` | Shared header, nav, footer, CSS link, `{% block content %}` |
| `templates/home.html`, `about.html`, `events.html`, `contact.html` | Child pages (extend `base.html`) |
| `static/css/style.css` | Shared stylesheet |
| `portal/views.py`, `portal/urls.py` | One view and one named URL per page |
| `portal/tests.py` | Checks every page uses `base.html` and the static CSS |
