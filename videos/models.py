from django.db import models
from django.conf import settings

class VideoPost(models.Model):
    title = models.CharField(max_length=200)
    video_file = models.FileField(upload_to='videos/')
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    # Используем кастомную модель пользователя
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Автор"
    )
    
    class Meta:
        verbose_name = "Видеопост"
        verbose_name_plural = "Видеопосты"
        ordering = ['-created_at']
    
    def __str__(self):
        return self.title