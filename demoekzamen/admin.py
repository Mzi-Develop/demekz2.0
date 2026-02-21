from django.contrib import admin
from .models import Profile, Application

class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'music_name', 'start_date', 'genre_method', 'status', 'created_at')
    list_filter = ('status', 'genre_method', 'start_date')
    search_fields = ('user__username', 'music_name')
    actions = ['mark_in_progress', 'mark_completed', 'mark_failed']

    def mark_in_progress(self, request, queryset):
        queryset.update(status='in_progress')
    mark_in_progress.short_description = "«Рассматривается»"

    def mark_completed(self, request, queryset):
        queryset.update(status='completed')
    mark_completed.short_description = "«Одобрена»"

    def mark_failed(self, request, queryset):
        queryset.update(status='failed')
    mark_failed.short_description = "«Отклонена»"

admin.site.register(Profile)
admin.site.register(Application, ApplicationAdmin)