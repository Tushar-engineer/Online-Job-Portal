# Interview Preparation Guide (Python, Django, SQL & Project)

This guide contains beginner-friendly interview questions and answers tailored for freshers demonstrating the **Online Job Portal** project.

---

## Part 1: 2-Minute Project Explanation (Say This in Interviews!)

> "My project is an **Online Job Portal** built using **Python**, **Django**, **SQLite**, and **Bootstrap 5**.  
> The goal of the project is to connect job seekers with available job openings in a clean, simple web application.  
> On the user side, a visitor can browse jobs on the home page, search jobs by title, and filter by job type. To apply for a job, the user must register and log in using Django's built-in authentication system. Once logged in, they can apply for a job with one click, and the system prevents duplicate applications using both a database `unique_together` constraint and a view-level check. Users can also track all their submitted applications and statuses on the **My Applications** page.  
> On the admin side, staff users can add, edit, and delete job postings through protected admin-only CRUD views as well as Django's built-in `/admin/` panel, where they can also update application statuses like Pending, Reviewed, Shortlisted, or Rejected.  
> The database has two main custom models—`Job` and `JobApplication`—connected to Django's `User` model using `ForeignKey` relationships."

---

## Part 2: 20 Python Interview Questions & Answers

1. **What is Python?**  
   Python is a high-level, interpreted, dynamically typed programming language known for its readable syntax and large standard library.
2. **What is the difference between a `list` and a `tuple`?**  
   A `list` (`[]`) is mutable (can be changed after creation), while a `tuple` (`()`) is immutable (cannot be changed).
3. **What is a `dictionary` in Python?**  
   A dictionary (`{}`) stores data as `key: value` pairs, allowing fast lookup by key (e.g., Django's `context = {'jobs': jobs}`).
4. **What is the difference between `==` and `is`?**  
   `==` compares values (whether two objects have the same data), while `is` checks identity (whether they point to the exact same object in memory).
5. **What are `*args` and `**kwargs`?**  
   `*args` collects extra positional arguments as a tuple; `**kwargs` collects extra keyword arguments as a dictionary.
6. **What is a decorator in Python?**  
   A decorator is a function that wraps another function to add behavior before or after it runs (e.g., `@login_required` in Django).
7. **What is `self` in a Python class?**  
   `self` refers to the current instance of the class and is used to access its attributes and methods.
8. **What is `__init__`?**  
   `__init__` is the constructor method in Python classes that runs automatically when a new object is created.
9. **What is `__str__`?**  
   `__str__` returns a human-readable string representation of an object (used in our `Job` and `JobApplication` models).
10. **What is PEP 8?**  
    PEP 8 is Python's official style guide for writing clean, readable code (e.g., 4-space indentation, `snake_case` for functions/variables).
11. **What is a virtual environment (`venv`) and why use it?**  
    A virtual environment is an isolated Python folder for a project so its packages (like Django) don't conflict with other projects.
12. **What is the difference between `append()` and `extend()` on a list?**  
    `append(x)` adds `x` as a single element; `extend(iterable)` adds each element from the iterable individually.
13. **What is list comprehension?**  
    A concise way to create a list in one line, e.g., `[x * 2 for x in range(5)]`.
14. **How does exception handling work in Python?**  
    Using `try`, `except`, `else`, and `finally` blocks to catch and handle runtime errors gracefully without crashing.
15. **What is the difference between a module and a package?**  
    A module is a single `.py` file; a package is a folder containing modules and an `__init__.py` file.
16. **What is `None` in Python?**  
    `None` represents the absence of a value (similar to `null` in other languages).
17. **What are `pass`, `break`, and `continue`?**  
    `pass` does nothing (placeholder); `break` exits a loop; `continue` skips to the next iteration.
18. **What is slicing in Python?**  
    Extracting a portion of a sequence using `[start:stop:step]`, e.g., `Job.objects.all()[:6]` gets the first 6 jobs.
19. **What is the difference between `global` and `local` variables?**  
    Local variables are defined inside a function and only accessible there; global variables are defined outside functions.
20. **What is `pip`?**  
    `pip` is Python's package installer used to install libraries like Django (`pip install django`).

---

## Part 3: 20 Django Interview Questions & Answers

1. **What is Django?**  
   Django is a high-level Python web framework that encourages rapid development and clean, pragmatic design ("batteries included").
2. **Explain Django's MVT architecture.**  
   **Model** (database structure), **View** (business logic), **Template** (HTML presentation). URLs route requests to Views, which use Models and render Templates.
3. **What is the difference between a Django Project and an App?**  
   A **Project** (`config`) is the entire website and its settings; an **App** (`jobs`) is a modular component focused on one feature.
4. **What is `manage.py`?**  
   A command-line utility for interacting with the Django project (`runserver`, `migrate`, `createsuperuser`, `test`).
5. **What is `settings.py`?**  
   The central configuration file for `INSTALLED_APPS`, `DATABASES`, `TEMPLATES`, `STATICFILES_DIRS`, and authentication settings.
6. **What is Django ORM?**  
   Object-Relational Mapping allows querying and modifying the database using Python classes and methods instead of raw SQL.
7. **What is the difference between `makemigrations` and `migrate`?**  
   `makemigrations` creates migration files from model changes; `migrate` applies those migrations to the actual database.
8. **What is `QuerySet`?**  
   A collection of database records returned by ORM methods like `Job.objects.all()` or `Job.objects.filter(...)`.
9. **What is `get_object_or_404`?**  
   A shortcut that fetches a single object by condition or automatically returns an HTTP 404 Not Found page if it doesn't exist.
10. **What is CSRF protection (`{% csrf_token %}`)?**  
    Cross-Site Request Forgery protection ensures that POST form submissions actually come from your own website, not a malicious third-party site.
11. **What is `ModelForm`?**  
    A Django form class that automatically generates form fields and validation rules from a database Model (used in `JobForm`).
12. **What is the difference between `GET` and `POST` requests?**  
    `GET` requests retrieve data and pass parameters in the URL (used for job search `?q=Python`); `POST` sends data in the request body to create/update/delete data.
13. **What does `@login_required` do?**  
    A decorator that blocks unauthenticated users from accessing a view and redirects them to `LOGIN_URL`.
14. **How does Django store passwords?**  
    Django hashes passwords using strong algorithms (like PBKDF2) with a random salt—plain-text passwords are never stored.
15. **What is `on_delete=models.CASCADE`?**  
    When the referenced parent object (e.g., `Job` or `User`) is deleted, all related child objects (`JobApplication`) are automatically deleted too.
16. **What is template inheritance (`{% extends 'base.html' %}`)?**  
    Allows child templates to reuse a common layout (navbar, CSS, footer) from `base.html` and only override specific `{% block %}` sections.
17. **What is `{% url 'name' %}` in templates?**  
    A template tag that dynamically generates the URL from `urls.py` by its `name`, avoiding hardcoded paths.
18. **What are Django `messages`?**  
    A built-in framework to show one-time flash notifications (success, warning, error) to the user after an action.
19. **What is `unique_together` in `Meta`?**  
    A database constraint ensuring a combination of fields is unique—used in `JobApplication` (`('user', 'job')`) so a user cannot apply twice to the same job.
20. **What is Django Admin?**  
    A built-in, ready-to-use admin interface (`/admin/`) where authorized staff can view, add, edit, and delete database records.

---

## Part 4: 15 SQL Interview Questions & Answers

1. **What is SQL?**  
   Structured Query Language—the standard language used to store, retrieve, and manage data in relational databases.
2. **What is a Primary Key?**  
   A column (or set of columns) that uniquely identifies each row in a table. It cannot be `NULL` or duplicated.
3. **What is a Foreign Key?**  
   A column in one table that references the Primary Key of another table, creating a relationship between the two tables.
4. **What is the difference between `DELETE` and `TRUNCATE`?**  
   `DELETE` removes specific rows (can use `WHERE`) and can be rolled back; `TRUNCATE` removes all rows in a table quickly without `WHERE`.
5. **What is `SELECT` with `WHERE`?**  
   `SELECT * FROM jobs_job WHERE job_type = 'Remote';` fetches only rows matching the condition.
6. **What is `LIKE` in SQL?**  
   Used for pattern matching in text searches (e.g., `WHERE job_title LIKE '%Python%'`). Django's `icontains` translates to a case-insensitive `LIKE`.
7. **What is an `INNER JOIN`?**  
   Combines rows from two tables where the join condition matches (e.g., joining `JobApplication` with `Job` on `job_id = id`).
8. **What is a `LEFT JOIN`?**  
   Returns all rows from the left table and matching rows from the right table (or `NULL` if no match).
9. **What is `ORDER BY`?**  
   Sorts query results in ascending (`ASC`) or descending (`DESC`) order.
10. **What is `COUNT()`?**  
    An aggregate function that returns the number of rows matching a query (used by `Job.objects.count()`).
11. **What is `DISTINCT`?**  
    Removes duplicate values from query results (`SELECT DISTINCT company_name FROM jobs_job;`).
12. **What is a `UNIQUE` constraint?**  
    Ensures all values (or combinations of values) in a column are unique across the table.
13. **What is Normalization?**  
    Organizing database tables to reduce data redundancy and improve data integrity (e.g., storing `Job` and `JobApplication` in separate tables linked by `ForeignKey`).
14. **What is an Index?**  
    A database data structure that speeds up `SELECT` queries on frequently searched columns (Primary Keys and Foreign Keys are indexed automatically).
15. **What is SQLite?**  
    A lightweight, serverless relational database stored in a single file (`db.sqlite3`), ideal for development and small-to-medium apps.

---

## Part 5: 15 Project-Related Interview Questions & Answers

1. **Why did you choose Django for this project?**  
   Django provides built-in authentication, ORM, form validation, CSRF protection, and an admin panel out of the box, letting me build a secure job portal quickly.
2. **What models did you create and how are they related?**  
   I created `Job` and `JobApplication`. `JobApplication` has two `ForeignKey` fields: one linking to Django's `User` and one linking to `Job` (Many-to-One relationships).
3. **How did you prevent a user from applying twice to the same job?**  
   In two ways: (1) `unique_together = ('user', 'job')` in `JobApplication.Meta` at the database level, and (2) checking `JobApplication.objects.filter(user=request.user, job=job).exists()` in `apply_job` and `job_detail`.
4. **How does job search work in your project?**  
   The search form sends a `GET` request (`?q=...`) to `job_list`. The view filters jobs using `Job.objects.filter(job_title__icontains=query)` for case-insensitive partial matching.
5. **How did you protect the Add, Edit, and Delete job pages?**  
   I used both `@login_required` and `@user_passes_test(is_admin)` where `is_admin` checks `user.is_staff or user.is_superuser`. Regular users cannot access these URLs.
6. **How does `edit_job` know which job to update?**  
   It receives `pk` from the URL (`manage/edit/<int:pk>/`), fetches the job with `get_object_or_404(Job, pk=pk)`, and passes `instance=job` to `JobForm`.
7. **Why did you use a `POST` form for Logout instead of a simple `<a>` link?**  
   Modern Django (5.0+) requires `POST` with a CSRF token for logout to prevent malicious websites from logging users out via hidden image/link tags.
8. **What happens if an unauthenticated user clicks "Apply Now"?**  
   They see a "Login to Apply" button linking to `/login/?next=/jobs/<id>/`, and if someone sends a direct request to `/jobs/<id>/apply/`, `@login_required` redirects them to the login page.
9. **How do users track their application status?**  
   On `/my-applications/`, `my_applications` queries `JobApplication.objects.filter(user=request.user).select_related('job')` and displays color-coded Bootstrap badges for `Pending`, `Reviewed`, `Shortlisted`, and `Rejected`.
10. **What does `select_related('job')` do in `my_applications`?**  
    It performs a SQL `JOIN` so Django fetches the related `Job` details in a single query instead of running a separate query for each application.
11. **How is password validation handled during registration?**  
   `UserRegisterForm` inherits from `UserCreationForm`, which automatically applies Django's `AUTH_PASSWORD_VALIDATORS` (minimum length, not too common, not entirely numeric, not too similar to username).
12. **Why did you use `base.html`?**  
   To avoid repeating the navbar, Bootstrap CDN links, message alerts, and footer on all 9 pages. Every page extends `base.html`.
13. **How can an admin update a candidate's application status?**  
   From `/admin/`, `JobApplicationAdmin` uses `list_editable = ('status',)` so the admin can change statuses directly in the list view.
14. **How did you test your project?**  
   I wrote automated tests in `jobs/tests.py` using Django's `TestCase` and `self.client` to test registration, login/logout, job search, applying, duplicate prevention, and admin CRUD permissions.
15. **What features could you add next to improve this project?**  
   Resume file uploads (`FileField`), email notifications on status change, pagination for large job lists, and company profiles.
