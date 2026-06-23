# Kim Primary School Website

A comprehensive Django-based school management and marketing website for Kim Primary School, featuring a public-facing site and a full admin dashboard.

## Features

### Public Website
- **Home Page** — Hero section, testimonials, latest news, upcoming events, gallery highlights, and school stats
- **About Us** — School history, vision, mission, core values, teacher profiles, and departments
- **Academics** — Curriculum overview, class structure, subjects, and departmental information
- **Admissions** — Online application system with file uploads, application tracking by reference number
- **News & Events** — Blog-style news articles with categories and tags, event calendar with registration
- **Gallery** — Photo gallery with categories
- **Contact** — Contact form, embedded Google Maps, school contact details, and social media links
- **Downloads** — Downloadable school documents and forms
- **Staff Directory** — Teacher profiles and department listing
- **Search** — Full site search across news, events, and pages

### Admin Dashboard
- **Statistics Dashboard** — Overview cards with student/teacher/staff counts, admission trends, and recent activity
- **Student Management** — Full CRUD with search, filter, and detailed student profiles
- **Teacher Management** — Manage teacher records, departments, and assignments
- **Admissions Management** — Review, approve, or reject applications with status tracking
- **News Manager** — Create and publish news articles with rich text editor (Summernote)
- **Event Manager** — Schedule events with registration management
- **Gallery Manager** — Upload and organize photos
- **Messages** — Inbox for contact form submissions
- **Downloads** — Manage downloadable files and forms
- **Settings** — Site-wide configuration (colors, contact info, social media, SEO, maintenance mode)

### REST API
Built with Django REST Framework, providing programmatic access to all major resources:
- Students, Teachers, Classes, Subjects, Departments
- Admissions, News, Events, Gallery
- Downloads, Testimonials
- Contact Messages
- Dashboard statistics endpoint

## Tech Stack

| Layer      | Technology |
|------------|------------|
| Backend    | Python 3.12, Django 5.x |
| Database   | SQLite (dev) / PostgreSQL (production) |
| Frontend   | Tailwind CSS (via crispy-tailwind), custom CSS |
| API        | Django REST Framework, django-filter |
| WYSIWYG    | django-summernote |
| Admin      | django-import-export, django-taggit |
| Deployment | Docker, Nginx, Gunicorn, WhiteNoise |
| CI/CD      | Scripts for manual, Docker, and Railway deployment |

## Project Structure

```
kimprimary/
├── apps/
│   ├── api/           # REST API (ViewSets, Serializers, URLs)
│   ├── common/        # Shared models (Students, Teachers, News, Events, etc.)
│   ├── dashboard/     # Admin dashboard (Views, URLs)
│   └── public/        # Public-facing pages (Views, Forms, URLs)
├── config/            # Django project settings, URLs, WSGI/ASGI
├── static/            # Static assets (images, favicon)
├── templates/
│   ├── public/        # Public page templates
│   ├── dashboard/     # Admin dashboard templates
│   └── partials/      # Reusable template partials (navbar, footer)
├── media/             # User-uploaded files
├── docker/            # Docker support files
├── nginx/             # Nginx configuration
├── scripts/           # Deployment scripts
├── manage.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── .env.example
```

## Quick Start

### 1. Clone the repository

```bash
git clone https://github.com/kimambo-jr/kimprimary-school.git
cd kimprimary-school
```

### 2. Set up environment

```bash
cp .env.example .env
# Edit .env with your settings
```

### 3. Run with Docker (recommended)

```bash
docker compose up --build
```

The site will be available at `http://localhost:8000`.

### 4. Or run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_data  # optional: populate with sample data
python manage.py runserver
```

### 5. Collect static files (for production)

```bash
python manage.py collectstatic --noinput
```

## Deployment

The repository includes deployment scripts for multiple environments:

- **Docker** — `scripts/deploy_docker.sh` (single-server Docker Compose deployment)
- **Railway** — `scripts/deploy_railway.sh` (deploy to Railway.app)
- **Manual** — `scripts/deploy.sh` (manual server setup with Nginx + Gunicorn)

### Production Checklist

- [ ] Set `DJANGO_DEBUG=False` in .env
- [ ] Generate a strong `DJANGO_SECRET_KEY`
- [ ] Configure `DJANGO_ALLOWED_HOSTS` with your domain
- [ ] Switch to PostgreSQL (`DB_ENGINE=django.db.backends.postgresql`)
- [ ] Set up SSL/TLS certificates
- [ ] Configure CORS origins if using the API externally
- [ ] Update site settings via the admin dashboard (colors, contact info, SEO meta)

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/` | API root |
| `GET /api/stats/` | Dashboard statistics |
| `GET /api/students/` | Student list |
| `GET /api/teachers/` | Teacher list |
| `GET /api/news/` | News articles |
| `GET /api/events/` | Events |
| `GET /api/gallery/` | Gallery items |
| `GET /api/admissions/` | Admissions |
| `GET /api/contacts/` | Contact messages |
| `GET /api/downloads/` | Downloadable files |
| `GET /api/testimonials/` | Testimonials |
| `GET /api/classes/` | Classes |
| `GET /api/subjects/` | Subjects |
| `GET /api/departments/` | Departments |

All endpoints support filtering, searching, and pagination via query parameters.

## Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `DJANGO_SECRET_KEY` | (dev key) | Django secret key |
| `DJANGO_DEBUG` | `True` | Debug mode |
| `DJANGO_ALLOWED_HOSTS` | `*` | Comma-separated allowed hosts |
| `DB_ENGINE` | `sqlite3` | Database backend |
| `DB_NAME` | `db.sqlite3` | Database name |
| `DB_USER` | — | Database user |
| `DB_PASSWORD` | — | Database password |
| `DB_HOST` | — | Database host |
| `DB_PORT` | — | Database port |
| `CORS_ALLOWED_ORIGINS` | `http://localhost:8000` | CORS allowed origins |

## License

This project is developed for Kim Primary School. All rights reserved.
