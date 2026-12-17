# Online Job Portal (Python & Django)

A beginner-friendly **Online Job Portal** web application built using **Python**, **Django**, **SQLite**, **HTML/CSS**, and **Bootstrap 5**.  
Users can register, log in, search and view available jobs, apply for jobs, and track their application status. Administrators can add, edit, and delete job postings and manage applications.

---

## Features

1. **Home Page** – Clean hero section with a job search bar and latest job openings.
2. **User Registration** – New users can create an account with Django's built-in password validation.
3. **User Login & Logout** – Secure session-based authentication.
4. **View All Jobs** – Responsive Bootstrap 5 job cards showing title, company, location, salary, and job type.
5. **Search Jobs by Title** – Search jobs by title and optionally filter by job type (`Full-Time`, `Part-Time`, `Internship`, `Remote`, `Contract`).
6. **View Job Details** – Full description, metadata, and application status.
7. **Apply for a Job** – Login-protected application with automatic duplicate application prevention.
8. **My Applications** – Logged-in users can view all jobs they applied for along with their status (`Pending`, `Reviewed`, `Shortlisted`, `Rejected`).
9. **Admin Job Management (CRUD)** – Protected admin-only pages (`Add Job`, `Edit Job`, `Delete Job`) plus Django's built-in `/admin/` panel.

---

## Technologies Used

- **Backend:** Python 3.13, Django
- **Frontend:** HTML5, CSS3, Bootstrap 5, Bootstrap Icons
- **Database:** SQLite (`db.sqlite3`)
- **ORM & Templates:** Django ORM & Django Template Engine

---

## Folder Structure

```text
Online-Job-Portal/
├── manage.py               # Django command-line utility (runserver, migrate, test, createsuperuser)
├── requirements.txt        # List of Python packages required for this project
├── db.sqlite3              # SQLite database file (created after running migrate)
├── config/                 # Main Django project configuration folder
│   ├── __init__.py
│   ├── settings.py         # Project settings (installed apps, database, templates, static files)
│   ├── urls.py             # Root URL router (connects /admin/ and jobs.urls)
│   ├── asgi.py             # ASGI entry point for async servers
│   └── wsgi.py             # WSGI entry point for deployment
├── jobs/                   # Main application folder for job portal logic
│   ├── migrations/         # Database schema migration files
│   ├── admin.py            # Registers Job and JobApplication in Django Admin
│   ├── apps.py             # App configuration
│   ├── forms.py            # Registration, Login, and Job forms
│   ├── models.py           # Database models (Job and JobApplication)
│   ├── tests.py            # Automated tests for all main features
│   ├── urls.py             # App-level URL routes
│   └── views.py            # View functions handling requests and responses
├── templates/              # HTML templates using Django Template Language + Bootstrap 5
│   ├── base.html           # Common layout (navbar, flash messages, footer)
│   ├── home.html           # Home page with search bar & latest jobs
│   ├── register.html       # User registration page
│   ├── login.html          # User login page
│   ├── job_list.html       # All jobs listing + search & filter
│   ├── job_detail.html     # Full job details + Apply button
│   ├── my_applications.html# Logged-in user's submitted applications
│   ├── add_job.html        # Admin-only page to add a new job
│   ├── edit_job.html       # Admin-only page to edit a job
│   └── delete_job.html     # Admin-only confirmation page to delete a job
├── static/
│   └── css/
│       └── style.css       # Custom CSS styles for cards, hero, navbar, and footer
├── README.md               # Project documentation
├── LEARNING_GUIDE.md       # Beginner-friendly Django & database guide
└── INTERVIEW_QUESTIONS.md  # Python, Django, SQL & project interview prep
```

---

## Database Models

### 1. `Job`
| Field | Type | Description |
| --- | --- | --- |
| `id` | BigAutoField (PK) | Auto-generated unique ID |
| `job_title` | CharField | Title of the job |
| `company_name` | CharField | Hiring company name |
| `location` | CharField | Job city or Remote |
| `job_description` | TextField | Detailed job description |
| `salary` | CharField | Salary range or stipend |
| `job_type` | CharField | Full-Time, Part-Time, Internship, Remote, Contract |
| `created_at` | DateTimeField | Timestamp when job was created |

### 2. `JobApplication`
| Field | Type | Description |
| --- | --- | --- |
| `id` | BigAutoField (PK) | Auto-generated unique ID |
| `user` | ForeignKey (`User`) | Applicant (links to Django's built-in User) |
| `job` | ForeignKey (`Job`) | Job applied for |
| `applied_at` | DateTimeField | Timestamp when application was submitted |
| `status` | CharField | Pending, Reviewed, Shortlisted, Rejected |

---

## Installation & How to Run (Windows PowerShell)

1. **Open PowerShell inside the project folder** (`Online-Job-Portal`).

2. **Create and activate a virtual environment** (if not already created):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```
   *(If PowerShell blocks script execution, run `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` first, or call `.\venv\Scripts\python.exe` directly.)*

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Apply database migrations:**
   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create an Admin (Superuser) account:**
   ```powershell
   python manage.py createsuperuser
   ```
   Follow the prompts to enter a username, email, and password.

6. **Run the development server:**
   ```powershell
   python manage.py runserver
   ```

7. **Open in your browser:**
   - Website: `http://127.0.0.1:8000/`
   - Django Admin Panel: `http://127.0.0.1:8000/admin/`

---

## Running Automated Tests

To verify all features work correctly:

```powershell
.\venv\Scripts\python.exe manage.py test
```
