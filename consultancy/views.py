from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import Student, Trainer, Course, Vacancy, InterviewBooking, TrainingSession
from .forms import StudentForm, VacancyForm, InterviewBookingForm, TrainingSessionForm


@login_required
def dashboard(request):
    context = {
        "total_students": Student.objects.count(),
        "active_students": Student.objects.filter(status="Active").count(),
        "total_trainers": Trainer.objects.filter(is_active=True).count(),
        "total_courses": Course.objects.filter(is_active=True).count(),
        "open_vacancies": Vacancy.objects.filter(is_active=True).count(),
        "upcoming_interviews": InterviewBooking.objects.filter(status="Scheduled").count(),
        "selected_count": InterviewBooking.objects.filter(status="Selected").count(),
        "rejected_count": InterviewBooking.objects.filter(status="Rejected").count(),
        "recent_interviews": InterviewBooking.objects.select_related("student__user", "vacancy")[:6],
    }
    return render(request, "consultancy/dashboard.html", context)


@login_required
def student_list(request):
    query = request.GET.get("q", "").strip()
    students = Student.objects.select_related("user", "course", "trainer__user")
    if query:
        students = students.filter(
            Q(user__first_name__icontains=query) |
            Q(user__last_name__icontains=query) |
            Q(user__email__icontains=query) |
            Q(phone__icontains=query)
        )
    return render(request, "consultancy/student_list.html", {"students": students, "query": query})


@login_required
def student_add(request):
    form = StudentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "consultancy/form.html", {"form": form, "page_title": "Add student"})


@login_required
def trainer_list(request):
    trainers = Trainer.objects.select_related("user").all()
    return render(request, "consultancy/trainer_list.html", {"trainers": trainers})


@login_required
def course_list(request):
    courses = Course.objects.select_related("trainer__user").all()
    return render(request, "consultancy/course_list.html", {"courses": courses})


@login_required
def session_list(request):
    sessions = TrainingSession.objects.select_related("course", "trainer__user").order_by("starts_at")
    return render(request, "consultancy/session_list.html", {"sessions": sessions})


@login_required
def vacancy_list(request):
    vacancies = Vacancy.objects.filter(is_active=True).order_by("-created_at")
    return render(request, "consultancy/vacancy_list.html", {"vacancies": vacancies})


@login_required
def vacancy_add(request):
    form = VacancyForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("vacancy_list")
    return render(request, "consultancy/form.html", {"form": form, "page_title": "Add vacancy"})


@login_required
def interview_list(request):
    interviews = InterviewBooking.objects.select_related("student__user", "vacancy").all()
    return render(request, "consultancy/interview_list.html", {"interviews": interviews})


@login_required
def interview_add(request):
    form = InterviewBookingForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("interview_list")
    return render(request, "consultancy/form.html", {"form": form, "page_title": "Book interview"})


@login_required
def session_add(request):
    form = TrainingSessionForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("session_list")
    return render(request, "consultancy/form.html", {"form": form, "page_title": "Schedule training session"})
