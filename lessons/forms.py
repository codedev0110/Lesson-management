from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User, Lesson

class SignUpForm(UserCreationForm):
    first_name = forms.CharField(max_length=50, label='Ad')
    last_name = forms.CharField(max_length=50, label='Soyad')
    role = forms.ChoiceField(choices=User.ROLE_CHOICES, label='Rol')

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'role', 'password1', 'password2')

class LessonForm(forms.ModelForm):
    class Meta:
        model = Lesson
        fields = ['name', 'time', 'total_spots', 'location']
        labels = {
            'name': 'Dərs adı',
            'time': 'Vaxt',
            'total_spots': 'Kontingent',
            'location': 'Məkan və ya proqram'
        }