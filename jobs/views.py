from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.shortcuts import get_object_or_404, redirect, render

from .forms import JobForm, UserLoginForm, UserRegisterForm
from .models import Job, JobApplication


# Helper function that returns True only if the user is an admin/staff member.
def is_admin(user):
    return user.is_staff or user.is_superuser


# Home Page: Displays the hero search bar and the latest 6 jobs.
def home(request):
    latest_jobs = Job.objects.all()[:6]
    total_jobs = Job.objects.count()
    total_companies = Job.objects.values('company_name').distinct().count()

    context = {
        'latest_jobs': latest_jobs,
        'total_jobs': total_jobs,
        'total_companies': total_companies,
    }
    return render(request, 'home.html', context)


# Register Page: Allows a new user to create an account.
def register_view(request):
    # If the user is already logged in, send them to the home page.
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account created successfully! Please log in.')
            return redirect('login')
    else:
        form = UserRegisterForm()

    return render(request, 'register.html', {'form': form})


# Login Page: Authenticates an existing user and starts a session.
def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f'Welcome back, {user.username}!')
            # Redirect to the page the user originally wanted, or home.
            next_url = request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url)
    else:
        form = UserLoginForm()

    return render(request, 'login.html', {'form': form})


# Logout View: Ends the user's session safely via POST request.
def logout_view(request):
    if request.method == 'POST':
        logout(request)
        messages.info(request, 'You have been logged out.')
    return redirect('home')


# Job Listing Page: Shows all jobs and supports searching by job title.
def job_list(request):
    # Get the search text from the URL query string (e.g., /jobs/?q=python).
    query = request.GET.get('q', '').strip()
    job_type = request.GET.get('job_type', '').strip()

    jobs = Job.objects.all()

    # Filter jobs by title if the user entered a search query.
    if query:
        jobs = jobs.filter(job_title__icontains=query)

    # Optional filter by job type (Full-Time, Remote, etc.).
    if job_type:
        jobs = jobs.filter(job_type=job_type)

    context = {
        'jobs': jobs,
        'query': query,
        'selected_job_type': job_type,
        'job_types': Job.JOB_TYPE_CHOICES,
    }
    return render(request, 'job_list.html', context)


# Job Details Page: Shows full details of a single job.
def job_detail(request, pk):
    # Fetch the job by primary key (id), or show a 404 page if it does not exist.
    job = get_object_or_404(Job, pk=pk)

    # Check whether the logged-in user has already applied for this job.
    has_applied = False
    if request.user.is_authenticated:
        has_applied = JobApplication.objects.filter(user=request.user, job=job).exists()

    context = {
        'job': job,
        'has_applied': has_applied,
    }
    return render(request, 'job_detail.html', context)


# Apply for a Job: Only logged-in users can access this view.
@login_required
def apply_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        # Prevent duplicate applications by checking if a record already exists.
        already_applied = JobApplication.objects.filter(user=request.user, job=job).exists()

        if already_applied:
            messages.warning(request, 'You have already applied for this job.')
        else:
            JobApplication.objects.create(user=request.user, job=job)
            messages.success(request, f'Successfully applied for "{job.job_title}"!')

    return redirect('job_detail', pk=job.pk)


# My Applications Page: Shows all jobs that the logged-in user has applied for.
@login_required
def my_applications(request):
    applications = JobApplication.objects.filter(user=request.user).select_related('job')
    return render(request, 'my_applications.html', {'applications': applications})


# Add Job Page (Admin Only): Allows staff/admin users to post a new job.
@login_required
@user_passes_test(is_admin)
def add_job(request):
    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save()
            messages.success(request, f'Job "{job.job_title}" added successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm()

    return render(request, 'add_job.html', {'form': form})


# Edit Job Page (Admin Only): Allows staff/admin users to update an existing job.
@login_required
@user_passes_test(is_admin)
def edit_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        # instance=job tells Django to update this existing job instead of creating a new one.
        form = JobForm(request.POST, instance=job)
        if form.is_valid():
            form.save()
            messages.success(request, f'Job "{job.job_title}" updated successfully!')
            return redirect('job_detail', pk=job.pk)
    else:
        form = JobForm(instance=job)

    return render(request, 'edit_job.html', {'form': form, 'job': job})


# Delete Job Confirmation Page (Admin Only): Confirms before deleting a job.
@login_required
@user_passes_test(is_admin)
def delete_job(request, pk):
    job = get_object_or_404(Job, pk=pk)

    if request.method == 'POST':
        title = job.job_title
        job.delete()
        messages.success(request, f'Job "{title}" has been deleted.')
        return redirect('job_list')

    return render(request, 'delete_job.html', {'job': job})
