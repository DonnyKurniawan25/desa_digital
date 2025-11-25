from django.urls import path
from . import views

app_name = 'backend'

urlpatterns = [
    # Authentication
    path('login/', views.backend_login, name='login'),
    path('logout/', views.backend_logout, name='logout'),
    
    # Dashboard
    path('', views.dashboard, name='dashboard'),
    
    # Menu Management
    path('menu/', views.menu_list, name='menu_list'),
    path('menu/create/', views.menu_create, name='menu_create'),
    path('menu/<int:menu_id>/edit/', views.menu_edit, name='menu_edit'),
    path('menu/<int:menu_id>/delete/', views.menu_delete, name='menu_delete'),
    path('menu/reorder/', views.menu_reorder, name='menu_reorder'),
    
    # Content Management
    path('content/', views.content_list, name='content_list'),
    path('content/create/', views.content_create, name='content_create'),
    path('content/<int:content_id>/edit/', views.content_edit, name='content_edit'),
    
    # Gallery Management
    path('gallery/', views.gallery_list, name='gallery_list'),
    path('gallery/create/', views.gallery_create, name='gallery_create'),
    path('gallery/<int:gallery_id>/delete/', views.gallery_delete, name='gallery_delete'),
    
    # News Management
    path('news/', views.news_list, name='news_list'),
    path('news/create/', views.news_create, name='news_create'),
    path('news/<int:news_id>/edit/', views.news_edit, name='news_edit'),
    path('news/<int:news_id>/delete/', views.news_delete, name='news_delete'),
    
    # Profile Settings
    path('profile/', views.profile_settings, name='profile_settings'),
]
