from django.conf import settings
from django.db import models
from django.utils import timezone


class Trainer(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=25, blank=True)
    location = models.CharField(max_length=120, blank=True)
    languages = models.CharField(max_length=150, blank=True)
    specialization = models.CharField(max_length=120, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Course(models.Model):
    name = models.CharField(max_length=120, unique=True)
    sector = models.CharField(max_length=100)
    duration = models.CharField(max_length=60, blank=True)
    trainer = models.ForeignKey(Trainer, null=True, blank=True, on_delete=models.SET_NULL, related_name="courses")
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    STATUS_CHOICES = [
        ("Active", "Active"), ("Inactive", "Inactive"), ("Completed", "Completed")
    ]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    phone = models.CharField(max_length=25, blank=True)
    location = models.CharField(max_length=120, blank=True)
    country = models.CharField(max_length=80, default="United Kingdom")
    language = models.CharField(max_length=80, blank=True)
    course = models.ForeignKey(Course, null=True, blank=True, on_delete=models.SET_NULL, related_name="students")
    trainer = models.ForeignKey(Trainer, null=True, blank=True, on_delete=models.SET_NULL, related_name="students")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Active")
    joined_on = models.DateField(default=timezone.localdate)

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class TrainingSession(models.Model):
    STATUS_CHOICES = [("Scheduled", "Scheduled"), ("Completed", "Completed"), ("Cancelled", "Cancelled")]
    title = models.CharField(max_length=150)
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="sessions")
    trainer = models.ForeignKey(Trainer, on_delete=models.CASCADE, related_name="sessions")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    meeting_link = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Scheduled")

    def __str__(self):
        return self.title


class Vacancy(models.Model):
    company_name = models.CharField(max_length=150)
    job_title = models.CharField(max_length=150)
    sector = models.CharField(max_length=100)
    location = models.CharField(max_length=120)
    openings = models.PositiveIntegerField(default=1)
    experience = models.CharField(max_length=80, blank=True)
    description = models.TextField()
    deadline = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.job_title} - {self.company_name}"


class InterviewBooking(models.Model):
    STATUS_CHOICES = [
        ("Scheduled", "Scheduled"), ("Completed", "Completed"),
        ("Selected", "Selected"), ("Rejected", "Rejected"),
        ("On Hold", "On Hold"), ("Cancelled", "Cancelled")
    ]
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name="interviews")
    vacancy = models.ForeignKey(Vacancy, on_delete=models.CASCADE, related_name="interviews")
    interview_at = models.DateTimeField()
    meeting_link = models.URLField(blank=True)
    coordinator = models.CharField(max_length=120, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="Scheduled")
    feedback = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["interview_at"]

    def __str__(self):
        return f"{self.student} / {self.vacancy} / {self.interview_at:%d %b %Y %H:%M}"


class OfficeNote(models.Model):
    student = models.ForeignKey(Student, null=True, blank=True, on_delete=models.CASCADE, related_name="notes")
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=150)
    body = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
