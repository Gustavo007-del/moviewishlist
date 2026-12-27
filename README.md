# Movie Wishlist

A Django web application for browsing movies and maintaining a personal list of favorites. Users can register, sign in, browse movie listings and detail pages, view or edit their profile, and manage saved movies.

## Stack

Python, Django, Django templates, Pillow and SQLite for local development.

## Data model

- `Movie` — movie catalogue entries.
- `Profile` — user profile information.
- `FavoriteMovie` — saved movie entries associated with users.

## Run locally

From the directory containing `manage.py`:

```bash
python -m venv .venv
```

Activate the virtual environment (`source .venv/bin/activate` on macOS/Linux or `.venv\Scripts\Activate.ps1` on Windows PowerShell).

```bash
python -m pip install django Pillow
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). Use the [Django admin](http://127.0.0.1:8000/admin/) to add sample movie records if necessary. A pinned requirements file is not included; install additional dependencies if required. Use a separate development database and test accounts instead of real user records.

## Project layout

- `movies/` — models, views, templates, authentication and favorites.
- `moviewishlist/` — Django settings and root URLs.
- `manage.py` — management commands.

## Checks

```bash
python manage.py check
python manage.py test
```
