# UK Student Consultancy Management System

A Django-based management portal for a UK student consultancy office. It centralises student and trainer profiles, courses, online sessions, vacancies, interview bookings, notes and dashboard reporting.

## Technology stack
- Python 3.10+
- Django 5.2
- SQLite for local development
- HTML, CSS, JavaScript and Bootstrap 5
- Git and GitHub

## Features
- Dashboard summary: total/active students, trainers, courses, vacancies and interviews
- Student and trainer directory
- Course and business-sector management
- Training session schedule and meeting links
- Vacancy management
- Interview booking records and outcomes
- Search and status filters
- Django admin interface

> This is an internship/demo starter project. Before production use, add stronger role-specific permissions, secure document storage, audit logging, email notifications, database constraints for booking conflicts, tests, backups and a privacy/retention policy.

## 1. Create a virtual environment

### Windows
```bash
py -m venv venv
venv\Scripts\activate
```

### macOS / Linux
```bash
python3 -m venv venv
source venv/bin/activate
```

## 2. Install dependencies
```bash
pip install -r requirements.txt
```

## 3. Run database migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

## 4. Create an admin account
```bash
python manage.py createsuperuser
```

## 5. Start the development server
```bash
python manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

## 6. Add demo data
```bash
python manage.py seed_demo
```

The command creates sample courses, trainers, students, vacancies and interview records. It also creates demo login users:
- `admin_demo` / `DemoPass123!`
- `hr_demo` / `DemoPass123!`
- `trainer_demo` / `DemoPass123!`
- `student_demo` / `DemoPass123!`

Change or remove these demo accounts before sharing a deployed application.

## Project structure
```text
uk-student-consultancy-management/
├── manage.py
├── requirements.txt
├── .gitignore
├── .env.example
├── config/
├── consultancy/
│   ├── management/commands/
│   ├── migrations/
│   ├── templates/consultancy/
│   ├── static/consultancy/css/
│   ├── static/consultancy/js/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── docs/
│   ├── PROJECT_OVERVIEW.md
│   ├── DATABASE_DESIGN.md
│   ├── INTERVIEW_PREPARATION.md
│   ├── GIT_GITHUB_GUIDE.md
│   └── diagrams/
└── demo/
    └── images/
```

## Main application URLs
- `/` - dashboard
- `/students/` - student list
- `/students/add/` - add student
- `/trainers/` - trainer list
- `/courses/` - course list
- `/sessions/` - training sessions
- `/vacancies/` - job vacancies
- `/interviews/` - interview bookings
- `/admin/` - Django admin

## Branding
The logo in `consultancy/static/consultancy/img/` is a placeholder. Replace it with the office's approved logo and name before business use.

## GitHub
Follow `docs/GIT_GITHUB_GUIDE.md` to create a Git repository and push this project to GitHub.
