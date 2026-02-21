
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm, ApplicationForm


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Регистрация успешна')
            return redirect('login')
    else:
        form = RegistrationForm()
    return render(request, 'registration/register.html', {'form': form})

from django.contrib.auth.decorators import login_required
from .models import Application

@login_required
def my_applications(request):
    apps = request.user.applications.all()
    if request.method == 'POST':
        app_id = request.POST.get('app_id')
        feedback_text = request.POST.get('feedback')
        try:
            app = apps.get(id=app_id, status='completed')
            app.feedback = feedback_text
            app.save()
            messages.success(request, 'Отзыв сохранен.')
        except Application.DoesNotExist:
            messages.error(request, 'Нельзя оставить отзыв для этой заявки.')
        return redirect('my_applications')
    return render(request, 'demoekzamen/my_applications.html', {'applications': apps})

@login_required
def create_application(request):
    if request.method == 'POST':
        form = ApplicationForm(request.POST)
        if form.is_valid():
            app = form.save(commit=False)
            app.user = request.user
            app.save()
            messages.success(request, 'Заявка отправлена')
            return redirect('my_applications')
    else:
        form = ApplicationForm()
    return render(request, 'demoekzamen/create_applications.html', {'form': form})

def home(request):
    return render(request, 'home.html')