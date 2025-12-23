from django.contrib.auth import views as auth_views
from . import views
from django.urls import path, include

urlpatterns = [
    # Главные страницы
    path('', views.index, name='index'),
    path('catalog/', views.catalog, name='catalog'),
    path('catalog/<int:souvenir_id>/', views.souvenir_detail, name='souvenir_detail'),
    path('videos/', views.videos, name='videos'),
    path('feedback/', views.feedback, name='feedback'),
    path('feedback/edit/<int:feedback_id>/', views.edit_feedback, name='edit_feedback'),
    path('feedback/delete/<int:feedback_id>/', views.delete_feedback, name='delete_feedback'),
    path('feedback/delete-ajax/<int:feedback_id>/', views.delete_feedback_ajax, name='delete_feedback_ajax'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('blog/', include('news.urls')),

    # Авторизация
    path('register/', views.register, name='register'),
    path('login/', views.custom_login, name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='index'), name='logout'),
    path('profile/', views.profile, name='profile'),
]