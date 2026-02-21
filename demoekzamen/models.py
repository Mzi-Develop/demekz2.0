from django.db import models
from django.contrib.auth.models import User
from django.core.validators import RegexValidator

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField('ФИО', max_length=150, validators=[
        RegexValidator(r'^[а-яА-ЯёЁ\s]+$', 'Онли кириллица и пробелы')
    ])
    phone = models.CharField('Телефон', max_length=15, validators=[
        RegexValidator(r'^8\(\d{3}\)\d{3}-\d{2}-\d{2}$', 'Формат: 8(XXX)XXX-XX-XX')
    ])

    def __str__(self):
        return f"{self.user.username} - {self.full_name}"

class Application(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Рассматривается'),
        ('completed', 'Одобрена'),
        ('failed', 'Отклонена'),
    ]
    GENRE_CHOICES = [
        ('rock', 'Рок'),
        ('classic', 'Классика'),
        ('electronic', 'Хип Хоп'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='applications', verbose_name='Пользователь')
    music_name = models.CharField('z', max_length=200)
    start_date = models.DateField('Желаемая дата начала')
    genre_method = models.CharField('Жанр', max_length=20, choices=GENRE_CHOICES)
    status = models.CharField('Статус', max_length=20, choices=STATUS_CHOICES, default='new')
    feedback = models.TextField('Отзыв', blank=True, null=True)  # для отзыва после обучения
    created_at = models.DateTimeField('Дата создания', auto_now_add=True)

    def __str__(self):
        return f"{self.music_name} - {self.user.username}"