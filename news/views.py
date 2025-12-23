from django.shortcuts import render, get_object_or_404
from django.views.generic import ListView, DetailView
from .models import NewsPost

class NewsListView(ListView):
    model = NewsPost
    template_name = 'news/news_list.html'
    context_object_name = 'news_list'
    paginate_by = 10
    
    def get_queryset(self):
        return NewsPost.objects.filter(is_published=True).order_by('-created_at')

class NewsDetailView(DetailView):
    model = NewsPost
    template_name = 'news/news_detail.html'
    context_object_name = 'news'

def news_admin_panel(request):
    if not request.user.is_superuser:
        from django.http import Http404
        raise Http404
    
    news = NewsPost.objects.all().order_by('-created_at')
    return render(request, 'news/news_admin.html', {'news': news})