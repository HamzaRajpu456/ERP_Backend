# ERP Backend :

Django + DRF + PostgreSQL.

# Modules :

- Authentication : Role-based (Admin/Manager/User), Gmail invite system, JWT login.
- User Profile : Personal, contact, employment, salary, education, experience, documents.
- Timesheet : Time tracking with start/stop timer.
- Project Management — Board with 9-stage workflow (TODO → Done)

# Setup

1. Clone repo
2. Create virtual environment: `python -m venv venv`
3. Activate: `source venv\Scripts\activate`
4. Install: `pip install -r requirements.txt`
5. Create `.env` file (see `.env.example`)
6. Run migrations: `python manage.py migrate`
7. Create superuser: `python manage.py createsuperuser`
8. Run server: `python manage.py runserver`

# API Modules
- `/api/auth/` — Authentication
- `/api/profile/` — User Profile
- `/api/timesheets/` — Time Tracking
- `/api/projects/` — Project Boards & Tickets
