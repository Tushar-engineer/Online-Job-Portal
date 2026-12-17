from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from .models import Job, JobApplication


# Automated tests to verify all main features of the Online Job Portal.
class JobPortalTests(TestCase):
    def setUp(self):
        # Create a regular job-seeker user.
        self.user = User.objects.create_user(
            username='fresher1',
            email='fresher1@example.com',
            password='StrongPassword@123',
        )
        # Create an admin/staff user for Job CRUD tests.
        self.admin_user = User.objects.create_user(
            username='admin1',
            email='admin1@example.com',
            password='AdminPassword@123',
            is_staff=True,
        )
        # Create two sample jobs.
        self.job1 = Job.objects.create(
            job_title='Junior Python Developer',
            company_name='TechNova Solutions',
            location='Bengaluru, India',
            job_description='Build backend APIs using Python and Django.',
            salary='4 - 6 LPA',
            job_type='Full-Time',
        )
        self.job2 = Job.objects.create(
            job_title='Frontend Intern',
            company_name='PixelCraft Studio',
            location='Remote',
            job_description='Create responsive UI with HTML, CSS, and Bootstrap.',
            salary='15,000 / month',
            job_type='Internship',
        )

    def test_user_registration(self):
        response = self.client.post(reverse('register'), {
            'username': 'newuser',
            'first_name': 'New',
            'last_name': 'User',
            'email': 'newuser@example.com',
            'password1': 'ComplexPass@2026',
            'password2': 'ComplexPass@2026',
        })
        self.assertEqual(response.status_code, 302)
        self.assertTrue(User.objects.filter(username='newuser').exists())

    def test_login_and_logout(self):
        login_response = self.client.post(reverse('login'), {
            'username': 'fresher1',
            'password': 'StrongPassword@123',
        })
        self.assertEqual(login_response.status_code, 302)
        self.assertTrue('_auth_user_id' in self.client.session)

        logout_response = self.client.post(reverse('logout'))
        self.assertEqual(logout_response.status_code, 302)
        self.assertFalse('_auth_user_id' in self.client.session)

    def test_home_and_job_listing(self):
        home_response = self.client.get(reverse('home'))
        self.assertEqual(home_response.status_code, 200)
        self.assertContains(home_response, 'Junior Python Developer')

        list_response = self.client.get(reverse('job_list'))
        self.assertEqual(list_response.status_code, 200)
        self.assertContains(list_response, 'Frontend Intern')

    def test_job_search_by_title(self):
        response = self.client.get(reverse('job_list'), {'q': 'Python'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Junior Python Developer')
        self.assertNotContains(response, 'Frontend Intern')

    def test_job_detail_page(self):
        response = self.client.get(reverse('job_detail', args=[self.job1.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'TechNova Solutions')

    def test_apply_job_requires_login(self):
        response = self.client.post(reverse('apply_job', args=[self.job1.pk]))
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response.url)

    def test_apply_job_and_prevent_duplicate(self):
        self.client.login(username='fresher1', password='StrongPassword@123')

        # First application should succeed.
        first_apply = self.client.post(reverse('apply_job', args=[self.job1.pk]))
        self.assertEqual(first_apply.status_code, 302)
        self.assertEqual(JobApplication.objects.filter(user=self.user, job=self.job1).count(), 1)

        # Second application to the same job must not create a duplicate.
        second_apply = self.client.post(reverse('apply_job', args=[self.job1.pk]))
        self.assertEqual(second_apply.status_code, 302)
        self.assertEqual(JobApplication.objects.filter(user=self.user, job=self.job1).count(), 1)

    def test_my_applications_page(self):
        JobApplication.objects.create(user=self.user, job=self.job1, status='Shortlisted')
        self.client.login(username='fresher1', password='StrongPassword@123')

        response = self.client.get(reverse('my_applications'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Junior Python Developer')
        self.assertContains(response, 'Shortlisted')

    def test_admin_job_crud_and_permission_protection(self):
        # Regular user should not be allowed to add a job.
        self.client.login(username='fresher1', password='StrongPassword@123')
        denied = self.client.get(reverse('add_job'))
        self.assertEqual(denied.status_code, 302)

        # Admin user can add, edit, and delete a job.
        self.client.login(username='admin1', password='AdminPassword@123')

        add_resp = self.client.post(reverse('add_job'), {
            'job_title': 'Django Backend Engineer',
            'company_name': 'CloudPeak',
            'location': 'Pune, India',
            'job_type': 'Full-Time',
            'salary': '5 - 7 LPA',
            'job_description': 'Develop web apps using Django ORM.',
        })
        self.assertEqual(add_resp.status_code, 302)
        created_job = Job.objects.get(job_title='Django Backend Engineer')

        edit_resp = self.client.post(reverse('edit_job', args=[created_job.pk]), {
            'job_title': 'Senior Django Engineer',
            'company_name': 'CloudPeak',
            'location': 'Pune, India',
            'job_type': 'Remote',
            'salary': '8 - 10 LPA',
            'job_description': 'Updated description.',
        })
        self.assertEqual(edit_resp.status_code, 302)
        created_job.refresh_from_db()
        self.assertEqual(created_job.job_title, 'Senior Django Engineer')

        delete_resp = self.client.post(reverse('delete_job', args=[created_job.pk]))
        self.assertEqual(delete_resp.status_code, 302)
        self.assertFalse(Job.objects.filter(pk=created_job.pk).exists())
