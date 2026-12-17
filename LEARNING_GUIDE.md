# Beginner's Learning Guide: Online Job Portal

Welcome! This guide explains every concept used in this project in simple English so you can understand how Django works and explain it confidently in interviews.

---

## 1. Python Basics Used in This Project

- **Functions (`def`):** Reusable blocks of code. In `views.py`, every page is handled by a Python function like `def home(request):`.
- **Classes (`class`):** Blueprints for objects. In `models.py` and `forms.py`, we use classes (`class Job(models.Model):`) to define database tables and HTML forms.
- **Dictionaries (`{}`):** Key-value pairs. We pass data from views to HTML templates using a `context` dictionary, e.g. `{'jobs': jobs}`.
- **Lists & Tuples (`[]`, `()`):** Ordered collections. Used for `JOB_TYPE_CHOICES`, `STATUS_CHOICES`, and `urlpatterns`.
- **Decorators (`@login_required`, `@user_passes_test`):** Extra wrappers placed above a function to add rules (like checking if a user is logged in) before running the function.
- **Modules & Imports (`from ... import ...`):** Splitting code into clean files (`models.py`, `views.py`, `forms.py`) and importing what we need.

---

## 2. What is Django?

**Django** is a free, open-source Python web framework. Instead of writing everything from scratch (like database connections, user login, password hashing, and admin dashboards), Django gives you built-in tools so you can build secure websites quickly.

---

## 3. MVT Architecture (Model - View - Template)

Django follows the **MVT** pattern:

1. **Model (`models.py`):** Handles data and the database structure.
2. **View (`views.py`):** Contains the Python logic. It receives a web request, talks to the Model, and sends data to a Template.
3. **Template (`templates/*.html`):** The HTML page shown to the user in the browser.

**How a request flows:**
`User clicks a link` -> `urls.py` matches the URL -> `views.py` runs Python logic -> `models.py` fetches data from SQLite -> `views.py` renders `templates/*.html` -> `Browser displays the page`.

---

## 4. Database Concepts (Simple English)

- **What is a Database?**  
  A structured place to store data permanently (even after the server stops). We use **SQLite**, which stores the entire database in a single file (`db.sqlite3`).
- **What is a Table?**  
  Like an Excel spreadsheet inside the database. Each table has rows (records) and columns (fields).
- **What is a Model?**  
  A Python class in `models.py` that represents a database table. `Job` is a model -> Django creates a `jobs_job` table.
- **What is a Primary Key (PK)?**  
  A unique ID number for every row in a table (no two rows can have the same Primary Key). Django automatically creates an `id` field as the Primary Key.
- **What is a Foreign Key (FK)?**  
  A link from one table to another table's Primary Key. In `JobApplication`:
  - `user = models.ForeignKey(User, ...)` links each application to the User who applied.
  - `job = models.ForeignKey(Job, ...)` links each application to the Job they applied for.
  - `on_delete=models.CASCADE` means if a Job or User is deleted, its related applications are automatically deleted too.
- **What is Django ORM (Object-Relational Mapping)?**  
  ORM lets you talk to the database using Python instead of writing raw SQL queries. For example:
  - `Job.objects.all()` gets all jobs (`SELECT * FROM jobs_job;`).
  - `Job.objects.filter(job_title__icontains='Python')` searches jobs containing "Python".
  - `JobApplication.objects.create(user=request.user, job=job)` inserts a new row.
- **What are Migrations?**  
  When you create or edit a model in `models.py`, the database doesn't know yet.
  - `python manage.py makemigrations` creates a blueprint file describing the change.
  - `python manage.py migrate` applies that blueprint to `db.sqlite3` to create/update the tables.

---

## 5. URLs (`urls.py`)

`config/urls.py` is the main entry point. It sends `/admin/` to Django Admin and everything else `''` to `jobs/urls.py`.  
In `jobs/urls.py`, each `path()` connects a URL pattern to a view function and gives it a `name` (e.g., `name='job_detail'`) so templates can use `{% url 'job_detail' job.pk %}` instead of hardcoding URLs.

---

## 6. Forms (`forms.py`)

Forms collect and validate user input:
- `UserRegisterForm` extends Django's `UserCreationForm` (adds `first_name`, `last_name`, `email`).
- `UserLoginForm` extends `AuthenticationForm`.
- `JobForm` is a `ModelForm` that automatically builds form fields from the `Job` model.
- Every HTML `<form method="post">` includes `{% csrf_token %}` to protect against **CSRF** (Cross-Site Request Forgery) attacks.

---

## 7. CRUD Operations

**CRUD** stands for the four basic database operations:
- **C - Create:** `add_job` view saves a new `Job` (`form.save()`).
- **R - Read:** `job_list` and `job_detail` views fetch jobs (`Job.objects.all()`, `get_object_or_404(Job, pk=pk)`).
- **U - Update:** `edit_job` view loads an existing job (`JobForm(request.POST, instance=job)`) and saves changes.
- **D - Delete:** `delete_job` view deletes a job (`job.delete()`).

---

## 8. Django Authentication (Simple English)

Authentication answers two questions: **"Who are you?"** and **"Are you allowed here?"**
- Django's built-in `User` model stores `username`, `email`, `password` (securely hashed, never plain text!), and `is_staff` (whether the user is an admin).
- **Password Validation:** Configured in `config/settings.py` (`AUTH_PASSWORD_VALIDATORS`) so weak passwords like `123456` are rejected during registration.
- **Session:** When `login(request, user)` runs, Django stores a session cookie in the browser so the user stays logged in across pages.
- **`@login_required`:** Protects `apply_job`, `my_applications`, and admin views. If an unauthenticated user visits them, Django redirects to `LOGIN_URL` (`/login/`).
- **`@user_passes_test(is_admin)`:** Ensures only staff/superuser accounts can access `add_job`, `edit_job`, and `delete_job`.

---

## 9. How the Complete Application Works

1. A visitor opens `/` -> sees the **Home Page** with a search bar and latest jobs.
2. They click **Register** -> create an account -> redirected to **Login**.
3. After logging in, they browse `/jobs/` or search by title (e.g., `?q=Python`).
4. They click a job card -> `/jobs/1/` shows the **Job Details**.
5. They click **Apply Now** -> `apply_job` checks if they already applied; if not, it creates a `JobApplication` with `status='Pending'`.
6. They visit **My Applications** (`/my-applications/`) -> sees all their applied jobs and statuses.
7. An **Admin** logs in -> can add/edit/delete jobs from the navbar or manage both jobs and application statuses from `/admin/`.
