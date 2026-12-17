from django.contrib.auth.models import User
from django.db import models


# This model stores information about available jobs in the database.
# In Django, each model class becomes a table in the SQLite database.
class Job(models.Model):
    # Choices for the job_type dropdown field.
    JOB_TYPE_CHOICES = [
        ('Full-Time', 'Full-Time'),
        ('Part-Time', 'Part-Time'),
        ('Internship', 'Internship'),
        ('Remote', 'Remote'),
        ('Contract', 'Contract'),
    ]

    # Django automatically creates an 'id' field (AutoField/BigAutoField) as the Primary Key.
    # This field stores the job title (up to 200 characters).
    job_title = models.CharField(max_length=200)

    # This field stores the name of the hiring company.
    company_name = models.CharField(max_length=200)

    # This field stores the job location (e.g., "Pune, India" or "Remote").
    location = models.CharField(max_length=200)

    # TextField is used for long text like detailed job descriptions.
    job_description = models.TextField()

    # This field stores the salary range or package as text (e.g., "4-6 LPA").
    salary = models.CharField(max_length=100)

    # This field stores whether the job is Full-Time, Part-Time, Internship, etc.
    job_type = models.CharField(
        max_length=50,
        choices=JOB_TYPE_CHOICES,
        default='Full-Time',
    )

    # auto_now_add=True automatically saves the date and time when the job is created.
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # Show the newest jobs first by default.
        ordering = ['-created_at']

    def __str__(self):
        # This readable text is shown in Django Admin and shell output.
        return f"{self.job_title} at {self.company_name}"


# This model stores job applications submitted by registered users.
class JobApplication(models.Model):
    # Choices for tracking the current status of a user's application.
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Reviewed', 'Reviewed'),
        ('Shortlisted', 'Shortlisted'),
        ('Rejected', 'Rejected'),
    ]

    # ForeignKey creates a Many-to-One relationship:
    # One user can apply for many jobs. If the user is deleted, their applications are also deleted (CASCADE).
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='applications',
    )

    # ForeignKey connects each application to a specific Job.
    # One job can receive many applications.
    job = models.ForeignKey(
        Job,
        on_delete=models.CASCADE,
        related_name='applications',
    )

    # Automatically records when the user applied for the job.
    applied_at = models.DateTimeField(auto_now_add=True)

    # Stores the application status so the user can track progress.
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending',
    )

    class Meta:
        # Prevent the same user from applying to the same job twice at the database level.
        unique_together = ('user', 'job')
        # Show the most recent applications first.
        ordering = ['-applied_at']

    def __str__(self):
        return f"{self.user.username} -> {self.job.job_title} ({self.status})"
