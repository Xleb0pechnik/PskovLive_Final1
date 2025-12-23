from django.contrib import admin
from .models import VideoPost

@admin.register(VideoPost)
class VideoPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'created_at']
    list_filter = ['created_at']
    search_fields = ['title', 'description']