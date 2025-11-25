from django.shortcuts import render, get_object_or_404
from core.models import Menu, Content, Gallery, News, VillageProfile
from django.db.models import Q


def index(request):
    """Homepage"""
    try:
        profile = VillageProfile.objects.first()
    except:
        profile = None
    
    menus = Menu.objects.filter(aktif=True, parent__isnull=True).order_by('urutan')
    recent_news = News.objects.filter(status='published').order_by('-publish_date')[:6]
    galleries = Gallery.objects.all().order_by('-upload_date')[:8]
    
    context = {
        'profile': profile,
        'menus': menus,
        'recent_news': recent_news,
        'galleries': galleries,
    }
    return render(request, 'frontend/index.html', context)


def page_view(request, slug):
    """Dynamic page berdasarkan menu slug"""
    menu = get_object_or_404(Menu, slug=slug, aktif=True)
    
    try:
        content = menu.content
        # Increment views
        content.views += 1
        content.save()
    except:
        content = None
    
    try:
        profile = VillageProfile.objects.first()
    except:
        profile = None
    
    menus = Menu.objects.filter(aktif=True, parent__isnull=True).order_by('urutan')
    
    context = {
        'profile': profile,
        'menus': menus,
        'menu': menu,
        'content': content,
    }
    return render(request, 'frontend/page.html', context)


def gallery_view(request):
    """Gallery page"""
    kategori = request.GET.get('kategori', '')
    
    if kategori:
        galleries = Gallery.objects.filter(kategori=kategori).order_by('-upload_date')
    else:
        galleries = Gallery.objects.all().order_by('-upload_date')
    
    try:
        profile = VillageProfile.objects.first()
    except:
        profile = None
    
    menus = Menu.objects.filter(aktif=True, parent__isnull=True).order_by('urutan')
    
    context = {
        'profile': profile,
        'menus': menus,
        'galleries': galleries,
        'selected_kategori': kategori,
    }
    return render(request, 'frontend/gallery.html', context)


def news_list(request):
    """News list page"""
    kategori = request.GET.get('kategori', '')
    
    if kategori:
        news = News.objects.filter(status='published', kategori=kategori).order_by('-publish_date')
    else:
        news = News.objects.filter(status='published').order_by('-publish_date')
    
    try:
        profile = VillageProfile.objects.first()
    except:
        profile = None
    
    menus = Menu.objects.filter(aktif=True, parent__isnull=True).order_by('urutan')
    
    context = {
        'profile': profile,
        'menus': menus,
        'news': news,
        'selected_kategori': kategori,
    }
    return render(request, 'frontend/news_list.html', context)


def news_detail(request, slug):
    """News detail page"""
    news = get_object_or_404(News, slug=slug, status='published')
    
    # Increment views
    news.views += 1
    news.save()
    
    # Related news
    related_news = News.objects.filter(
        status='published', 
        kategori=news.kategori
    ).exclude(id=news.id).order_by('-publish_date')[:3]
    
    try:
        profile = VillageProfile.objects.first()
    except:
        profile = None
    
    menus = Menu.objects.filter(aktif=True, parent__isnull=True).order_by('urutan')
    
    context = {
        'profile': profile,
        'menus': menus,
        'news': news,
        'related_news': related_news,
    }
    return render(request, 'frontend/news_detail.html', context)
