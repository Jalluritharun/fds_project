from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/posts/', views.fetch_posts, name='fetch_posts'),
    path('api/posts/add/', views.add_post, name='add_post'),
    path('api/posts/edit/<int:pk>/', views.edit_post, name='edit_post'),
    path('api/posts/delete/<int:pk>/', views.delete_post, name='delete_post'),
]
