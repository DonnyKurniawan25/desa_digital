from django.db import models
from django.utils.text import slugify
from django.contrib.auth.models import User


class VillageProfile(models.Model):
    """Model untuk profil desa"""
    nama_desa = models.CharField(max_length=200, verbose_name="Nama Desa")
    alamat = models.TextField(verbose_name="Alamat")
    kode_pos = models.CharField(max_length=10, blank=True)
    telepon = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    
    # Logo dan gambar
    logo = models.ImageField(upload_to='profile/', blank=True, null=True)
    banner = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    # Informasi lengkap
    visi = models.TextField(blank=True)
    misi = models.TextField(blank=True)
    sejarah = models.TextField(blank=True)
    
    # Kepala Desa
    nama_kepala_desa = models.CharField(max_length=200, blank=True)
    foto_kepala_desa = models.ImageField(upload_to='profile/', blank=True, null=True)
    
    # Social media
    facebook = models.URLField(blank=True)
    instagram = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    youtube = models.URLField(blank=True)
    
    # Koordinat peta
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Profil Desa"
        verbose_name_plural = "Profil Desa"
    
    def __str__(self):
        return self.nama_desa


class Menu(models.Model):
    """Model untuk menu navigasi dinamis"""
    nama = models.CharField(max_length=100, verbose_name="Nama Menu")
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True, 
                               related_name='children', verbose_name="Parent Menu")
    urutan = models.IntegerField(default=0, verbose_name="Urutan")
    icon = models.CharField(max_length=50, blank=True, 
                           help_text="Nama icon (contoh: fa-home, fa-users)")
    aktif = models.BooleanField(default=True, verbose_name="Aktif")
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Menu"
        verbose_name_plural = "Menu"
        ordering = ['urutan', 'nama']
    
    def __str__(self):
        return self.nama
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.nama)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('frontend:page', kwargs={'slug': self.slug})


class Content(models.Model):
    """Model untuk konten halaman"""
    menu = models.OneToOneField(Menu, on_delete=models.CASCADE, related_name='content')
    judul = models.CharField(max_length=200, verbose_name="Judul")
    body = models.TextField(verbose_name="Konten")
    featured_image = models.ImageField(upload_to='content/', blank=True, null=True, 
                                      verbose_name="Gambar Utama")
    meta_description = models.CharField(max_length=160, blank=True,
                                       help_text="Deskripsi untuk SEO (max 160 karakter)")
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='published')
    
    views = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Konten"
        verbose_name_plural = "Konten"
    
    def __str__(self):
        return self.judul


class Gallery(models.Model):
    """Model untuk galeri foto"""
    judul = models.CharField(max_length=200)
    deskripsi = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/')
    
    KATEGORI_CHOICES = [
        ('kegiatan', 'Kegiatan'),
        ('infrastruktur', 'Infrastruktur'),
        ('wisata', 'Wisata'),
        ('lainnya', 'Lainnya'),
    ]
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES, default='lainnya')
    
    upload_date = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Galeri"
        verbose_name_plural = "Galeri"
        ordering = ['-upload_date']
    
    def __str__(self):
        return self.judul


class News(models.Model):
    """Model untuk berita/pengumuman"""
    judul = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = models.TextField(verbose_name="Konten Berita")
    featured_image = models.ImageField(upload_to='news/', blank=True, null=True)
    
    KATEGORI_CHOICES = [
        ('berita', 'Berita'),
        ('pengumuman', 'Pengumuman'),
        ('agenda', 'Agenda'),
    ]
    kategori = models.CharField(max_length=20, choices=KATEGORI_CHOICES, default='berita')
    
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    views = models.IntegerField(default=0)
    
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('published', 'Published'),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='published')
    
    publish_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Berita"
        verbose_name_plural = "Berita"
        ordering = ['-publish_date']
    
    def __str__(self):
        return self.judul
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.judul)
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        from django.urls import reverse
        return reverse('frontend:news_detail', kwargs={'slug': self.slug})


class Service(models.Model):
    """Model untuk layanan desa"""
    nama_layanan = models.CharField(max_length=200)
    deskripsi = models.TextField()
    icon = models.CharField(max_length=50, blank=True,
                           help_text="Nama icon (contoh: fa-file-alt, fa-user-plus)")
    persyaratan = models.TextField(blank=True, verbose_name="Persyaratan")
    prosedur = models.TextField(blank=True, verbose_name="Prosedur")
    
    urutan = models.IntegerField(default=0)
    aktif = models.BooleanField(default=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Layanan"
        verbose_name_plural = "Layanan"
        ordering = ['urutan', 'nama_layanan']
    
    def __str__(self):
        return self.nama_layanan
