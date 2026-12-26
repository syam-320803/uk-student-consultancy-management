from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from consultancy.models import Trainer, Course, Student, Vacancy, InterviewBooking


class Command(BaseCommand):
    help = "Create sample consultancy data for local demonstrations."

    def handle(self, *args, **options):
        def user_for(username, first, last, email):
            user, _ = User.objects.get_or_create(
                username=username,
                defaults={"first_name": first, "last_name": last, "email": email}
            )
            user.set_password("DemoPass123!")
            user.save()
            return user

        trainer_user = user_for("trainer_demo", "Alex", "Morgan", "trainer@example.test")
        trainer, _ = Trainer.objects.get_or_create(
            user=trainer_user,
            defaults={"phone": "+44 7000 000001", "location": "London", "languages": "English", "specialization": "Data Analytics"}
        )

        hr_user = user_for("hr_demo", "Taylor", "Reed", "hr@example.test")
        student_user = user_for("student_demo", "Jamie", "Patel", "student@example.test")
        admin_user = user_for("admin_demo", "Demo", "Admin", "admin@example.test")
        if not admin_user.is_staff:
            admin_user.is_staff = True
            admin_user.is_superuser = True
            admin_user.save()

        course, _ = Course.objects.get_or_create(
            name="Data Analyst",
            defaults={"sector": "Data & Analytics", "duration": "12 weeks", "trainer": trainer}
        )
        Course.objects.get_or_create(
            name="AWS Cloud Practitioner",
            defaults={"sector": "Cloud Computing", "duration": "8 weeks", "trainer": trainer}
        )
        student, _ = Student.objects.get_or_create(
            user=student_user,
            defaults={"phone": "+44 7000 000002", "location": "Manchester", "language": "English", "course": course, "trainer": trainer, "status": "Active"}
        )
        vacancy, _ = Vacancy.objects.get_or_create(
            company_name="Example Technology Ltd",
            job_title="Junior Data Analyst",
            defaults={"sector": "Data & Analytics", "location": "London", "openings": 2, "experience": "Entry level", "description": "Sample vacancy for demonstration."}
        )
        InterviewBooking.objects.get_or_create(
            student=student,
            vacancy=vacancy,
            defaults={"interview_at": timezone.now() + timedelta(days=3), "coordinator": "Demo HR", "status": "Scheduled"}
        )
        self.stdout.write(self.style.SUCCESS("Demo data created. Demo password: DemoPass123!"))
