from django.contrib import admin

from .models import Job, JobApplication


# Customize how the Job model appears inside the Django Admin panel (/admin/).
@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    # Columns shown in the admin list table.
    list_display = ('id', 'job_title', 'company_name', 'location', 'job_type', 'salary', 'created_at')
    # Sidebar filters for quick filtering.
    list_filter = ('job_type', 'location', 'created_at')
    # Search box fields in the admin panel.
    search_fields = ('job_title', 'company_name', 'location')


# Customize how the JobApplication model appears inside the Django Admin panel.
@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'job', 'status', 'applied_at')
    list_filter = ('status', 'applied_at')
    search_fields = ('user__username', 'job__job_title', 'job__company_name')
    # Allow admin to change application status directly from the list view.
    list_editable = ('status',)
