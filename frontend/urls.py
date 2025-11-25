from django.urls import path
from . import views

app_name = 'frontend'

urlpatterns = [
    path('', views.index, name='index'),
    path('galeri/', views.gallery_view, name='gallery'),
    path('berita/', views.news_list, name='news_list'),
    path('berita/<slug:slug>/', views.news_detail, name='news_detail'),
    path('<slug:slug>/', views.page_view, name='page'),
]
