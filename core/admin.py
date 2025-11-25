from django.contrib import admin
from .models import VillageProfile, Menu, Content, Gallery, News, Service


@admin.register(VillageProfile)
class VillageProfileAdmin(admin.ModelAdmin):
    list_display = ['nama_desa', 'email', 'telepon']


@admin.register(Menu)
class MenuAdmin(admin.ModelAdmin):
    list_display = ['nama', 'slug', 'parent', 'urutan', 'aktif']
    list_editable = ['urutan', 'aktif']
    list_filter = ['aktif', 'parent']
    search_fields = ['nama']
    prepopulated_fields = {'slug': ('nama',)}


@admin.register(Content)
class ContentAdmin(admin.ModelAdmin):
    list_display = ['judul', 'menu', 'status', 'views', 'updated_at']
    list_filter = ['status']
    search_fields = ['judul', 'body']


@admin.register(Gallery)
class GalleryAdmin(admin.ModelAdmin):
    list_display = ['judul', 'kategori', 'upload_date']
    list_filter = ['kategori', 'upload_date']
    search_fields = ['judul', 'deskripsi']


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ['judul', 'kategori', 'status', 'publish_date', 'views']
    list_filter = ['kategori', 'status', 'publish_date']
    search_fields = ['judul', 'content']
    prepopulated_fields = {'slug': ('judul',)}


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['nama_layanan', 'urutan', 'aktif']
    list_editable = ['urutan', 'aktif']
    list_filter = ['aktif']
    search_fields = ['nama_layanan', 'deskripsi']
