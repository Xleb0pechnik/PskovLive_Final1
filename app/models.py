from django.db import models
from django.conf import settings
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name="Аватар")
    
    def __str__(self):
        return self.username
    
    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"

class Souvenir(models.Model):
    CATEGORIES = [
        ('books', 'Книги'),
        ('magnets', 'Магниты'),
        ('postcards', 'Открытки'),
        ('crafts', 'Ремесла'),
        ('clothing', 'Одежда'),
        ('other', 'Другое'),
    ]
    
    name = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    category = models.CharField(max_length=50, choices=CATEGORIES, verbose_name="Категория")
    image = models.ImageField(upload_to='souvenirs/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    in_stock = models.BooleanField(default=True, verbose_name="В наличии")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Сувенир"
        verbose_name_plural = "Сувениры"

class News(models.Model):
    title = models.CharField(max_length=200, verbose_name="Заголовок")
    content = models.TextField(verbose_name="Содержание")
    image = models.ImageField(upload_to='news/', blank=True, null=True, verbose_name="Изображение")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата публикации")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Новость"
        verbose_name_plural = "Новости"
        ordering = ['-created_at']

class Video(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    youtube_url = models.URLField(verbose_name="YouTube ссылка")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Видео"
        verbose_name_plural = "Видео"

class Feedback(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        verbose_name="Пользователь"
    )
    content = models.TextField(verbose_name="Отзыв")
    rating = models.IntegerField(choices=[(i, f"{i} звезд") for i in range(1, 6)], verbose_name="Оценка")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата отзыва")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    is_published = models.BooleanField(default=True, verbose_name="Опубликовано")
    is_edited = models.BooleanField(default=False, verbose_name="Редактировался")
    
    def __str__(self):
        return f"Отзыв от {self.user.username}"
    
    def can_edit(self, user):
        """Проверяет, может ли пользователь редактировать отзыв"""
        return user == self.user or user.is_staff
    
    def can_delete(self, user):
        """Проверяет, может ли пользователь удалить отзыв"""
        return user == self.user or user.is_staff
    
    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"
        ordering = ['-created_at']