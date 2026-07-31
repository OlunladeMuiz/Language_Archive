from django.urls import path
from . import views 

urlpatterns = [  
    path('', views.clip_list, name = 'clip_list'),
    path('clip/<int:clip_id>/', views.clip_detail, name ='clip_detail'),
    path('upload/', views.clip_upload, name = 'clip_upload'),
    path('contact/',views.contact, name = 'contact')
]