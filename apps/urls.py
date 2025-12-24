from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', category_list),
    path('categories/create/', category_create),

    path('categories/<int:pk>/', category_get),
    path('categories/<int:pk>/put/', category_put),
    path('categories/<int:pk>/patch/', category_patch),
    path('categories/<int:pk>/delete/', category_delete),


    path('movies/', movie_list),
    path('movies/create/', movie_create),


    path('movies/<int:pk>/', movie_get),
    path('movies/<int:pk>/put/', movie_put),
    path('movies/<int:pk>/patch/', movie_patch),
    path('movies/<int:pk>/delete/', movie_delete),

]


from django.urls import path
from .views import *
