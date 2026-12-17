from django.urls import path

from . import views

# URL patterns map browser URLs (paths) to Python view functions.
urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/<int:pk>/', views.job_detail, name='job_detail'),

    # User authentication pages
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    # Job application pages (login required)
    path('jobs/<int:pk>/apply/', views.apply_job, name='apply_job'),
    path('my-applications/', views.my_applications, name='my_applications'),

    # Admin-only job management pages (CRUD)
    path('manage/add/', views.add_job, name='add_job'),
    path('manage/edit/<int:pk>/', views.edit_job, name='edit_job'),
    path('manage/delete/<int:pk>/', views.delete_job, name='delete_job'),
]
