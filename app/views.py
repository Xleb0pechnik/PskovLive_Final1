from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import login as auth_login
from django.contrib.auth import authenticate
from django.contrib.auth import get_user_model
from django.http import JsonResponse
from .models import Souvenir, News, Video, Feedback
from .forms import RegisterForm, LoginForm, FeedbackForm, SouvenirSearchForm
from videos.models import VideoPost

User = get_user_model()

# Главная страница
def index(request):
    try:
        latest_news = News.objects.filter(is_published=True).order_by('-created_at')[:3]
    except:
        latest_news = []
    
    try:
        latest_videos = Video.objects.all().order_by('-created_at')[:2]
    except:
        latest_videos = []
    
    try:
        latest_feedbacks = Feedback.objects.filter(is_published=True).order_by('-created_at')[:5]
    except:
        latest_feedbacks = []
    
    context = {
        'latest_news': latest_news,
        'latest_videos': latest_videos,
        'latest_feedbacks': latest_feedbacks,
    }
    return render(request, 'index.html', context)

# Каталог сувениров
def catalog(request):
    try:
        souvenirs = Souvenir.objects.filter(in_stock=True)
        form = SouvenirSearchForm(request.GET or None)
        
        if form.is_valid():
            category = form.cleaned_data.get('category')
            min_price = form.cleaned_data.get('min_price')
            max_price = form.cleaned_data.get('max_price')
            
            if category:
                souvenirs = souvenirs.filter(category=category)
            if min_price is not None:
                souvenirs = souvenirs.filter(price__gte=min_price)
            if max_price is not None:
                souvenirs = souvenirs.filter(price__lte=max_price)
    except:
        souvenirs = []
        form = SouvenirSearchForm()
    
    context = {
        'souvenirs': souvenirs,
        'form': form,
    }
    return render(request, 'catalog.html', context)

# Детальная страница сувенира
def souvenir_detail(request, souvenir_id):
    try:
        souvenir = get_object_or_404(Souvenir, id=souvenir_id, in_stock=True)
    except:
        messages.error(request, 'Сувенир не найден или отсутствует в наличии')
        return redirect('catalog')
    
    context = {'souvenir': souvenir}
    return render(request, 'souvenir_detail.html', context)



# Видео
def videos(request):
    """Страница с видео"""
    try:
        from videos.models import VideoPost
        all_videos = VideoPost.objects.all().order_by('-created_at')
        
        # Отладка в консоль сервера
        print(f"=== DEBUG: Найдено {all_videos.count()} видео ===")
        
        context = {
            'videos': all_videos
        }
    except Exception as e:
        print(f"=== ОШИБКА при загрузке видео: {e} ===")
        context = {'videos': []}
    
    return render(request, 'videos.html', context)

# О сайте
def about(request):
    return render(request, 'about.html')

# Контакты
def contact(request):
    return render(request, 'contact.html')

# Страница отзывов
def feedback(request):
    feedbacks = Feedback.objects.filter(is_published=True).order_by('-created_at')
    
    if request.user.is_authenticated:
        if request.method == 'POST':
            rating = request.POST.get('rating')
            content = request.POST.get('content')
            
            if rating and content:
                try:
                    feedback_obj = Feedback.objects.create(
                        user=request.user,
                        rating=int(rating),
                        content=content
                    )
                    messages.success(request, 'Спасибо за ваш отзыв!')
                    return redirect('feedback')
                except Exception as e:
                    messages.error(request, f'Ошибка: {str(e)}')
            else:
                messages.error(request, 'Заполните все поля')
    
    context = {
        'feedbacks': feedbacks,
    }
    return render(request, 'feedback.html', context)

# Редактирование отзыва
@login_required
def edit_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    
    # Проверяем права: владелец ИЛИ staff/superuser
    if request.user != feedback.user and not request.user.is_staff:
        messages.error(request, 'У вас нет прав для редактирования этого отзыва')
        return redirect('feedback')
    
    if request.method == 'POST':
        rating = request.POST.get('rating')
        content = request.POST.get('content')
        
        if rating and content:
            feedback.rating = int(rating)
            feedback.content = content
            feedback.is_edited = True
            feedback.save()
            messages.success(request, 'Отзыв успешно обновлен')
            return redirect('feedback')
        else:
            messages.error(request, 'Заполните все поля')
    
    context = {'feedback': feedback}
    return render(request, 'edit_feedback.html', context)

@login_required
def delete_feedback(request, feedback_id):
    feedback = get_object_or_404(Feedback, id=feedback_id)
    
    # Проверяем права: владелец ИЛИ staff/superuser
    if request.user != feedback.user and not request.user.is_staff:
        messages.error(request, 'У вас нет прав для удаления этого отзыва')
        return redirect('feedback')
    
    if request.method == 'POST':
        feedback.delete()
        messages.success(request, 'Отзыв успешно удален')
        return redirect('feedback')
    
    context = {'feedback': feedback}
    return render(request, 'delete_feedback.html', context)

# Удаление отзыва через AJAX
@login_required
def delete_feedback_ajax(request, feedback_id):
    if request.method == 'POST' and request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        feedback = get_object_or_404(Feedback, id=feedback_id)
        
        if feedback.can_delete(request.user):
            feedback.delete()
            return JsonResponse({'success': True, 'message': 'Отзыв удален'})
        else:
            return JsonResponse({'success': False, 'message': 'Нет прав для удаления'})
    
    return JsonResponse({'success': False, 'message': 'Неверный запрос'})

# Регистрация
def register(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                auth_login(request, user)
                messages.success(request, f'Регистрация успешна! Добро пожаловать, {user.username}!')
                return redirect('index')
            except Exception as e:
                messages.error(request, f'Ошибка: {str(e)}')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f'{field}: {error}')
    else:
        form = RegisterForm()
    
    context = {'form': form}
    return render(request, 'auth/register.html', context)

# Вход
def custom_login(request):
    if request.user.is_authenticated:
        return redirect('index')
    
    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            
            if user is not None:
                auth_login(request, user)
                messages.success(request, f'Добро пожаловать, {username}!')
                
                next_url = request.GET.get('next')
                if next_url:
                    return redirect(next_url)
                return redirect('index')
            else:
                messages.error(request, 'Неверные данные')
        else:
            messages.error(request, 'Проверьте форму')
    else:
        form = LoginForm()
    
    context = {'form': form}
    return render(request, 'auth/login.html', context)

# Профиль пользователя
@login_required
def profile(request):
    user_feedbacks = Feedback.objects.filter(user=request.user).order_by('-created_at')
    context = {
        'user_feedbacks': user_feedbacks,
    }
    return render(request, 'auth/profile.html', context)