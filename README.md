# EventHub — Event Management System

A full-stack Event Management System built with **Django**, **MySQL**, and **Bootstrap 5**.

---

## Features

- Role-based auth: Admin · Organizer · User
- Event CRUD with image upload
- Booking system with ticket selection
- Search & filter events
- Pagination
- Admin, Organizer, and User dashboards

---

## Tech Stack

| Layer    | Technology             |
|----------|------------------------|
| Backend  | Python 3.10+ / Django 4.2 |
| Database | MySQL 8.0+             |
| Frontend | Bootstrap 5 · Vanilla JS |
| Images   | Pillow                 |
| Forms    | django-crispy-forms    |

---

## Step-by-Step Setup

### 1. Clone / unzip the project

```bash
cd event_management_system
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up MySQL database

Log into MySQL and run:

```sql
CREATE DATABASE event_management_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'ems_user'@'localhost' IDENTIFIED BY 'your_password_here';
GRANT ALL PRIVILEGES ON event_management_db.* TO 'ems_user'@'localhost';
FLUSH PRIVILEGES;
EXIT;
```

### 5. Configure database credentials

Open `core/settings.py` and update:

```python
DATABASES = {
    'default': {
        'ENGINE':   'django.db.backends.mysql',
        'NAME':     'event_management_db',
        'USER':     'ems_user',
        'PASSWORD': 'your_password_here',   # ← your actual MySQL password
        'HOST':     'localhost',
        'PORT':     '3306',
    }
}
```

### 6. Run migrations

```bash
python manage.py makemigrations users
python manage.py makemigrations events
python manage.py makemigrations bookings
python manage.py migrate
```

### 7. Load seed data (categories + demo accounts)

```bash
python manage.py shell < seed_data.py
```

This creates:
- Categories: Music, Technology, Sports, Food & Drink, Arts, Business, Health, Education
- Admin account: `admin` / `admin123`
- Organizer account: `organizer1` / `organizer123`
- 3 sample events

### 8. (Optional) Create your own superuser

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open your browser → **http://127.0.0.1:8000**

---

## URL Reference

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/events/` | Browse all events |
| `/events/create/` | Create event (organizer+) |
| `/events/<slug>/` | Event detail |
| `/users/login/` | Login |
| `/users/register/` | Register |
| `/users/dashboard/admin/` | Admin dashboard |
| `/users/dashboard/organizer/` | Organizer dashboard |
| `/users/dashboard/user/` | User bookings dashboard |
| `/users/manage/users/` | Manage users (admin only) |
| `/bookings/book/<slug>/` | Book an event |
| `/admin/` | Django admin panel |

---

## Project Structure

```
event_management_system/
├── core/               ← Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── users/              ← Auth & dashboards
│   ├── models.py       ← CustomUser with roles
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── events/             ← Event CRUD
│   ├── models.py       ← Event, Category
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── bookings/           ← Booking system
│   ├── models.py       ← Booking
│   ├── views.py
│   ├── forms.py
│   └── urls.py
├── templates/          ← All HTML templates
│   ├── base.html
│   ├── home.html
│   ├── events/
│   ├── users/
│   └── bookings/
├── static/
│   ├── css/style.css
│   └── js/main.js
├── media/              ← Uploaded images (auto-created)
├── seed_data.py
├── requirements.txt
└── manage.py
```

---

## Demo Accounts

| Role | Username | Password |
|------|----------|----------|
| Admin | `admin` | `admin123` |
| Organizer | `organizer1` | `organizer123` |
| User | Register yourself | — |

---

## Troubleshooting

**`ModuleNotFoundError: No module named 'MySQLdb'`**
```bash
pip install mysqlclient
```

**`django.db.utils.OperationalError: (1045, 'Access denied')`**
→ Check `USER` and `PASSWORD` in `settings.py`

**`django.db.utils.OperationalError: (1049, 'Unknown database')`**
→ Make sure you created the database in MySQL first

**Images not showing**
→ Make sure `media/` folder exists and `DEBUG = True` in settings

**`TemplateDoesNotExist`**
→ Confirm `'DIRS': [BASE_DIR / 'templates']` in `TEMPLATES` in settings.py
