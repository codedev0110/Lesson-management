from django.contrib import admin
from .models import User, Lesson, Enrollment

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'first_name', 'last_name', 'role']
    list_filter = ['role']

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ['name', 'teacher', 'time', 'remaining_spots', 'total_spots']
    list_filter = ['teacher', 'created_at']

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'lesson', 'enrolled_at']