from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("students/", views.student_list, name="student_list"),
    path("students/add/", views.student_add, name="student_add"),
    path("trainers/", views.trainer_list, name="trainer_list"),
    path("courses/", views.course_list, name="course_list"),
    path("sessions/", views.session_list, name="session_list"),
    path("sessions/add/", views.session_add, name="session_add"),
    path("vacancies/", views.vacancy_list, name="vacancy_list"),
    path("vacancies/add/", views.vacancy_add, name="vacancy_add"),
    path("interviews/", views.interview_list, name="interview_list"),
    path("interviews/add/", views.interview_add, name="interview_add"),
]
