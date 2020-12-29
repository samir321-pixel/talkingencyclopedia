# -*- coding: utf-8 -*-


from .views import blog_list, tag, category, detail, archive, search, message, get_comment, index
from django.urls import path

urlpatterns = [
    path('', index, name='index'),
    path('list/', blog_list, name='list'),
    path('tag/<str:name>/', tag, name='tag'),
    path('category/<str:name>/', category, name='category'),
    path('detail/<int:pk>/', detail, name='detail'),
    path('archive/', archive, name='archive'),
    path('search/', search, name='search'),
    path('message/', message, name='message'),
    path('getComment/', get_comment, name='get_comment'),
    path('getComment/', get_comment, name='get_comment'),
]
