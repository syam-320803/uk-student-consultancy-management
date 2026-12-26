from django import forms
from .models import Student, Vacancy, InterviewBooking, TrainingSession


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["user", "phone", "location", "country", "language", "course", "trainer", "status"]


class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ["company_name", "job_title", "sector", "location", "openings", "experience", "description", "deadline", "is_active"]
        widgets = {"deadline": forms.DateInput(attrs={"type": "date"})}


class InterviewBookingForm(forms.ModelForm):
    class Meta:
        model = InterviewBooking
        fields = ["student", "vacancy", "interview_at", "meeting_link", "coordinator", "status", "feedback"]
        widgets = {"interview_at": forms.DateTimeInput(attrs={"type": "datetime-local"})}


class TrainingSessionForm(forms.ModelForm):
    class Meta:
        model = TrainingSession
        fields = ["title", "course", "trainer", "starts_at", "ends_at", "meeting_link", "notes", "status"]
        widgets = {
            "starts_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
            "ends_at": forms.DateTimeInput(attrs={"type": "datetime-local"}),
        }
