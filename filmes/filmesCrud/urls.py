from django.urls import path
from . import views
from .views import create_movie, update_movie, delete_movie, create_director, update_director, delete_director

urlpatterns = [
    path("", views.index, name="index"),
    path("new/", create_movie, name="create_movie"),
    path("update/<int:id>/", update_movie, name="update_movie"),
    path('delete/<int:id>/', delete_movie, name='delete_movie'),
    path('new_director/', create_director, name='create_director'),
    path('delete_director/<int:id>/', delete_director, name='delete_director'),
    path('update_director/<int:id>/', update_director, name='update_director')
]
