from django.contrib import admin
from .models import Trainer, Course, Student, TrainingSession, Vacancy, InterviewBooking, OfficeNote

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "phone", "course", "trainer", "status", "location")
    list_filter = ("status", "course", "location")
    search_fields = ("user__first_name", "user__last_name", "user__email", "phone")

@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "specialization", "location", "is_active")
    search_fields = ("user__first_name", "user__last_name", "specialization")

admin.site.register(Course)
admin.site.register(TrainingSession)
admin.site.register(Vacancy)
admin.site.register(InterviewBooking)
admin.site.register(OfficeNote)
