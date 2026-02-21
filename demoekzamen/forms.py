from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from .models import Profile, Application

class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        label='Логин',
        min_length=6,
        max_length=30,
        help_text='Латиница и цифры, не менее 6 символов',
        validators=[RegexValidator(r'^[a-zA-Z0-9]+$', 'Только латиница и цифры')]
    )
    full_name = forms.CharField(
        label='ФИО',
        max_length=150,
        validators=[RegexValidator(r'^[а-яА-ЯёЁ\s]+$', 'Только кириллица и пробелы')]
    )
    phone = forms.CharField(
        label='Телефон',
        max_length=15,
        validators=[RegexValidator(r'^\d{11}$', 'Не менее 11 цифр')]
    )
    email = forms.EmailField(label='Электронная почта')
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput,
        min_length=8,
        help_text='Минимум 8 символов'
    )
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
            Profile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                phone=self.cleaned_data['phone']
            )
        return user

class ApplicationForm(forms.ModelForm):
    start_date = forms.DateField(
        label='Желаемая дата начала',
        widget=forms.DateInput(attrs={'type': 'date'}),
        input_formats=['%Y-%m-%d']
    )

    class Meta:
        model = Application
        fields = ['music_name', 'start_date', 'genre_method']
        labels = {
            'music_name': 'Название композиции',
            'genre_method': 'Жанр',
        }