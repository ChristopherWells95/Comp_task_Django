# Band Website

A Django web application for a band fan site. It includes pages for
upcoming and past **events**, **news** posts with comments, and user
**registration / login / profile** management, plus a Django admin
interface for managing content.

This project was built for the HyperionDev **Capstone Project –
Consolidation** task.

---

## Features

- Home page with a preview of upcoming events and recent news
- Events page split into upcoming and past shows
- News feed with author attribution and comments
- User registration, login, logout, and a protected profile page
- Django admin for managing events and news posts

## Tech stack

- Python 3.13
- Django 5.2
- SQLite (default development database)
- Sphinx (documentation)

---

## Getting the source

```bash
git clone <your-repo-url>
cd Comp_task_Django
```

---

## Configuration (environment variables & secrets)

This project reads sensitive settings from environment variables so that
**no secrets are committed to Git**. Before running the app, create a
`.env` file (or export the variables in your shell) based on the
provided template:

```bash
cp .env.example .env
```

Then set the values:

| Variable               | Purpose                                        | Example                     |
| ---------------------- | ---------------------------------------------- | --------------------------- |
| `DJANGO_SECRET_KEY`    | Cryptographic signing key (keep secret)        | a long random string        |
| `DJANGO_DEBUG`         | Enable/disable debug mode                      | `True` (dev) / `False`      |
| `DJANGO_ALLOWED_HOSTS` | Comma-separated hosts the site may serve       | `localhost,127.0.0.1`       |

Generate a secure secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

> The `.env` file is listed in `.gitignore` and must **never** be pushed
> to a public repository.

---

## Option 1 — Run locally with a virtual environment (venv)

1. **Create and activate a virtual environment**

   macOS / Linux:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   Windows (PowerShell):
   ```powershell
   python -m venv venv
   venv\Scripts\Activate.ps1
   ```

2. **Install the dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

4. **(Optional) Create an admin superuser**
   ```bash
   python manage.py createsuperuser
   ```

5. **Run the development server**
   ```bash
   python manage.py runserver
   ```

6. Open <http://127.0.0.1:8000/> in your browser. The admin site is at
   <http://127.0.0.1:8000/admin/>.

---

## Option 2 — Run with Docker

The project ships with a `Dockerfile` so it can run on any machine with
Docker installed, no local Python setup required.

1. **Build the image**
   ```bash
   docker build -t band-website .
   ```

2. **Run the container**
   ```bash
   docker run --env-file .env -p 8000:8000 band-website
   ```

   The container automatically applies migrations and starts the server.

3. Open <http://127.0.0.1:8000/> in your browser.

> If you have not created a `.env` file, you can pass variables inline
> instead, e.g.
> `docker run -e DJANGO_SECRET_KEY=... -p 8000:8000 band-website`.

---

## Documentation

User-friendly documentation is generated with **Sphinx** and lives in
the [`docs/`](docs/) folder. The pre-built HTML is available at
`docs/_build/html/index.html` — open it directly in a browser.

To rebuild the documentation:

```bash
cd docs
make html          # macOS / Linux
# or
.\make.bat html    # Windows
```

---

## Project structure

```
Comp_task_Django/
├── band_website/        # Project settings, URLs, WSGI
├── main/                # The main app (models, views, admin, urls)
├── templates/           # HTML templates
├── docs/                # Sphinx documentation (source + built HTML)
├── Dockerfile           # Container definition
├── requirements.txt     # Python dependencies
├── .env.example         # Template for environment variables
└── manage.py            # Django management entry point
```
