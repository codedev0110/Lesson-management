from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = [
        ('muellim', 'Müəllim'),
        ('sagird', 'Şagird'),
    ]
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='sagird')

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

class Lesson(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='taught_lessons')
    name = models.CharField(max_length=100)
    time = models.CharField(max_length=50)
    total_spots = models.IntegerField()
    remaining_spots = models.IntegerField()
    location = models.CharField(max_length=100)
    students = models.ManyToManyField(User, through='Enrollment', related_name='enrolled_lessons')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.teacher.get_full_name()}"

class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE)
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['student', 'lesson']