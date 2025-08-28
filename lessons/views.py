from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import User, Lesson, Enrollment
from .forms import SignUpForm, LessonForm

def home(request):
    return render(request, 'registration/home.html')

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'{username} hesabı yaradıldı!')
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'registration/signup.html', {'form': form})

@login_required
def dashboard(request):
    if request.user.role == 'muellim':
        lessons = Lesson.objects.filter(teacher=request.user)
        return render(request, 'lessons/teacher_dashboard.html', {'lessons': lessons})
    else:
        lessons = Lesson.objects.filter(remaining_spots__gt=0)
        enrolled_lessons = request.user.enrolled_lessons.all()
        return render(request, 'lessons/student_dashboard.html', {
            'lessons': lessons,
            'enrolled_lessons': enrolled_lessons
        })

@login_required
def add_lesson(request):
    if request.user.role != 'muellim':
        messages.error(request, 'Yalnız müəllimlər dərs əlavə edə bilər.')
        return redirect('dashboard')
    
    if request.method == 'POST':
        form = LessonForm(request.POST)
        if form.is_valid():
            lesson = form.save(commit=False)
            lesson.teacher = request.user
            lesson.remaining_spots = lesson.total_spots
            lesson.save()
            messages.success(request, 'Dərs uğurla əlavə edildi!')
            return redirect('dashboard')
    else:
        form = LessonForm()
    
    return render(request, 'lessons/add_lesson.html', {'form': form})

@login_required
@csrf_exempt
def enroll_lesson(request, lesson_id):
    if request.user.role != 'sagird':
        return JsonResponse({'success': False, 'message': 'Yalnız şagirdlər dərsə yazıla bilər.'})
    
    lesson = get_object_or_404(Lesson, id=lesson_id)
    
    if lesson.remaining_spots <= 0:
        return JsonResponse({'success': False, 'message': 'Bu dərsdə yer yoxdur.'})
    
    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        lesson=lesson
    )
    
    if created:
        lesson.remaining_spots -= 1
        lesson.save()
        return JsonResponse({'success': True, 'message': 'Dərsə uğurla yazıldınız!'})
    else:
        return JsonResponse({'success': False, 'message': 'Siz artıq bu dərsə yazılmısınız.'})