from django.shortcuts import render
from videos.models import VideoPost

def video_list(request):
    """Страница со списком видео"""
    videos = VideoPost.objects.all().order_by('-created_at')
    return render(request, 'videos.html', {'videos': videos})

def video_detail(request, pk):
    """Страница с деталями видео"""
    from django.shortcuts import get_object_or_404
    video = get_object_or_404(VideoPost, pk=pk)
    return render(request, 'videos/video_detail.html', {'video': video})