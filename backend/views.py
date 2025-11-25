from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from core.models import Menu, Content, VillageProfile, Gallery, News, Service
from django.contrib.auth.models import User
from django.utils import timezone
from django.db.models import Count, Q


def backend_login(request):
    """Custom login page"""
    if request.user.is_authenticated:
        return redirect('backend:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('backend:dashboard')
        else:
            messages.error(request, 'Username atau password salah!')
    
    return render(request, 'backend/login.html')


def backend_logout(request):
    """Logout"""
    logout(request)
    messages.success(request, 'Anda telah logout.')
    return redirect('backend:login')


@login_required
def dashboard(request):
    """Dashboard backend"""
    context = {
        'total_menu': Menu.objects.filter(aktif=True).count(),
        'total_content': Content.objects.filter(status='published').count(),
        'total_news': News.objects.filter(status='published').count(),
        'total_gallery': Gallery.objects.count(),
        'recent_news': News.objects.filter(status='published').order_by('-publish_date')[:5],
        'page_title': 'Dashboard',
    }
    return render(request, 'backend/dashboard.html', context)


# ============= MENU MANAGEMENT =============

@login_required
def menu_list(request):
    """List semua menu"""
    menus = Menu.objects.filter(parent__isnull=True).prefetch_related('children')
    context = {
        'menus': menus,
        'page_title': 'Manajemen Menu',
    }
    return render(request, 'backend/menu_list.html', context)


@login_required
def menu_create(request):
    """Create menu baru"""
    if request.method == 'POST':
        nama = request.POST.get('nama')
        parent_id = request.POST.get('parent')
        icon = request.POST.get('icon', '')
        
        parent = None
        if parent_id:
            parent = Menu.objects.get(id=parent_id)
        
        # Get max urutan
        max_urutan = Menu.objects.filter(parent=parent).aggregate(models.Max('urutan'))['urutan__max'] or 0
        
        menu = Menu.objects.create(
            nama=nama,
            parent=parent,
            icon=icon,
            urutan=max_urutan + 1
        )
        
        messages.success(request, f'Menu "{nama}" berhasil ditambahkan!')
        return redirect('backend:menu_list')
    
    parent_menus = Menu.objects.filter(parent__isnull=True)
    context = {
        'parent_menus': parent_menus,
        'page_title': 'Tambah Menu',
    }
    return render(request, 'backend/menu_form.html', context)


@login_required
def menu_edit(request, menu_id):
    """Edit menu"""
    menu = get_object_or_404(Menu, id=menu_id)
    
    if request.method == 'POST':
        menu.nama = request.POST.get('nama')
        parent_id = request.POST.get('parent')
        menu.icon = request.POST.get('icon', '')
        menu.aktif = request.POST.get('aktif') == 'on'
        
        if parent_id:
            menu.parent = Menu.objects.get(id=parent_id)
        else:
            menu.parent = None
        
        menu.save()
        messages.success(request, f'Menu "{menu.nama}" berhasil diupdate!')
        return redirect('backend:menu_list')
    
    parent_menus = Menu.objects.filter(parent__isnull=True).exclude(id=menu_id)
    context = {
        'menu': menu,
        'parent_menus': parent_menus,
        'page_title': f'Edit Menu: {menu.nama}',
    }
    return render(request, 'backend/menu_form.html', context)


@login_required
@require_POST
def menu_delete(request, menu_id):
    """Delete menu"""
    menu = get_object_or_404(Menu, id=menu_id)
    nama = menu.nama
    menu.delete()
    messages.success(request, f'Menu "{nama}" berhasil dihapus!')
    return redirect('backend:menu_list')


@login_required
@require_POST
def menu_reorder(request):
    """Update urutan menu via AJAX"""
    import json
    data = json.loads(request.body)
    
    for item in data:
        menu = Menu.objects.get(id=item['id'])
        menu.urutan = item['position']
        menu.save()
    
    return JsonResponse({'status': 'success'})


# ============= CONTENT MANAGEMENT =============

@login_required
def content_list(request):
    """List semua content"""
    contents = Content.objects.select_related('menu').all()
    menus_without_content = Menu.objects.filter(content__isnull=True)
    
    context = {
        'contents': contents,
        'menus_without_content': menus_without_content,
        'page_title': 'Manajemen Konten',
    }
    return render(request, 'backend/content_list.html', context)


@login_required
def content_create(request):
    """Create content untuk menu"""
    if request.method == 'POST':
        menu_id = request.POST.get('menu')
        menu = get_object_or_404(Menu, id=menu_id)
        
        content = Content.objects.create(
            menu=menu,
            judul=request.POST.get('judul'),
            body=request.POST.get('body'),
            meta_description=request.POST.get('meta_description', ''),
            status=request.POST.get('status', 'published')
        )
        
        if request.FILES.get('featured_image'):
            content.featured_image = request.FILES['featured_image']
            content.save()
        
        messages.success(request, f'Konten untuk menu "{menu.nama}" berhasil ditambahkan!')
        return redirect('backend:content_list')
    
    menus = Menu.objects.filter(content__isnull=True)
    context = {
        'menus': menus,
        'page_title': 'Tambah Konten',
    }
    return render(request, 'backend/content_form.html', context)


@login_required
def content_edit(request, content_id):
    """Edit content"""
    content = get_object_or_404(Content, id=content_id)
    
    if request.method == 'POST':
        content.judul = request.POST.get('judul')
        content.body = request.POST.get('body')
        content.meta_description = request.POST.get('meta_description', '')
        content.status = request.POST.get('status', 'published')
        
        if request.FILES.get('featured_image'):
            content.featured_image = request.FILES['featured_image']
        
        content.save()
        messages.success(request, f'Konten "{content.judul}" berhasil diupdate!')
        return redirect('backend:content_list')
    
    context = {
        'content': content,
        'page_title': f'Edit Konten: {content.judul}',
    }
    return render(request, 'backend/content_form.html', context)


# ============= GALLERY MANAGEMENT =============

@login_required
def gallery_list(request):
    """List gallery"""
    galleries = Gallery.objects.all()
    context = {
        'galleries': galleries,
        'page_title': 'Manajemen Galeri',
    }
    return render(request, 'backend/gallery_list.html', context)


@login_required
def gallery_create(request):
    """Upload gallery image"""
    if request.method == 'POST':
        gallery = Gallery.objects.create(
            judul=request.POST.get('judul'),
            deskripsi=request.POST.get('deskripsi', ''),
            kategori=request.POST.get('kategori', 'lainnya'),
            image=request.FILES['image']
        )
        messages.success(request, 'Gambar berhasil diupload!')
        return redirect('backend:gallery_list')
    
    context = {
        'page_title': 'Upload Gambar',
    }
    return render(request, 'backend/gallery_form.html', context)


@login_required
@require_POST
def gallery_delete(request, gallery_id):
    """Delete gallery"""
    gallery = get_object_or_404(Gallery, id=gallery_id)
    gallery.delete()
    messages.success(request, 'Gambar berhasil dihapus!')
    return redirect('backend:gallery_list')


# ============= NEWS MANAGEMENT =============

@login_required
def news_list(request):
    """List news"""
    news = News.objects.all()
    context = {
        'news': news,
        'page_title': 'Manajemen Berita',
    }
    return render(request, 'backend/news_list.html', context)


@login_required
def news_create(request):
    """Create news"""
    if request.method == 'POST':
        news = News.objects.create(
            judul=request.POST.get('judul'),
            content=request.POST.get('content'),
            kategori=request.POST.get('kategori', 'berita'),
            status=request.POST.get('status', 'published'),
            author=request.user,
            publish_date=timezone.now()
        )
        
        if request.FILES.get('featured_image'):
            news.featured_image = request.FILES['featured_image']
            news.save()
        
        messages.success(request, 'Berita berhasil ditambahkan!')
        return redirect('backend:news_list')
    
    context = {
        'page_title': 'Tambah Berita',
    }
    return render(request, 'backend/news_form.html', context)


@login_required
def news_edit(request, news_id):
    """Edit news"""
    news = get_object_or_404(News, id=news_id)
    
    if request.method == 'POST':
        news.judul = request.POST.get('judul')
        news.content = request.POST.get('content')
        news.kategori = request.POST.get('kategori', 'berita')
        news.status = request.POST.get('status', 'published')
        
        if request.FILES.get('featured_image'):
            news.featured_image = request.FILES['featured_image']
        
        news.save()
        messages.success(request, 'Berita berhasil diupdate!')
        return redirect('backend:news_list')
    
    context = {
        'news': news,
        'page_title': f'Edit Berita: {news.judul}',
    }
    return render(request, 'backend/news_form.html', context)


@login_required
@require_POST
def news_delete(request, news_id):
    """Delete news"""
    news = get_object_or_404(News, id=news_id)
    news.delete()
    messages.success(request, 'Berita berhasil dihapus!')
    return redirect('backend:news_list')


# ============= PROFILE MANAGEMENT =============

@login_required
def profile_settings(request):
    """Pengaturan profil desa"""
    profile, created = VillageProfile.objects.get_or_create(id=1)
    
    if request.method == 'POST':
        profile.nama_desa = request.POST.get('nama_desa')
        profile.alamat = request.POST.get('alamat')
        profile.kode_pos = request.POST.get('kode_pos', '')
        profile.telepon = request.POST.get('telepon', '')
        profile.email = request.POST.get('email', '')
        profile.website = request.POST.get('website', '')
        profile.visi = request.POST.get('visi', '')
        profile.misi = request.POST.get('misi', '')
        profile.sejarah = request.POST.get('sejarah', '')
        profile.nama_kepala_desa = request.POST.get('nama_kepala_desa', '')
        profile.facebook = request.POST.get('facebook', '')
        profile.instagram = request.POST.get('instagram', '')
        profile.twitter = request.POST.get('twitter', '')
        profile.youtube = request.POST.get('youtube', '')
        
        if request.FILES.get('logo'):
            profile.logo = request.FILES['logo']
        if request.FILES.get('banner'):
            profile.banner = request.FILES['banner']
        if request.FILES.get('foto_kepala_desa'):
            profile.foto_kepala_desa = request.FILES['foto_kepala_desa']
        
        profile.save()
        messages.success(request, 'Profil desa berhasil diupdate!')
        return redirect('backend:profile_settings')
    
    context = {
        'profile': profile,
        'page_title': 'Pengaturan Profil Desa',
    }
    return render(request, 'backend/profile_settings.html', context)
